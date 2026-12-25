"""Contratos públicos de uma chamada. A configuração do ambiente fica fora dos insumos."""
from __future__ import annotations

import json
import math
from collections.abc import Mapping
from dataclasses import dataclass, field, fields
from datetime import datetime
from pathlib import Path
from typing import Any

from .contracts import freeze, thaw, validate_output
from .errors import ConfigurationError, InputValidationError, OutputValidationError, SessionError

JsonObject = Mapping[str, Any]


def _nonempty(value: object, label: str) -> None:
    if not isinstance(value, str) or not value.strip() or "\0" in value:
        raise ConfigurationError(f"{label} exige texto não vazio.")
    try:
        value.encode("utf-8")
    except UnicodeError as error:
        raise ConfigurationError(f"{label} exige texto UTF-8.") from error


def _strings(values, label: str) -> tuple[str, ...]:
    if not isinstance(values, (list, tuple)):
        raise ConfigurationError(f"{label} exige uma lista.")
    for value in values:
        _nonempty(value, label)
    return tuple(values)


def _paths(values, label: str) -> tuple[Path, ...]:
    if not isinstance(values, (list, tuple)) or not all(
        isinstance(p, (str, Path)) and str(p).strip() and "\0" not in str(p) for p in values
    ):
        raise ConfigurationError(f"{label} exige uma lista de caminhos.")
    return tuple(Path(p).expanduser() for p in values)


def _settings(model, reasoning_effort, timeout_seconds, structured_output, *, optional=False) -> None:
    if model is not None:
        _nonempty(model, "model")
    if reasoning_effort is not None:
        _nonempty(reasoning_effort, "reasoning_effort")
    if not (optional and timeout_seconds is None) and (
        type(timeout_seconds) not in (float, int) or not 0 < timeout_seconds < math.inf
    ):
        raise ConfigurationError("timeout_seconds deve ser positivo e finito.")
    if not (optional and structured_output is None) and not isinstance(structured_output, bool):
        raise ConfigurationError("structured_output exige um booleano.")


def _json_copy(value):
    data = thaw(value)
    json.dumps(data, allow_nan=False, ensure_ascii=False).encode("utf-8")
    pending = [data]
    while pending:
        part = pending.pop()
        if isinstance(part, dict):
            if not all(isinstance(key, str) for key in part):
                raise ValueError("Cada chave JSON deve ser textual.")
            pending.extend(part.values())
        elif isinstance(part, list):
            pending.extend(part)
    return freeze(data)


@dataclass(frozen=True, slots=True, kw_only=True)
class ExecutorConfig:
    """Padrões confiáveis do consumidor. Nenhum processo é aberto ao configurar."""

    catalog_paths: tuple[Path, ...] = ()
    executable: str | Path = "codex"
    model: str | None = None
    reasoning_effort: str | None = None
    sandbox: str = "read-only"
    timeout_seconds: float = 1800
    temporary_directory: Path | None = None
    structured_output: bool = True
    supported_block_types: tuple[str, ...] = ("text",)
    developer_instructions: tuple[str, ...] = field(default=(), repr=False)
    environment: Mapping[str, str] = field(default_factory=dict, repr=False)
    mcp_servers: Mapping[str, JsonObject] = field(default_factory=dict, repr=False)
    keep_temporary_files: bool = False
    skip_git_repo_check: bool = False

    def __post_init__(self):
        _settings(self.model, self.reasoning_effort, self.timeout_seconds, self.structured_output)
        if self.sandbox not in ("read-only", "workspace-write"):
            raise ConfigurationError("sandbox deve ser read-only ou workspace-write.")
        if type(self.keep_temporary_files) is not bool or type(self.skip_git_repo_check) is not bool:
            raise ConfigurationError("keep_temporary_files e skip_git_repo_check exigem booleanos.")
        if isinstance(self.executable, Path):
            object.__setattr__(self, "executable", str(self.executable))
        _nonempty(self.executable, "executable")
        roots = _paths(self.catalog_paths, "catalog_paths")
        object.__setattr__(self, "catalog_paths", tuple(p.absolute() for p in roots))
        if self.temporary_directory is not None:
            directory = _paths([self.temporary_directory], "temporary_directory")[0]
            object.__setattr__(self, "temporary_directory", directory.absolute())
        for key in ("supported_block_types", "developer_instructions"):
            object.__setattr__(self, key, _strings(getattr(self, key), key))
        if not isinstance(self.environment, Mapping) or not all(
            isinstance(k, str) and k and "=" not in k and "\0" not in k
            and isinstance(v, str) and "\0" not in v for k, v in self.environment.items()
        ):
            raise ConfigurationError("environment exige nomes e valores de ambiente válidos.")
        if not isinstance(self.mcp_servers, Mapping) or not all(
            isinstance(k, str) and k and isinstance(v, Mapping) for k, v in self.mcp_servers.items()
        ):
            raise ConfigurationError("mcp_servers exige uma configuração por servidor.")
        object.__setattr__(self, "environment", freeze(dict(self.environment)))
        object.__setattr__(self, "mcp_servers", freeze(thaw(self.mcp_servers)))


