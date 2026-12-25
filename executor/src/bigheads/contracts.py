"""Validação do contrato do trabalho e seleção dos blocos da chamada."""

from __future__ import annotations

import json
from collections.abc import Mapping
from types import MappingProxyType
from urllib.parse import unquote

from jsonschema import Draft202012Validator
from referencing import Registry
from referencing.exceptions import Unresolvable

from .errors import ConfigurationError, InputValidationError, OutputValidationError


def freeze(value):
    """Copia estruturas JSON para que o chamador não altere dados já preparados."""
    if isinstance(value, Mapping):
        return MappingProxyType({key: freeze(item) for key, item in value.items()})
    if isinstance(value, (list, tuple)):
        return tuple(freeze(item) for item in value)
    return value


def thaw(value):
    """Retorna uma cópia independente que pode ser serializada como JSON."""
    if isinstance(value, Mapping):
        return {key: thaw(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [thaw(item) for item in value]
    return value


def _unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Objeto JSON com chaves repetidas.")
    return result


def loads_json(raw: str | bytes):
    """Lê JSON UTF-8 e rejeita duplicação, Unicode inválido e números não finitos."""
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8")
    if not isinstance(raw, str):
        raise ValueError("Esperado JSON em texto ou bytes UTF-8.")
    try:
        value = json.loads(raw.removeprefix("\ufeff"), object_pairs_hook=_unique_object)
        # O decodificador também aceita Infinity e escapes Unicode sem par.
        json.dumps(value, ensure_ascii=False, allow_nan=False).encode("utf-8")
        return value
    except RecursionError:
        raise ValueError("Aninhamento excessivo no JSON.") from None


def _validate(schema, instance, error_type):
    try:
        validator = Draft202012Validator(thaw(schema), registry=Registry())
        error = next(validator.iter_errors(instance), None)
    except (Unresolvable, RecursionError, ArithmeticError):
        raise error_type("Não foi possível validar o documento com o schema local.") from None
    if error:
        # A mensagem padrão de jsonschema pode reproduzir toda a entrada ou saída.
        location = "/".join(map(str, error.absolute_schema_path))
        raise error_type(f"Documento incompatível com a regra do schema em /{location}.")


def validate_inputs(schema: dict, inputs: dict) -> None:
    """Valida as entradas contra o contrato completo, inclusive ao mudar de canal."""
    try:
        data = thaw(inputs)
        json.dumps(data, ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (TypeError, ValueError, RecursionError):
        raise InputValidationError("As entradas precisam ser serializáveis em JSON UTF-8.") from None
    if not isinstance(data, dict):
        raise InputValidationError("As entradas do trabalho devem formar um objeto.")
    _validate(schema, data, InputValidationError)


def _resolve(root: dict, node: dict) -> dict:
    """Expande só o caminho editado. Outras referências à definição ficam intactas."""
    seen = set()
    while "$ref" in node:
        ref = node["$ref"]
        if not ref.startswith("#/") or ref in seen:
            raise ConfigurationError("A seleção exige referências locais sem ciclos.")
        seen.add(ref)
        target = root
        for part in unquote(ref[2:]).split("/"):
            key = part.replace("~1", "/").replace("~0", "~")
            target = target[int(key)] if isinstance(target, list) else target[key]
        extra = {k: v for k, v in node.items() if k != "$ref"}
        if (extra.keys() & target.keys()) - {"title", "description"}:
            raise ConfigurationError("Referência local com restrições sobrepostas.")
        node = {**thaw(target), **extra}
    return node


def _discriminator(root: dict, variant: dict, name: str) -> str:
    prop = _resolve(root, _resolve(root, variant)["properties"][name])
    value = prop.get("const")
    if value is None and len(prop.get("enum", ())) == 1:
        value = prop["enum"][0]
    if not isinstance(value, str) or not value.strip():
        raise ConfigurationError(f"Cada alternativa deve identificar um único {name}.")
    return value


def _types(names) -> set[str]:
    if not isinstance(names, (tuple, list)) or not all(isinstance(n, str) and n.strip() for n in names):
        raise ConfigurationError("Tipos de bloco devem formar uma lista de nomes.")
    return set(names)


def _filter_message(root, message, supported, allowed):
    possible = _types(supported)
    if allowed is not None:
        possible &= _types(allowed)

    props = message["properties"]
    blocks = props["blocks"] = _resolve(root, props["blocks"])
    items = blocks["items"] = _resolve(root, blocks["items"])
    variants = items["anyOf"]
    selected = {}
    for variant in variants:
        name = _discriminator(root, variant, "type")
        if name in possible:
            if name in selected:
                raise ConfigurationError("O catálogo repete um tipo de bloco.")
            selected[name] = variant
    if not selected:
        raise ConfigurationError("Nenhum tipo de bloco disponível para a chamada.")
    if len(selected) != len(variants):
        items["anyOf"] = list(selected.values())
        for node in (message, blocks, items):
            node.pop("description", None)
            node.pop("examples", None)
        message["description"] = (
            "Organize os blocos na ordem de leitura. Os tipos disponíveis são " + ", ".join(selected) + "."
        )
    return tuple(selected)


def effective_schema(
    schema: dict,
    supported: tuple[str, ...],
    allowed: tuple[str, ...] | None,
) -> tuple[dict, tuple[str, ...]]:
    """Prepara exclusivamente a saída desta chamada, preservando os pacotes legados."""
    try:
        root = thaw(schema)
        props = root["properties"]
        result = _resolve(root, props["result"])
        variants = result["anyOf"]
        requests = [v for v in variants if _discriminator(root, v, "status") == "needs_creator"]
        if not requests:
            return root, ()
        if len(requests) != 1:
            raise ConfigurationError("O pacote deve ter uma única variante needs_creator.")
        variant = requests[0]

        branch = _resolve(root, variant)
        fields = branch["properties"]
        message = _resolve(root, fields["message_to_creator"])
        if message.get("type") == "string":
            return root, ()

        props["result"] = result
        variants[variants.index(variant)] = branch
        fields["message_to_creator"] = message
        return root, _filter_message(root, message, supported, allowed)
    except (KeyError, TypeError, IndexError, ValueError, AttributeError, RecursionError):
        raise ConfigurationError("Schema de saída incompatível com a estrutura do trabalho.") from None


def _text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


_RESULT_FIELDS = {
    "continue": {"status"},
    "failed": {"status", "reason"},
    "completed": {"status", "outcome", "outputs"},
    "needs_creator": {"status", "message_to_creator"},
}


def validate_output(
    schema: dict,
    raw: str | bytes,
    outcomes: tuple[str, ...],
    outputs: tuple[str, ...],
) -> dict:
    """Confere o schema usado na geração e as declarações do trabalho selecionado."""
    try:
        response = loads_json(raw)
    except ValueError:
        raise OutputValidationError("A resposta precisa ser um documento JSON UTF-8 válido.") from None
    _validate(schema, response, OutputValidationError)
    if (not isinstance(response, dict) or response.keys() != {"result", "summary"}
            or not _text(response["summary"]) or not isinstance(response["result"], dict)):
        raise OutputValidationError("Esperados result e um summary preenchido.")

    result = response["result"]
    status = result.get("status")
    if not isinstance(status, str) or status not in _RESULT_FIELDS:
        raise OutputValidationError("Estado de trabalho desconhecido.")
    if result.keys() - _RESULT_FIELDS[status]:
        raise OutputValidationError("Campo incompatível com o estado de trabalho.")
    if status == "completed":
        variables = result.get("outputs", {})
        if result.get("outcome") not in outcomes:
            raise OutputValidationError("Outcome não declarado pelo trabalho.")
        if not isinstance(variables, dict) or variables.keys() - set(outputs):
            raise OutputValidationError("Variáveis de saída não declaradas pelo trabalho.")
    elif status == "needs_creator":
        message = result.get("message_to_creator")
        structured = (
            isinstance(message, dict)
            and "version" in message
            and isinstance(message.get("blocks"), list)
            and message["blocks"]
        )
        if not (_text(message) or structured):
            raise OutputValidationError("Solicitação ao criador vazia ou não admitida pelo trabalho.")
    elif status == "failed":
        if not _text(result.get("reason")):
            raise OutputValidationError("Uma falha exige um motivo.")
    return response
