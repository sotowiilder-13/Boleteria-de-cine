funciones= [
    {"nombre": "Aventura", "precio": 16000, "sillas": list(range(1,13))},
    {"nombre": "Comedia", "precio": 14000, "sillas": list(range(1,13))},
    {"nombre": "Misterio", "precio": 18000, "sillas": list(range(1,13))},
]

compras = []

def mostrar_funciones(funciones):
    for funcion in funciones:
        print("\npelicula", funcion["nombre"])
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

                silla = int(input("Ingrese las sillas que desea: "))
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
        
opcion = ""

while opcion != "8":
    opcion = menu()

    if opcion == "1":
        mostrar_funciones(funciones)

    elif opcion == "8":
        print("Gracias por vistarnos")

    else:
        print("opcion no disponible")