@dataclass(frozen=True, slots=True, kw_only=True)
class ExecutionRequest:
    """Primeira rodada. A biblioteca controla os campos de retomada das rodadas seguintes."""

    work_id: str
    specialist_id: str | None = None
    specialist_path: Path | None = None
    working_directory: Path = field(default_factory=Path.cwd)
    inputs: JsonObject | None = field(default=None, repr=False)
    prompt: str | None = field(default=None, repr=False)
    developer_instructions: tuple[str, ...] = field(default=(), repr=False)
    model: str | None = None
    reasoning_effort: str | None = None
    timeout_seconds: float | None = None
    structured_output: bool | None = None
    allowed_block_types: tuple[str, ...] | None = None
    additional_directories: tuple[Path, ...] = ()
    attachments: tuple[Path, ...] = ()

    def __post_init__(self):
        _nonempty(self.work_id, "work_id")
        if (self.specialist_id is None) == (self.specialist_path is None):
            raise ConfigurationError("Informe somente um de specialist_id e specialist_path.")
        if self.specialist_id is not None:
            _nonempty(self.specialist_id, "specialist_id")
        else:
            path = _paths([self.specialist_path], "specialist_path")[0]
            object.__setattr__(self, "specialist_path", path.absolute())
        _settings(self.model, self.reasoning_effort, self.timeout_seconds, self.structured_output, optional=True)
        if (self.inputs is None) == (self.prompt is None):
            raise InputValidationError("Informe somente um de inputs e prompt.")
        if self.inputs is not None:
            if not isinstance(self.inputs, Mapping):
                raise InputValidationError("inputs exige um objeto JSON.")
            try:
                object.__setattr__(self, "inputs", _json_copy(self.inputs))
            except (TypeError, ValueError, RecursionError) as error:
                raise InputValidationError("inputs contém valor incompatível com JSON.") from error
        else:
            _nonempty(self.prompt, "prompt")
        cwd = _paths([self.working_directory], "working_directory")[0].resolve()
        object.__setattr__(self, "working_directory", cwd)
        for key in ("attachments", "additional_directories"):
            paths = _paths(getattr(self, key), key)
            object.__setattr__(self, key, tuple((cwd / p).resolve() for p in paths))
        object.__setattr__(self, "developer_instructions", _strings(self.developer_instructions, "developer_instructions"))
        if self.allowed_block_types is not None:
            object.__setattr__(self, "allowed_block_types", _strings(self.allowed_block_types, "allowed_block_types"))

    def to_dict(self) -> dict:
        """Serializa opções e dados da chamada, inclusive insumos potencialmente sensíveis."""
        return {f.name: _portable(getattr(self, f.name)) for f in fields(self)}


