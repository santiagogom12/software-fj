"""Clase Cliente con encapsulación y validaciones robustas."""
import re

from entidades import EntidadBase
from excepciones import ClienteInvalidoError, ParametroFaltanteError

_PATRON_CORREO = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")


class Cliente(EntidadBase):
    def __init__(self, identificador, nombre=None, correo=None, telefono=None):
        super().__init__(identificador)
        # Los setters (properties) validan cada dato.
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if valor is None or str(valor).strip() == "":
            raise ParametroFaltanteError("El nombre del cliente es obligatorio.")
        if not isinstance(valor, str) or len(valor.strip()) < 3 or any(c.isdigit() for c in valor):
            raise ClienteInvalidoError(f"Nombre inválido: {valor!r}")
        self.__nombre = valor.strip().title()

    @property
    def correo(self) -> str:
        return self.__correo

    @correo.setter
    def correo(self, valor):
        if valor is None:
            raise ParametroFaltanteError("El correo del cliente es obligatorio.")
        if not isinstance(valor, str) or not _PATRON_CORREO.match(valor):
            raise ClienteInvalidoError(f"Correo inválido: {valor!r}")
        self.__correo = valor.lower()

    @property
    def telefono(self) -> str:
        return self.__telefono

    @telefono.setter
    def telefono(self, valor):
        if valor is None:
            raise ParametroFaltanteError("El teléfono del cliente es obligatorio.")
        if not str(valor).isdigit() or not 7 <= len(str(valor)) <= 10:
            raise ClienteInvalidoError(f"Teléfono inválido: {valor!r} (7 a 10 dígitos)")
        self.__telefono = str(valor)

    def describir(self) -> str:
        return f"Cliente[{self.id}] {self.nombre} | {self.correo} | Tel: {self.telefono}"
