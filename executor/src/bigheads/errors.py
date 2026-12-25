"""Falhas técnicas da biblioteca. O estado 'failed' é uma resposta do trabalho."""


class BigHeadsError(Exception):
    """Erro da integração com o catálogo ou da execução."""


class ConfigurationError(BigHeadsError):
    """Opções incompatíveis ou inválidas antes de iniciar uma chamada."""


class CatalogError(BigHeadsError):
    """Pacote ilegível, inconsistente ou ambíguo."""


class SpecialistNotFoundError(CatalogError):
    """O especialista não consta das raízes configuradas."""


class WorkNotFoundError(CatalogError):
    """O pacote não declara o trabalho solicitado."""


class InputValidationError(BigHeadsError):
    """Entrada incompatível com o contrato do trabalho."""


class OutputValidationError(BigHeadsError):
    """Resposta inválida ou resultado não autorizado pelo trabalho."""


class ExecutionError(BigHeadsError):
    """O transporte não entregou uma resposta final confiável."""


class ExecutableNotFoundError(ExecutionError):
    """O executável solicitado não está disponível."""


class ExecutionTimeoutError(ExecutionError):
    """O processo excedeu o tempo de execução."""


class ExecutionCancelledError(ExecutionError):
    """O consumidor solicitou o cancelamento da chamada."""


class SessionError(ExecutionError):
    """Não foi possível retomar a execução com segurança."""


class SessionNotFoundError(SessionError):
    """A retomada exige a sessão original ou uma reconstrução explícita."""


class SessionMismatchError(SessionError):
    """A identidade da sessão ou do trabalho mudou durante a retomada."""