def _portable(value):
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, Mapping):
        return {k: _portable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [_portable(v) for v in value]
    return value


@dataclass(frozen=True, slots=True, kw_only=True)
class ExecutionContinuation:
    """Estado de uma pausa para armazenamento privado pelo consumidor."""

    execution_id: str
    call_id: str
    session_id: str | None
    specialist_id: str
    specialist_version: int
    specialist_directory: Path
    request: ExecutionRequest = field(repr=False)
    status: str
    summary: str = field(repr=False)
    message_to_creator: str | JsonObject | None = field(repr=False)
    history: tuple[JsonObject, ...] = field(default=(), repr=False)

    def __post_init__(self):
        if self.status not in ("needs_creator", "continue"):
            raise SessionError("Apenas needs_creator e continue permitem retomada.")
        message = self.message_to_creator
        valid_message = (
            isinstance(message, str) and message.strip()
            or isinstance(message, Mapping) and "version" in message
            and isinstance(message.get("blocks"), (list, tuple)) and message["blocks"]
        )
        if (self.status == "needs_creator" and not valid_message) or (
            self.status == "continue" and message is not None
        ):
            raise SessionError("A solicitação de retomada diverge do estado.")
        if (not isinstance(self.request, ExecutionRequest) or type(self.specialist_version) is not int
                or self.specialist_version < 1 or not isinstance(self.history, (list, tuple))
                or not all(isinstance(turn, Mapping) for turn in self.history)):
            raise SessionError("Registro de retomada incompleto.")
        try:
            for name in ("execution_id", "call_id", "specialist_id", "summary"):
                _nonempty(getattr(self, name), name)
            if self.session_id is not None:
                _nonempty(self.session_id, "session_id")
            directory = _paths([self.specialist_directory], "specialist_directory")[0]
            object.__setattr__(self, "specialist_directory", directory)
            object.__setattr__(self, "message_to_creator", _json_copy(message))
            object.__setattr__(self, "history", _json_copy(self.history))
        except (ConfigurationError, TypeError, ValueError, RecursionError) as error:
            raise SessionError("Dados de retomada inválidos.") from error

    def to_dict(self) -> dict:
        data = {f.name: _portable(getattr(self, f.name)) for f in fields(self) if f.name != "request"}
        return {"version": 1, **data, "request": self.request.to_dict()}

    @classmethod
    def from_dict(cls, data: dict) -> ExecutionContinuation:
        """Restaura uma pausa de um repositório confiável da aplicação."""
        try:
            values = dict(data)
            if type(values.get("version")) is not int or values.pop("version") != 1:
                raise SessionError("Versão de retomada incompatível.")
            request = ExecutionRequest(**values.pop("request"))
            return cls(request=request, **values)
        except (KeyError, TypeError, ValueError, ConfigurationError, InputValidationError) as error:
            raise SessionError("Registro de retomada inválido.") from error


@dataclass(frozen=True, slots=True, kw_only=True)
class PreparedCall:
    """Plano de um turno sem arquivos temporários. As propriedades de schema devolvem cópias."""

    execution_id: str
    call_id: str
    session_id: str | None
    specialist_id: str
    specialist_name: str
    specialist_version: int
    specialist_directory: Path
    work_id: str
    model: str | None
    reasoning_effort: str | None
    timeout_seconds: float
    working_directory: Path
    additional_directories: tuple[Path, ...]
    attachments: tuple[Path, ...]
    allowed_block_types: tuple[str, ...]
    developer_instructions: str = field(repr=False)
    prompt: str = field(repr=False)
    history: tuple[JsonObject, ...] = field(repr=False)
    request: ExecutionRequest = field(repr=False)
    _input_schema: JsonObject = field(repr=False)
    _output_schema: JsonObject | None = field(repr=False)
    _outcomes: tuple[str, ...] = field(repr=False)
    _outputs: tuple[str, ...] = field(repr=False)
    _owner: object = field(repr=False)
    _prior_turns: tuple[JsonObject, ...] = field(repr=False)

    @property
    def input_schema(self) -> dict:
        return thaw(self._input_schema)

    @property
    def output_schema(self) -> dict | None:
        return thaw(self._output_schema)

    def validate(self, raw_response: str | bytes) -> str | dict:
        """Valida o texto final do transporte com o contrato fixado por prepare."""
        if self._output_schema is None:
            if isinstance(raw_response, bytes):
                try:
                    raw_response = raw_response.decode("utf-8-sig")
                except UnicodeError as error:
                    raise OutputValidationError("A resposta textual deve estar em UTF-8.") from error
            if not isinstance(raw_response, str) or not raw_response.strip():
                raise OutputValidationError("Resposta textual vazia ou inválida.")
            return raw_response
        return validate_output(self.output_schema, raw_response, self._outcomes, self._outputs)


@dataclass(frozen=True, slots=True)
class ExecutionEvent:
    type: str
    call_id: str
    data: dict = field(default_factory=dict, repr=False)


@dataclass(frozen=True, slots=True)
class BackendResult:
    raw_response: str = field(repr=False)
    session_id: str | None = None
    exit_code: int = 0
    usage: dict | None = None
    temporary_directory: Path | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ExecutionResult:
    """Resultado de um turno concluído pelo transporte, inclusive quando o trabalho falhou."""

    execution_id: str
    call_id: str
    session_id: str | None
    started_at: datetime
    finished_at: datetime
    duration_seconds: float
    model: str | None
    reasoning_effort: str | None
    usage: dict | None
    exit_code: int
    response: dict | str = field(repr=False)
    raw_response: str = field(repr=False)
    continuation: ExecutionContinuation | None = field(repr=False)
    temporary_directory: Path | None = None

    def _result_field(self, name: str):
        return self.response["result"].get(name) if isinstance(self.response, dict) else None

    @property
    def status(self) -> str | None:
        return self._result_field("status")

    @property
    def summary(self) -> str | None:
        return self.response["summary"] if isinstance(self.response, dict) else None

    @property
    def outcome(self) -> str | None:
        return self._result_field("outcome")

    @property
    def outputs(self) -> dict | None:
        return self._result_field("outputs")

    @property
    def message_to_creator(self) -> str | dict | None:
        return self._result_field("message_to_creator")

    @property
    def reason(self) -> str | None:
        return self._result_field("reason")
