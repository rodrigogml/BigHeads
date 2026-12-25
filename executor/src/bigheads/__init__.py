"""Integração opcional do catálogo de especialistas BigHeads."""

from .catalog import Specialist, SpecialistCatalog, Work
from .codex_cli import CodexCli
from .errors import (
    BigHeadsError, CatalogError, ConfigurationError, ExecutableNotFoundError,
    ExecutionCancelledError, ExecutionError, ExecutionTimeoutError, InputValidationError,
    OutputValidationError, SessionError, SessionMismatchError, SessionNotFoundError,
    SpecialistNotFoundError, WorkNotFoundError,
)
from .executor import BigHeadsExecutor, ExecutionBackend
from .models import (
    BackendResult, ExecutionContinuation, ExecutionEvent, ExecutionRequest,
    ExecutionResult, ExecutorConfig, PreparedCall,
)

__all__ = [
    "BigHeadsExecutor", "ExecutorConfig", "ExecutionRequest", "PreparedCall", "ExecutionResult",
    "ExecutionContinuation", "ExecutionEvent", "ExecutionBackend", "BackendResult", "CodexCli",
    "SpecialistCatalog", "Specialist", "Work",
    "BigHeadsError", "CatalogError", "ConfigurationError", "ExecutableNotFoundError",
    "ExecutionCancelledError", "ExecutionError", "ExecutionTimeoutError", "InputValidationError",
    "OutputValidationError", "SessionError", "SessionMismatchError", "SessionNotFoundError",
    "SpecialistNotFoundError", "WorkNotFoundError",
]
