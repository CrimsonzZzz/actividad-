agotado = 0
bajo = 0
normal = 0
for i in range(10):

    nombre = input("Nombre del producto: ")
    cantidad = int(input("Cantidad disponible: "))

    if cantidad == 0:
        print("Agotado")
        agotado += 1

    elif cantidad <= 5:
        print("Stock bajo")
        bajo += 1

    else:
        print("Stock normal")
        normal += 1
print("Productos agotados:", agotado)
print("Stock bajo:", bajo)
print("Stock normal:", normal)