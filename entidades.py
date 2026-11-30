"""Clase abstracta que representa las entidades generales del sistema."""
from abc import ABC, abstractmethod


class EntidadBase(ABC):
    """Toda entidad (cliente, servicio, reserva) tiene un id y se describe."""

    def __init__(self, identificador: str):
        self._id = identificador

    @property
    def id(self) -> str:
        return self._id

    @abstractmethod
    def describir(self) -> str:
        """Devuelve una descripción legible de la entidad."""

    def __str__(self) -> str:
        return self.describir()
