"""Simulación de 15 operaciones: válidas e inválidas. El programa nunca se detiene."""
from gestor import GestorSistema
from registro import RUTA_LOG, obtener_logger
from servicios import Asesoria, AlquilerEquipo, ReservaSala

log = obtener_logger()


def titulo(n, texto):
    print(f"\n[{n:02d}] {texto}")


def main():
    log.info("===== INICIO DE LA SIMULACIÓN =====")
    g = GestorSistema()

    titulo(1, "Cliente válido (Ana)")
    ana = g.registrar_cliente("C001", "ana gómez", "ana@correo.com", "3105551234")
    titulo(2, "Cliente con correo inválido")
    g.registrar_cliente("C002", "Pedro Ruiz", "pedro-correo", "3105559999")
    titulo(3, "Cliente válido (Luis)")
    luis = g.registrar_cliente("C003", "Luis Pérez", "luis@correo.com", "3201234567")
    titulo(4, "Cliente con teléfono inválido")
    g.registrar_cliente("C004", "Marta Díaz", "marta@correo.com", "12ab")
    titulo(5, "Cliente sin nombre (parámetro faltante)")
    g.registrar_cliente("C005", correo="x@correo.com", telefono="3001112222")

    titulo(6, "Servicio válido: sala")
    sala = g.crear_servicio(ReservaSala, "S01", "Sala Innovación", 50000, capacidad=10)
    titulo(7, "Servicio inválido: sala con capacidad negativa")
    g.crear_servicio(ReservaSala, "S02", "Sala Rota", 40000, capacidad=-5)
    titulo(8, "Servicios válidos: equipo y asesoría")
    equipo = g.crear_servicio(AlquilerEquipo, "S03", "Video Beam", 15000, deposito=50000)
    asesoria = g.crear_servicio(Asesoria, "S04", "Asesoría en Python", 80000, nivel="senior")
    titulo(9, "Servicio inválido: asesoría con nivel inexistente")
    g.crear_servicio(Asesoria, "S05", "Asesoría X", 80000, nivel="maestro")

    titulo(10, "Reserva exitosa: confirmar + procesar (con IVA)")
    r1 = g.crear_reserva("R001", ana, sala, 3)
    g.ejecutar("confirmar", r1)
    g.ejecutar("procesar", r1, 0.19, 0.10)

    titulo(11, "Reserva fallida: servicio no disponible")
    equipo.disponible = False
    g.crear_reserva("R002", luis, equipo, 5)
    equipo.disponible = True

    titulo(12, "Reserva fallida: duración inválida (0 horas)")
    g.crear_reserva("R003", luis, asesoria, 0)

    titulo(13, "Procesar sin confirmar (operación no permitida)")
    r4 = g.crear_reserva("R004", luis, equipo, 24)
    g.ejecutar("procesar", r4)

    titulo(14, "Cancelar y luego intentar confirmar")
    g.ejecutar("cancelar", r4)
    g.ejecutar("confirmar", r4)

    titulo(15, "Cálculo inconsistente: descuento del 150%")
    r5 = g.crear_reserva("R005", ana, asesoria, 2)
    g.ejecutar("confirmar", r5)
    g.ejecutar("procesar", r5, 0.19, 1.5)

    titulo(16, "Reserva con cliente None (error de tipo encadenado)")
    g.crear_reserva("R006", None, sala, 2)

    print("\n" + "=" * 60)
    print(f"Clientes: {len(g.clientes)} | Servicios: {len(g.servicios)} | Reservas: {len(g.reservas)}")
    for r in g.reservas:
        print("  ", r.describir())
    print(f"\nLog de eventos y errores: {RUTA_LOG}")
    log.info("===== FIN DE LA SIMULACIÓN =====")


if __name__ == "__main__":
    main()
