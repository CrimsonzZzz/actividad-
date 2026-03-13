print("1. Cafe")
print("2. Capuchino")
print("3. Pastel")
print("Escriba salir para terminar")
opcion = input("Seleccione una opcion: ")
total_dia = 0
while opcion != "salir":

    cantidad = int(input("Cantidad: "))

    if opcion == "1":
        precio = 4000
    elif opcion == "2":
        precio = 7000
    elif opcion == "3":
        precio = 6000
    else:
        print("Opcion incorrecta")
        opcion = input("Seleccione una opcion: ")
        continue

    total_cliente = precio * cantidad

    if total_cliente > 20000:
        total_cliente = total_cliente * 0.9
        print("Se aplico descuento")

    print("Total cliente:", total_cliente)

    total_dia += total_cliente

    # volver a mostrar el menu
    print("1. Cafe")
    print("2. Capuchino")
    print("3. Pastel")
    print("Escriba salir para terminar")

    opcion = input("Seleccione una opcion: ")
print("Total del dia:", total_dia)