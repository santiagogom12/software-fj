"""Clase abstracta Servicio y tres servicios especializados (polimorfismo)."""
from abc import ABC, abstractmethod

from entidades import EntidadBase
from excepciones import (CalculoInconsistenteError, ParametroFaltanteError,
                         ServicioInvalidoError)


class Servicio(EntidadBase, ABC):
    def __init__(self, identificador, nombre=None, tarifa_hora=None):
        super().__init__(identificador)
        if nombre is None or str(nombre).strip() == "":
            raise ParametroFaltanteError("El nombre del servicio es obligatorio.")
        if tarifa_hora is None:
            raise ParametroFaltanteError("La tarifa por hora es obligatoria.")
        if not isinstance(tarifa_hora, (int, float)) or tarifa_hora <= 0:
            raise ServicioInvalidoError(f"Tarifa inválida: {tarifa_hora!r}")
        self._nombre = str(nombre).strip()
        self._tarifa_hora = float(tarifa_hora)
        self._disponible = True

    @property
    def nombre(self):
        return self._nombre

    @property
    def disponible(self) -> bool:
        return self._disponible

    @disponible.setter
    def disponible(self, valor: bool):
        self._disponible = bool(valor)

    # ---- Métodos abstractos (cada servicio los sobrescribe) ----
    @abstractmethod
    def calcular_costo(self, duracion, impuesto=0.0, descuento=0.0) -> float:
        """Costo total. Sobrecarga simulada con parámetros opcionales:
        calcular_costo(h) | calcular_costo(h, iva) | calcular_costo(h, iva, desc)."""

    @abstractmethod
    def validar_parametros(self, duracion=None, **kwargs) -> bool:
        """Valida los parámetros de uso del servicio."""

    # ---- Utilidades comunes ----
    def _validar_duracion(self, duracion):
        if duracion is None:
            raise ParametroFaltanteError("La duración es obligatoria.")
        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ServicioInvalidoError(f"Duración inválida: {duracion!r}")

    def _aplicar_impuesto_descuento(self, base, impuesto, descuento):
        if not 0 <= descuento < 1:
            raise CalculoInconsistenteError(f"Descuento fuera de rango (0-1): {descuento}")
        if not 0 <= impuesto <= 1:
            raise CalculoInconsistenteError(f"Impuesto fuera de rango (0-1): {impuesto}")
        total = base * (1 - descuento) * (1 + impuesto)
        if total < 0:
            raise CalculoInconsistenteError("El costo total resultó negativo.")
        return round(total, 2)


class ReservaSala(Servicio):
    def __init__(self, identificador, nombre=None, tarifa_hora=None, capacidad=None):
        super().__init__(identificador, nombre, tarifa_hora)
        if capacidad is None:
            raise ParametroFaltanteError("La capacidad de la sala es obligatoria.")
        if not isinstance(capacidad, int) or capacidad <= 0:
            raise ServicioInvalidoError(f"Capacidad inválida: {capacidad!r}")
        self._capacidad = capacidad

    def validar_parametros(self, duracion=None, **kwargs) -> bool:
        self._validar_duracion(duracion)
        if duracion > 12:
            raise ServicioInvalidoError("Una sala no se puede reservar por más de 12 horas.")
        personas = kwargs.get("personas")
        if personas is not None and personas > self._capacidad:
            raise ServicioInvalidoError(f"Excede la capacidad ({self._capacidad}).")
        return True

    def calcular_costo(self, duracion, impuesto=0.0, descuento=0.0) -> float:
        self._validar_duracion(duracion)
        return self._aplicar_impuesto_descuento(self._tarifa_hora * duracion, impuesto, descuento)

    def describir(self) -> str:
        return f"Sala '{self._nombre}' (cap. {self._capacidad}) - ${self._tarifa_hora:,.0f}/h"


class AlquilerEquipo(Servicio):
    def __init__(self, identificador, nombre=None, tarifa_hora=None, deposito=0.0):
        super().__init__(identificador, nombre, tarifa_hora)
        if not isinstance(deposito, (int, float)) or deposito < 0:
            raise ServicioInvalidoError(f"Depósito inválido: {deposito!r}")
        self._deposito = float(deposito)

    def validar_parametros(self, duracion=None, **kwargs) -> bool:
        self._validar_duracion(duracion)
        if duracion > 72:
            raise ServicioInvalidoError("Un equipo no se alquila por más de 72 horas.")
        return True

    def calcular_costo(self, duracion, impuesto=0.0, descuento=0.0) -> float:
        self._validar_duracion(duracion)
        base = self._tarifa_hora * duracion + self._deposito  # el depósito se suma
        return self._aplicar_impuesto_descuento(base, impuesto, descuento)

    def describir(self) -> str:
        return f"Equipo '{self._nombre}' - ${self._tarifa_hora:,.0f}/h + depósito ${self._deposito:,.0f}"


class Asesoria(Servicio):
    RECARGOS = {"junior": 1.0, "senior": 1.5, "experto": 2.0}

    def __init__(self, identificador, nombre=None, tarifa_hora=None, nivel="junior"):
        super().__init__(identificador, nombre, tarifa_hora)
        if nivel not in self.RECARGOS:
            raise ServicioInvalidoError(f"Nivel inválido: {nivel!r} {list(self.RECARGOS)}")
        self._nivel = nivel

    def validar_parametros(self, duracion=None, **kwargs) -> bool:
        self._validar_duracion(duracion)
        if duracion > 8:
            raise ServicioInvalidoError("Una asesoría no puede superar 8 horas.")
        return True

    def calcular_costo(self, duracion, impuesto=0.0, descuento=0.0) -> float:
        self._validar_duracion(duracion)
        base = self._tarifa_hora * duracion * self.RECARGOS[self._nivel]
        return self._aplicar_impuesto_descuento(base, impuesto, descuento)

    def describir(self) -> str:
        return f"Asesoría '{self._nombre}' nivel {self._nivel} - ${self._tarifa_hora:,.0f}/h"
