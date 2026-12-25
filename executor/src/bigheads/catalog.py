"""Leitura dos pacotes BigHeads independente do transporte de execução."""

from __future__ import annotations

import re
import stat
import tomllib
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass, field
from os import stat_result
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

from .contracts import loads_json
from .errors import CatalogError, ConfigurationError, SpecialistNotFoundError, WorkNotFoundError


_IDENTIFIER = re.compile(r"[a-z0-9][a-z0-9_-]*")


@dataclass(frozen=True, slots=True)
class Work:
    """Contrato de um trabalho, incluindo o prompt e os resultados declarados."""

    id: str
    category: str
    description: str
    startup_prompt: str
    input_schema: dict = field(repr=False)
    outcomes: Mapping[str, str]
    outputs: Mapping[str, str]


@dataclass(frozen=True, slots=True)
class Specialist:
    """Dados de uma leitura do pacote. A imagem pode faltar em catálogos legados."""

    id: str
    name: str
    description: str
    version: int
    directory: Path
    profile_path: Path
    instructions: str = field(repr=False)
    output_schema: dict = field(repr=False)
    works: Mapping[str, Work]

    def get_work(self, work_id: str) -> Work:
        if not isinstance(work_id, str) or work_id not in self.works:
            raise WorkNotFoundError(f"Trabalho {work_id!r} não encontrado em {self.id}.")
        return self.works[work_id]


def _absolute(path: Path | str) -> Path:
    if not isinstance(path, (str, Path)) or not str(path).strip() or "\x00" in str(path):
        raise ConfigurationError("Informe o caminho de um diretório de especialistas.")
    return Path(path).absolute()


def _entry(path: Path) -> stat_result:
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise CatalogError(f"O catálogo não admite redirecionamento em {path}.")
    return info


def _file(path: Path) -> None:
    info = _entry(path)
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise CatalogError(f"O arquivo do pacote precisa ser regular e sem vínculos: {path}.")


def _read(path: Path) -> bytes:
    _file(path)
    return path.read_bytes()


def _schema(path: Path) -> dict:
    try:
        schema = loads_json(_read(path))
        if not isinstance(schema, dict):
            raise ValueError("O schema deve ser um objeto JSON.")
        Draft202012Validator.check_schema(schema)
    except (ValueError, SchemaError, RecursionError) as error:
        raise CatalogError(f"Schema inválido em {path}.") from error
    return schema


def _text(table: dict, key: str) -> str:
    value = table.get(key) if isinstance(table, dict) else None
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Campo textual obrigatório ausente ou vazio: {key}.")
    return value


def _id(table: dict) -> str:
    value = _text(table, "id")
    if not _IDENTIFIER.fullmatch(value):
        raise ValueError(f"Identificador inválido: {value!r}.")
    return value


def _entries(table: dict, key: str, *, optional: bool = False) -> Iterator[tuple[str, dict]]:
    rows = table.get(key, [])
    if not isinstance(rows, list) or (not optional and not rows):
        raise ValueError(f"Lista inválida ou ausente: {key}.")
    seen = set()
    for row in rows:
        identifier = _id(row) if key == "works" else _text(row, "id")
        if identifier in seen:
            raise ValueError(f"Identificador repetido em {key}: {identifier}.")
        seen.add(identifier)
        yield identifier, row


def _work(directory: Path, identifier: str, row: dict) -> Work:
    return Work(
        id=identifier,
        category=_text(row, "category"),
        description=_text(row, "description"),
        startup_prompt=_text(row, "startup_prompt"),
        input_schema=_schema(directory / f"input-schema.{identifier}.json"),
        outcomes={k: _text(v, "description") for k, v in _entries(row, "outcomes")},
        outputs={k: _text(v, "description") for k, v in _entries(row, "outputs", optional=True)},
    )


def _has_manifest(directory: Path) -> bool:
    try:
        _file(directory / "specialist.toml")
    except FileNotFoundError:
        return False
    return True


