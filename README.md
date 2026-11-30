# Software FJ – Sistema Integral de Gestión de Clientes, Servicios y Reservas

Curso Programación (213023) – UNAD. Python 3.8+, sin bases de datos ni librerías externas.

## Ejecución
    python main.py

## Estructura
| Archivo | Contenido |
|---|---|
| `entidades.py` | Clase abstracta `EntidadBase` |
| `cliente.py` | `Cliente` (atributos privados, properties con validación) |
| `servicios.py` | `Servicio` (abstracta) + `ReservaSala`, `AlquilerEquipo`, `Asesoria` |
| `reserva.py` | `Reserva` (confirmar, cancelar, procesar) |
| `gestor.py` | `GestorSistema` (listas internas, manejo seguro de operaciones) |
| `excepciones.py` | Excepciones personalizadas |
| `registro.py` | Configuración del archivo de logs |
| `main.py` | Simulación de 16 operaciones válidas e inválidas |
| `logs/software_fj.log` | Registro de eventos y errores |

## Conceptos aplicados
- **Abstracción:** `EntidadBase` y `Servicio` (métodos abstractos).
- **Herencia:** `Cliente`, `Servicio` y `Reserva` heredan de `EntidadBase`; 3 servicios heredan de `Servicio`.
- **Polimorfismo:** `calcular_costo`, `describir` y `validar_parametros` se sobrescriben en cada servicio.
- **Encapsulación:** atributos privados (`__nombre`) y `@property` con validación.
- **Sobrecarga:** `calcular_costo(duracion)`, `(duracion, impuesto)`, `(duracion, impuesto, descuento)` mediante parámetros opcionales (Python no soporta sobrecarga nativa).
- **Excepciones:** personalizadas, `try/except`, `try/except/else`, `try/except/finally` y encadenamiento con `raise ... from e` (ver `Reserva.__init__` y `Reserva.procesar`).
