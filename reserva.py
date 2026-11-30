"""Clase Reserva: integra cliente, servicio, duración y estado."""
from cliente import Cliente
from entidades import EntidadBase
from excepciones import (CalculoInconsistenteError, ErrorSoftwareFJ,
                         OperacionNoPermitidaError, ReservaInvalidaError,
                         ServicioNoDisponibleError)
from registro import obtener_logger
from servicios import Servicio

log = obtener_logger()


class Reserva(EntidadBase):
    PENDIENTE, CONFIRMADA, CANCELADA, PROCESADA = "PENDIENTE", "CONFIRMADA", "CANCELADA", "PROCESADA"

    def __init__(self, identificador, cliente, servicio, duracion):
        super().__init__(identificador)
        try:
            if not isinstance(cliente, Cliente):
                raise TypeError("cliente debe ser una instancia de Cliente")
            if not isinstance(servicio, Servicio):
                raise TypeError("servicio debe ser una instancia de Servicio")
            if not servicio.disponible:
                raise ServicioNoDisponibleError(f"'{servicio.nombre}' no está disponible.")
            servicio.validar_parametros(duracion=duracion)
        except (TypeError, ErrorSoftwareFJ) as e:
            # Encadenamiento de excepciones: conserva la causa original
            raise ReservaInvalidaError(f"No se pudo crear la reserva {identificador}: {e}") from e
        self._cliente, self._servicio, self._duracion = cliente, servicio, duracion
        self._estado = self.PENDIENTE
        self._costo_total = None

    @property
    def estado(self):
        return self._estado

    @property
    def costo_total(self):
        return self._costo_total

    def confirmar(self):
        if self._estado != self.PENDIENTE:
            raise OperacionNoPermitidaError(f"No se puede confirmar una reserva {self._estado}.")
        if not self._servicio.disponible:
            raise ServicioNoDisponibleError("El servicio dejó de estar disponible.")
        self._estado = self.CONFIRMADA
        log.info(f"Reserva {self.id} CONFIRMADA")

    def cancelar(self):
        if self._estado in (self.CANCELADA, self.PROCESADA):
            raise OperacionNoPermitidaError(f"No se puede cancelar una reserva {self._estado}.")
        self._estado = self.CANCELADA
        log.info(f"Reserva {self.id} CANCELADA")

    def procesar(self, impuesto=0.19, descuento=0.0):
        """try/except/else/finally + encadenamiento de excepciones."""
        try:
            if self._estado != self.CONFIRMADA:
                raise OperacionNoPermitidaError(
                    f"Solo se procesan reservas CONFIRMADAS (actual: {self._estado}).")
            self._servicio.validar_parametros(duracion=self._duracion)
            costo = self._servicio.calcular_costo(self._duracion, impuesto, descuento)
        except ErrorSoftwareFJ:
            raise
        except Exception as e:
            raise CalculoInconsistenteError("Fallo inesperado al procesar la reserva.") from e
        else:
            self._costo_total = costo
            self._estado = self.PROCESADA
            log.info(f"Reserva {self.id} PROCESADA. Total: ${costo:,.2f}")
            return costo
        finally:
            log.info(f"Fin del intento de procesamiento de la reserva {self.id}")

    def describir(self) -> str:
        costo = f"${self._costo_total:,.2f}" if self._costo_total is not None else "N/A"
        return (f"Reserva[{self.id}] {self._cliente.nombre} -> {self._servicio.nombre} | "
                f"{self._duracion}h | {self._estado} | Total: {costo}")
