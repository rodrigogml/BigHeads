"""Composição de um turno a partir do pacote e das opções do consumidor."""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path
from uuid import uuid4

from .catalog import Specialist, SpecialistCatalog, Work
from .contracts import effective_schema, freeze, thaw, validate_inputs
from .errors import ConfigurationError, InputValidationError, SessionMismatchError, SessionNotFoundError
from .models import ExecutionContinuation, ExecutionRequest, ExecutorConfig, PreparedCall


_PAIR = {"message_to_creator", "creator_response"}


def _instructions(
    config: ExecutorConfig, request: ExecutionRequest, specialist: Specialist,
    work: Work, structured: bool, blocks: tuple[str, ...],
) -> str:
    lines = [
        *config.developer_instructions, *request.developer_instructions,
        specialist.instructions,
        f"Execute o trabalho `{work.id}`. {work.description}",
        f"Resolva referências do especialista a partir de `{specialist.directory}`.",
        f"Diretório de trabalho do consumidor: `{request.working_directory}`.",
    ]
    for root in config.catalog_paths:
        if root.name == "catalog" and specialist.directory.is_relative_to(root.resolve()):
            lines.append(f"A raiz do BigHeads fica em `{root.resolve().parent}`.")
            break
    if structured:
        lines.extend([
            "Entregue o JSON final conforme o schema de saída desta chamada.",
            "Outcomes deste trabalho: " + ", ".join(work.outcomes) + ".",
            "Variáveis de saída deste trabalho: " + (", ".join(work.outputs) or "nenhuma") + ".",
        ])
        if blocks:
            lines.append("Blocos disponíveis em message_to_creator: " + ", ".join(blocks) + ".")
    else:
        lines.append("Responda em linguagem natural conforme as instruções do trabalho.")
    return "\n\n".join(lines)


def _prompt(request: ExecutionRequest, work: Work, pair: dict | None = None) -> str:
    if request.inputs is None:
        if pair is None:
            return request.prompt
        return request.prompt + "\n\nRetomada do trabalho:\n" + json.dumps(pair, ensure_ascii=False)
    inputs = thaw(request.inputs)
    if pair is not None:
        inputs.update(pair)
    validate_inputs(work.input_schema, inputs)
    return json.dumps(inputs, ensure_ascii=False, allow_nan=False)


def _check_paths(request: ExecutionRequest) -> None:
    for path in (request.working_directory, *request.additional_directories):
        if not path.is_dir():
            raise ConfigurationError(f"Diretório inacessível: {path}.")
    for image in request.attachments:
        if not image.is_file():
            raise ConfigurationError(f"Anexo inacessível: {image}.")


def _resume_turn(state: ExecutionContinuation, answer: str | None) -> dict:
    turn = {"status": state.status, "summary": state.summary}
    if state.status == "needs_creator":
        if not isinstance(answer, str) or not answer.strip() or "\0" in answer:
            raise InputValidationError("needs_creator exige uma resposta do criador.")
        try:
            answer.encode("utf-8")
        except UnicodeError as error:
            raise InputValidationError("A resposta do criador deve estar em UTF-8.") from error
        turn.update(message_to_creator=thaw(state.message_to_creator), creator_response=answer)
    elif answer is not None:
        raise InputValidationError("continue não espera uma resposta do criador.")
    return turn


class CallBuilder:
    def __init__(self, config: ExecutorConfig):
        self.config = config
        self.catalog = SpecialistCatalog(config.catalog_paths)
        self.owner = object()

    def build(
        self, request: ExecutionRequest, *, state: ExecutionContinuation | None = None,
        creator_response: str | None = None, reconstruct: bool = False,
        recovery: bool = False, attachments: tuple[Path, ...] = (),
    ) -> PreparedCall:
        if not isinstance(request, ExecutionRequest):
            raise ConfigurationError("Esperada uma ExecutionRequest.")
        if type(reconstruct) is not bool or type(recovery) is not bool:
            raise ConfigurationError("reconstruct e recovery exigem valores booleanos.")
        config = self.config
        specialist = (self.catalog.get_specialist(request.specialist_id) if request.specialist_id
                      else self.catalog.load_directory(request.specialist_path))
        if state and (state.specialist_id != specialist.id or state.specialist_version != specialist.version
                      or state.specialist_directory != specialist.directory):
            raise SessionMismatchError("O pacote original do especialista mudou desde a pausa.")
        work = specialist.get_work(request.work_id)
        accepts_pair = _PAIR <= work.input_schema.get("properties", {}).keys()
        structured = config.structured_output if request.structured_output is None else request.structured_output
        schema, blocks = None, ()
        if structured:
            schema, blocks = effective_schema(
                specialist.output_schema, config.supported_block_types,
                request.allowed_block_types,
            )
        elif state or request.allowed_block_types is not None:
            raise ConfigurationError("Retomadas e seleção de blocos exigem saída estruturada.")

        session_id = None
        history = previous = ()
        current = request
        if state:
            turn = _resume_turn(state, creator_response)
            previous = (*state.history, freeze(turn))
            if reconstruct:
                pair = {key: turn[key] for key in _PAIR} if state.status == "needs_creator" else None
                if pair and request.inputs is not None and not accepts_pair:
                    raise InputValidationError("O trabalho exige a sessão original para responder ao criador.")
                prompt = _prompt(request, work, pair)
                history = state.history if pair else previous
            else:
                if not state.session_id:
                    raise SessionNotFoundError("Sessão ausente. Solicite reconstrução explícita.")
                session_id = state.session_id
                prompt = creator_response or "Continue a execução a partir do ponto informado no último resumo."
            # Na mesma sessão as imagens anteriores já fazem parte da conversa.
            current = replace(request, attachments=attachments)
            request = replace(request, attachments=(*request.attachments, *current.attachments))
            if reconstruct:
                current = request
        else:
            keys = _PAIR.intersection(request.inputs or {})
            if keys and not (recovery and keys == _PAIR and accepts_pair):
                raise InputValidationError("Use a retomada para enviar message_to_creator e creator_response.")
            prompt = _prompt(request, work)
            if keys:
                # Importação explícita de uma pausa antiga sem registro da sessão.
                original = thaw(request.inputs)
                previous = (freeze({key: original.pop(key) for key in _PAIR}),)
                request = replace(request, inputs=original)

        _check_paths(current)
        return PreparedCall(
            execution_id=state.execution_id if state else str(uuid4()), call_id=str(uuid4()),
            session_id=session_id, specialist_id=specialist.id, specialist_name=specialist.name,
            specialist_version=specialist.version, specialist_directory=specialist.directory,
            work_id=work.id, model=request.model or config.model,
            reasoning_effort=request.reasoning_effort or config.reasoning_effort,
            timeout_seconds=request.timeout_seconds if request.timeout_seconds is not None else config.timeout_seconds,
            working_directory=request.working_directory, additional_directories=request.additional_directories,
            attachments=current.attachments, allowed_block_types=blocks,
            developer_instructions=_instructions(config, request, specialist, work, structured, blocks),
            prompt=prompt, history=history, request=request, _input_schema=freeze(work.input_schema),
            _output_schema=freeze(schema), _outcomes=tuple(work.outcomes), _outputs=tuple(work.outputs),
            _owner=self.owner, _prior_turns=previous,
        )
