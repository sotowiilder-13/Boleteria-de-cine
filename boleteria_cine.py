funciones= [
    {"nombre": "Aventura:", "precio:": 16000, "sillas": list(range(1,13))},
    {"nombre": "Comedia:", "precio:": 14000, "sillas": list(range(1,13))},
    {"nombre": "Misterio:", "precio:": 18000, "sillas": list(range(1,13))},
]

compras = []

def mostrar_funciones(funciones):
    for funcion in funciones:
        print("\nFuncion", funcion["nombre"])
        print("precio", funcion["precio"])
        print("sillas disponibles", funcion["sillas"])

def menu():
    print("\nBoleteria de cine pase sin miedo")
    print("1. Mostrar funciones")
    print("2. Comprar ticket")
    print("3. Consultar compra")
    print("4. Buscar cliente")
    print("5. Modificar cliente")
    print("6. Cancelar compra")
    print("7. Resumen por funcion")
    print("8. Salir")

    opcion = input("Ingrese una opcion : ")
    return opcion

def calcular_total(precio, cantidad, cargo):
    total = (precio + cargo) * cantidad

    if cantidad >= 4:
        total = total - (total * 0.15)

    return total

def registrar_compra(funciones, comprar):
    cliente = input("Ingrese su nombre: ")

    mostrar_funciones(funciones)
    nombre = input("Ingrese el nombre de la funcion a ver: ")

    for funcion in funciones:
        if funcion["nombre"].lower() == nombre.lower():
            cantidad = int(input("Cuantas entradas quiere comprar?: "))
            if cantidad <= 0 or cantidad > len(funcion["sillas"]):
                print("cantidad no disponible")
                return

            sillas = []

            while len(sillas) < cantidad:

                silla = int(input("Ingrese las sillas que desea 1 por 1: "))
                if silla in funcion["sillas"] and silla not in sillas:
                    sillas.append(silla)

                else:
                    print("Silla no disponible")

            cargo = float(input("Cargo por entrada: "))
            if cargo < 0:
                print("El cargo no puede ser negativo")
                return

            total = calcular_total(funcion["precio"], cantidad, cargo)

            for silla in sillas:
                funcion["sillas"].remove(silla)

            compra = {
                "numero": len(comprar) + 1,
                "cliente": cliente,
                "funcion": funcion["nombre"],
                "cantidad": cantidad,
                "sillas": sillas,
                "cargo": cargo,
                "total": total,
                "estado": "vigente"
            }

            compras.append(compra)

            print("Compra registrada exitosamente")
            print("Numnmero de compra", compra["numero"])
            print("Pago total:", total)

            return

    print("Funcion no encontrada")

def consultar_compra(compras):

    if len(compras) == 0:
        print("No hay comprar registradas")
        return

    for compra in compras:
        print("\nNumero de compra:", compra["numero"])
        print("cliente:", compra["cliente"])
        print("funcion:", compra["funcion"])
        print("cantidad:", compra["cantidad"])
        print("sillas:", compra["sillas"])
        print("cargo adiicional:", compra["cargo"])
        print("total:", compra["total"])
        print("estado:", compra["estado"])

def buscar_cliente(compras):

    nombre = input("Ingrese el nombre del cliente: ")

    encontrado = False

    for compra in compras:
        if compra["cliente"].lower() == nombre.lower():

            print("\nNumero de compra:", compra["numero"])
            print("Cliente:", compra["cliente"])
            print("Funcion:", compra["funcion"])
            print("Cantidad:", compra["cantidad"])
            print("Sillas:", compra["sillas"])
            print("Total:", compra["total"])
            print("Estado:", compra["estado"])

            encontrado = True

    if encontrado == False:
        print("Cliente no encontrado")

def modificar_cliente(comprar):

    numero = int(input("Ingrese el numero de funcion para modificar compra:"))

    for compra in compras:
        if compra["numero"] == numero:

            print("Nombre anterior:", compra["cliente"])
            nuevo_nombre = input("Ingrese el nuevo nombre del cliente:")
            compra["cliente"] = nuevo_nombre
            print("Nombre actualizado: ", compra["cliente"])
            print("compra actualizada con exito")

            return
    print("Compra no encontrada")

def cancelar_compra(funciones, compras):

    numero = int(input("Ingrese el numero de la funcion que compro para cancelar: "))

    for compra in compras:

        if compra["numero"] == numero:
            if compra["estado"] == "cancelada":
                print("La compra ya fue cancelada")
                return
            print("estado anterior:", compra["estado"])
            for funcion in funciones:
                if funcion["nombre"] == compra["funcion"]:
                    for silla in compra["sillas"]:
                        funcion["sillas"].append(silla)
            compra["estado"] = "cancelada"

            print("Estado actual:", compra["estado"])
            print("Compra cancelada exitosamente")
            print("Sillas liberadas:", compra["sillas"])

            return            
    print("compra no encontrada")

def resumen_por_funcion(funciones, compras):
    for funcion in funciones:

        entradas = 0
        ingresos = 0

        for compra in compras:
            if compra["funcion"] == funcion["nombre"] and compra["estado"] == "vigente":

                entradas = entradas + compra["cantidad"]
                ingresos = ingresos + compra["total"]
        print("\nfuncion:", funcion["nombre"])
        print("Entradas vigentes", entradas)
        print("Sillas disponibles", len(funcion["sillas"]))
        print("Recaudo vigente", ingresos)

opcion = ""

while opcion != "8":
    opcion = menu()

    if opcion == "1":
        mostrar_funciones(funciones)

    elif opcion == "2":
        registrar_compra(funciones, compras)

    elif opcion == "3":
        consultar_compra(compras)

    elif opcion == "4":
        buscar_cliente(compras)

    elif opcion == "5":
        modificar_cliente(compras)

    elif opcion == "6":
        cancelar_compra(funciones, compras)

    elif opcion == "7":
        resumen_por_funcion(funciones, compras)

    elif opcion == "8":
        print("Gracias por vistarnos")

    else:
        print("opcion no disponible")