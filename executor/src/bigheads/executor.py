"""API de preparação, execução de um turno e retomada de trabalhos."""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from threading import Event
from typing import Protocol

from .catalog import SpecialistCatalog
from .codex_cli import CodexCli
from .errors import ConfigurationError, ExecutionCancelledError, ExecutionError, SessionError, SessionMismatchError
from .models import (
    BackendResult, ExecutionContinuation, ExecutionEvent, ExecutionRequest,
    ExecutionResult, ExecutorConfig, PreparedCall,
)
from .preparation import CallBuilder


EventHandler = Callable[[ExecutionEvent], None]


class ExecutionBackend(Protocol):
    """Um transporte entrega a resposta final bruta de uma única chamada."""

    def run(
        self, call: PreparedCall, config: ExecutorConfig, *,
        on_event: EventHandler | None, cancel_event: Event | None,
    ) -> BackendResult:
        ...


def _continuation(call: PreparedCall, response: dict | str, session_id: str | None):
    if isinstance(response, str) or response["result"]["status"] not in ("needs_creator", "continue"):
        return None
    result = response["result"]
    return ExecutionContinuation(
        execution_id=call.execution_id, call_id=call.call_id, session_id=session_id,
        specialist_id=call.specialist_id, specialist_version=call.specialist_version,
        specialist_directory=call.specialist_directory, request=call.request,
        status=result["status"], summary=response["summary"],
        message_to_creator=result.get("message_to_creator"), history=call._prior_turns,
    )


class BigHeadsExecutor:
    """Executa um turno por vez. O consumidor decide quando e como continuar."""

    def __init__(self, config: ExecutorConfig, *, backend: ExecutionBackend | None = None):
        if not isinstance(config, ExecutorConfig):
            raise ConfigurationError("Esperada uma ExecutorConfig.")
        self._builder = CallBuilder(config)
        self._backend = CodexCli() if backend is None else backend

    @property
    def config(self) -> ExecutorConfig:
        return self._builder.config

    @property
    def catalog(self) -> SpecialistCatalog:
        return self._builder.catalog

    def prepare(self, request: ExecutionRequest, *, recovery: bool = False) -> PreparedCall:
        """Lê o pacote e valida a chamada sem iniciar o transporte ou gravar arquivos.

        recovery aceita a dupla de retomada em inputs ao importar uma interação externa.
        """
        return self._builder.build(request, recovery=recovery)

    def prepare_resume(
        self, continuation: ExecutionContinuation, *, creator_response: str | None = None,
        reconstruct: bool = False, allowed_block_types: tuple[str, ...] | None = None,
        attachments: tuple[Path, ...] = (),
    ) -> PreparedCall:
        """Prepara a resposta na sessão original ou reconstrói explicitamente a entrada."""
        if not isinstance(continuation, ExecutionContinuation):
            raise SessionError("A retomada exige uma ExecutionContinuation.")
        request = continuation.request
        if allowed_block_types is not None:
            request = replace(request, allowed_block_types=allowed_block_types)
        return self._builder.build(
            request, state=continuation, creator_response=creator_response,
            reconstruct=reconstruct, attachments=attachments,
        )

    def resume(
        self, continuation: ExecutionContinuation, *, creator_response: str | None = None,
        reconstruct: bool = False, allowed_block_types: tuple[str, ...] | None = None,
        attachments: tuple[Path, ...] = (), on_event: EventHandler | None = None,
        cancel_event: Event | None = None,
    ) -> ExecutionResult:
        """Retoma uma única rodada. Uma sessão perdida nunca dispara outra chamada automática."""
        call = self.prepare_resume(
            continuation, creator_response=creator_response, reconstruct=reconstruct,
            allowed_block_types=allowed_block_types, attachments=attachments,
        )
        return self.execute(call, on_event=on_event, cancel_event=cancel_event)

    def execute(
        self, request: ExecutionRequest | PreparedCall, *,
        on_event: EventHandler | None = None, cancel_event: Event | None = None,
    ) -> ExecutionResult:
        """Executa o plano uma vez e valida a saída. Um resultado failed é uma resposta válida."""
        call = request if isinstance(request, PreparedCall) else self.prepare(request)
        if call._owner is not self._builder.owner:
            raise ConfigurationError("Use o executor que preparou a chamada.")
        if on_event is not None:
            on_event(ExecutionEvent("call.prepared", call.call_id, {"execution_id": call.execution_id}))
        started_at = datetime.now(timezone.utc)
        start = time.monotonic()
        try:
            if cancel_event is not None and cancel_event.is_set():
                raise ExecutionCancelledError("Chamada cancelada antes da execução.")
            raw = self._backend.run(call, self.config, on_event=on_event, cancel_event=cancel_event)
            if raw.exit_code:
                raise ExecutionError(f"O transporte encerrou com código {raw.exit_code}.")
            if call.session_id is not None and raw.session_id != call.session_id:
                raise SessionMismatchError("O transporte não confirmou a sessão esperada.")
            response = call.validate(raw.raw_response)
            result = ExecutionResult(
                execution_id=call.execution_id, call_id=call.call_id, session_id=raw.session_id,
                started_at=started_at, finished_at=datetime.now(timezone.utc),
                duration_seconds=time.monotonic() - start, model=call.model, reasoning_effort=call.reasoning_effort,
                usage=raw.usage, exit_code=raw.exit_code, response=response, raw_response=raw.raw_response,
                continuation=_continuation(call, response, raw.session_id),
                temporary_directory=raw.temporary_directory,
            )
        except Exception as error:
            if on_event is not None:
                on_event(ExecutionEvent("call.failed", call.call_id, {"error": type(error).__name__}))
            raise
        if on_event is not None:
            on_event(ExecutionEvent("call.completed", call.call_id, {"status": result.status}))
        return result
