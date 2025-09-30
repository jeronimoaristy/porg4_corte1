from persona import Persona
from trayecto import Trayecto
from transporte import Transporte


lista_transportes: list[Transporte] = []

def registrar_transporte():
    print("\n=== Registrar Transporte ===")
    while True:
        try:
            print("1. Buseta interveredal")
            print("2. Buseta intermunicipal")
            print("3. Moto-taxi")
            opcion = int(input("Seleccione el tipo de transporte (1-3): "))
            if opcion not in [1, 2, 3]:
                raise ValueError("Debe elegir una opción entre 1 y 3.")
            break
        except ValueError as error:
            print(f"Error: {error}")

    if opcion == 1:
        tipo = "buseta interveredal"
    elif opcion == 2:
        tipo = "buseta intermunicipal"
    else:
        tipo = "moto-taxi"

    placa = input("Ingrese la placa del transporte: ")
    transporte = Transporte(tipo, placa)
    lista_transportes.append(transporte)
    print(f" Transporte {tipo} con placa {placa} registrado con éxito.\n")


def registrar_trayecto():
    print("\n=== Registrar Trayecto ===")
    if not lista_transportes:
        print(" No hay transportes registrados todavía.\n")
        return

    for i, t in enumerate(lista_transportes):
        print(f"{i+1}. {t.tipo} - Placa: {t.placa}")

    idx = int(input("Seleccione el transporte: ")) - 1
    if idx < 0 or idx >= len(lista_transportes):
        print(" Opción inválida.\n")
        return

    origen = input("Ingrese el origen: ")
    destino = input("Ingrese el destino: ")
    hora_inicio = input("Hora de inicio: ")
    hora_fin = input("Hora de fin: ")
    precio = float(input("Precio del pasaje: "))

    trayecto = Trayecto(origen, destino, hora_inicio, hora_fin, precio)
    lista_transportes[idx].agregar_trayecto(trayecto)

    print(f" Trayecto {origen} → {destino} registrado con éxito.\n")


def registrar_pasajero():
    print("\n=== Registrar Pasajero ===")
    if not lista_transportes:
        print(" No hay transportes registrados todavía.\n")
        return

    for i, t in enumerate(lista_transportes):
        print(f"{i+1}. {t.tipo} - Placa: {t.placa}")

    idx_t = int(input("Seleccione el transporte: ")) - 1
    if idx_t < 0 or idx_t >= len(lista_transportes):
        print(" Opción inválida.\n")
        return

    transporte = lista_transportes[idx_t]
    if not transporte.trayectos:
        print(" Este transporte no tiene trayectos aún.\n")
        return

    for j, tr in enumerate(transporte.trayectos):
        print(f"{j+1}. {tr.origen} → {tr.destino} ({tr.hora_inicio}-{tr.hora_fin})")

    idx_tr = int(input("Seleccione el trayecto: ")) - 1
    if idx_tr < 0 or idx_tr >= len(transporte.trayectos):
        print(" Opción inválida.\n")
        return

    nombre = input("Nombre pasajero: ")
    edad = int(input("Edad: "))
    genero = input("Género (M/F): ")

    pasajero = Persona(nombre, edad, genero)
    transporte.trayectos[idx_tr].agregar_pasajero(pasajero)

    print(f" Pasajero {nombre} registrado en el trayecto {transporte.trayectos[idx_tr].origen} → {transporte.trayectos[idx_tr].destino}.\n")


def mostrar_estadisticas():
    print("\n=== Estadísticas ===")
    total_empresa = 0
    descuentos_totales = 0
    descuentos_femeninos = 0
    buseta_mas_recaudo = None
    max_recaudo_buseta = 0
    ruta_menos_recaudo = None
    min_recaudo_ruta = float("inf")
    total_interveredal = 0
    total_intermunicipal = 0

    for t in lista_transportes:
        recaudado_transporte = t.total_recaudado()
        total_empresa += recaudado_transporte

        
        if t.tipo == "buseta intermunicipal" and recaudado_transporte > max_recaudo_buseta:
            max_recaudo_buseta = recaudado_transporte
            buseta_mas_recaudo = t

        
        for tr in t.trayectos:
            recaudado_trayecto = tr.total_recaudado()

           
            if recaudado_trayecto < min_recaudo_ruta:
                min_recaudo_ruta = recaudado_trayecto
                ruta_menos_recaudo = f"{tr.origen} → {tr.destino}"

            
            if t.tipo == "buseta interveredal" or t.tipo == "moto-taxi":
                total_interveredal += recaudado_trayecto
            elif t.tipo == "buseta intermunicipal":
                total_intermunicipal += recaudado_trayecto

            for p in tr.pasajeros:
                if p.descuento_edad():
                    descuentos_totales += tr.precio * 0.2
                    if p.genero.lower() == "f":
                        descuentos_femeninos += tr.precio * 0.2

    print(f"1. Valor total recaudado en la empresa: {total_empresa}")
    if buseta_mas_recaudo:
        print(f"2. Buseta intermunicipal con más recaudo: {buseta_mas_recaudo.placa} (${max_recaudo_buseta})")
    if ruta_menos_recaudo:
        print(f"3. Ruta que menos recauda: {ruta_menos_recaudo} (${min_recaudo_ruta})")
    if total_interveredal > total_intermunicipal:
        print("4. Los transportes interveredales (busetas interveredales + moto-taxis) dejan más dinero.")
    else:
        print("4. Los transportes intermunicipales dejan más dinero.")
    print(f" Total descuentos otorgados: {descuentos_totales}")
    print(f" Total descuentos a pasajeras femeninas menores de edad: {descuentos_femeninos}\n")


def mostrar_menu():
    opcion = 0
    while opcion != 5:
        print("\n=== Menú Principal ===")
        print("1. Registrar Transporte")
        print("2. Registrar Trayecto")
        print("3. Registrar Pasajero")
        print("4. Mostrar Estadísticas")
        print("5. Salir")
        try:
            opcion = int(input("Seleccione una opción: "))
            if opcion == 1:
                registrar_transporte()
            elif opcion == 2:
                registrar_trayecto()
            elif opcion == 3:
                registrar_pasajero()
            elif opcion == 4:
                mostrar_estadisticas()
            elif opcion == 5:
                print("Saliendo del sistema...")
            else:
                print(" Opción inválida, intente de nuevo.")
        except ValueError:
            print(" Entrada inválida, debe ser un número.")


def main():
    mostrar_menu()


if __name__ == "__main__":
    main()
