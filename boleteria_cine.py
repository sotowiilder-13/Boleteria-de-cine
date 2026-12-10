funciones= [
    {"nombre": "Aventura", "Precio": 16000, "sillas": list(range(1,13))},
    {"nombre": "Comedia", "Precio": 14000, "sillas": list(range(1,13))},
    {"nombre": "Misterio", "Precio": 18000, "sillas": list(range(1,13))},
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

while opcion != "8":
    opcion = menu()

    if opcion == "1":
        mostrar_funciones(funciones)

    elif opcion == "8":
        print("Gracias por vistarnos")

    else:
        print("opcion no disponible")