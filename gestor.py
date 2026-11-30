"""Gestor del sistema: maneja listas internas (sin base de datos)."""
from cliente import Cliente
from excepciones import ErrorSoftwareFJ
from registro import obtener_logger
from reserva import Reserva

log = obtener_logger()


class GestorSistema:
    def __init__(self):
        self.clientes, self.servicios, self.reservas = [], [], []

    def _fallo(self, operacion, error):
        causa = f" | causa: {error.__cause__!r}" if error.__cause__ else ""
        log.error(f"{operacion} -> {type(error).__name__}: {error}{causa}")
        print(f"   [ERROR controlado] {type(error).__name__}: {error}")

    def registrar_cliente(self, *args, **kwargs):
        try:
            cliente = Cliente(*args, **kwargs)
            if any(c.id == cliente.id for c in self.clientes):
                raise ErrorSoftwareFJ(f"Ya existe un cliente con id {cliente.id}.")
        except Exception as e:
            self._fallo("registrar_cliente", e)
            return None
        else:
            self.clientes.append(cliente)
            log.info(f"Cliente registrado: {cliente.describir()}")
            print(f"   OK: {cliente.describir()}")
            return cliente

    def crear_servicio(self, clase, *args, **kwargs):
        try:
            servicio = clase(*args, **kwargs)
        except Exception as e:
            self._fallo(f"crear_servicio({clase.__name__})", e)
            return None
        else:
            self.servicios.append(servicio)
            log.info(f"Servicio creado: {servicio.describir()}")
            print(f"   OK: {servicio.describir()}")
            return servicio

    def crear_reserva(self, identificador, cliente, servicio, duracion):
        try:
            reserva = Reserva(identificador, cliente, servicio, duracion)
        except Exception as e:
            self._fallo("crear_reserva", e)
            return None
        else:
            self.reservas.append(reserva)
            log.info(f"Reserva creada: {reserva.describir()}")
            print(f"   OK: {reserva.describir()}")
            return reserva

    def ejecutar(self, operacion, reserva, *args, **kwargs):
        """Ejecuta confirmar/cancelar/procesar de forma segura."""
        try:
            if reserva is None:
                raise ErrorSoftwareFJ("No hay reserva sobre la cual operar.")
            resultado = getattr(reserva, operacion)(*args, **kwargs)
        except Exception as e:
            self._fallo(f"{operacion}", e)
            return None
        else:
            print(f"   OK: {reserva.describir()}")
            return resultado
