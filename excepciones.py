"""Excepciones personalizadas de Software FJ."""


class ErrorSoftwareFJ(Exception):
    """Excepción base del sistema; todas las demás heredan de ella."""


class ClienteInvalidoError(ErrorSoftwareFJ):
    """Datos de cliente inválidos."""


class ServicioInvalidoError(ErrorSoftwareFJ):
    """Datos o parámetros de servicio inválidos."""


class ParametroFaltanteError(ErrorSoftwareFJ):
    """Falta un parámetro obligatorio."""


class ServicioNoDisponibleError(ErrorSoftwareFJ):
    """El servicio no está disponible para reservar."""


class ReservaInvalidaError(ErrorSoftwareFJ):
    """Intento de reserva incorrecto."""


class OperacionNoPermitidaError(ErrorSoftwareFJ):
    """Operación no permitida para el estado actual."""


class CalculoInconsistenteError(ErrorSoftwareFJ):
    """Cálculo de costos con valores inconsistentes."""