def _directories(root: Path) -> Iterator[Path]:
    """O catálogo admite pacotes na raiz ou em um único nível de agrupamento."""
    if not stat.S_ISDIR(_entry(root).st_mode):
        raise CatalogError(f"A raiz de catálogo não é um diretório: {root}.")
    for child in root.resolve(strict=True).iterdir():
        if not stat.S_ISDIR(_entry(child).st_mode):
            continue
        if _has_manifest(child):
            yield child
        else:
            for candidate in child.iterdir():
                if stat.S_ISDIR(_entry(candidate).st_mode) and _has_manifest(candidate):
                    yield candidate


class SpecialistCatalog:
    """Consulta as raízes a cada operação, sem compartilhar dados mutáveis entre leituras."""

    def __init__(self, catalog_paths: Iterable[Path | str]):
        if isinstance(catalog_paths, (str, Path)):
            catalog_paths = (catalog_paths,)
        if not isinstance(catalog_paths, Iterable):
            raise ConfigurationError("Informe uma coleção de caminhos de catálogos.")
        self._roots = tuple(_absolute(path) for path in catalog_paths)

    def _index(self) -> dict[str, Path]:
        directories: dict[str, Path] = {}
        try:
            for root in self._roots:
                for directory in _directories(root):
                    previous = directories.setdefault(directory.name, directory)
                    if previous != directory:
                        raise CatalogError(
                            f"Especialista {directory.name} ambíguo em {previous} e {directory}."
                        )
        except OSError as error:
            raise CatalogError(f"Falha ao consultar o catálogo: {error}") from error
        return directories

    def list_specialists(self) -> tuple[Specialist, ...]:
        """Retorna os pacotes ordenados por identificador, sem escolher entre homônimos."""
        return tuple(self.load_directory(path) for _, path in sorted(self._index().items()))

    def get_specialist(self, specialist_id: str) -> Specialist:
        if not isinstance(specialist_id, str) or not _IDENTIFIER.fullmatch(specialist_id):
            raise SpecialistNotFoundError(f"Identificador de especialista inválido: {specialist_id!r}.")
        directory = self._index().get(specialist_id)
        if directory is None:
            raise SpecialistNotFoundError(f"Especialista não encontrado: {specialist_id}.")
        return self.load_directory(directory)

    def load_directory(self, path: Path | str) -> Specialist:
        """Carrega um pacote no caminho fornecido pelo consumidor, mesmo fora das raízes."""
        directory = _absolute(path)
        try:
            if not stat.S_ISDIR(_entry(directory).st_mode):
                raise CatalogError(f"O especialista precisa de um diretório: {directory}.")
            directory = directory.resolve(strict=True)
            manifest = tomllib.loads(_read(directory / "specialist.toml").decode("utf-8-sig"))
            metadata = manifest.get("specialist", {})
            identifier = _id(metadata)
            if identifier != directory.name:
                raise ValueError("O ID declarado deve coincidir com o nome do diretório.")
            version = metadata.get("version")
            if type(version) is not int or version < 1:
                raise ValueError("A versão do especialista deve ser um inteiro positivo.")
            instructions = _read(directory / "specialist.md").decode("utf-8-sig")
            if not instructions.strip():
                raise ValueError("Instruções do especialista vazias.")
            profile = directory / "profile.png"
            try:
                _file(profile)
            except FileNotFoundError:
                pass
            return Specialist(
                id=identifier,
                name=_text(metadata, "name"),
                description=_text(metadata, "short_description"),
                version=version,
                directory=directory,
                profile_path=profile,
                instructions=instructions,
                output_schema=_schema(directory / "output-schema.json"),
                works={key: _work(directory, key, row) for key, row in _entries(manifest, "works")},
            )
        except (OSError, ValueError, RecursionError) as error:
            raise CatalogError(f"Falha ao ler especialista em {directory}: {error}") from error
