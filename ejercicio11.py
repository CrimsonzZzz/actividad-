producto = input(" producto (cono/vaso/banana/salir): ")
total = 0
clientes = 0
cono = 0
vaso = 0
banana = 0
while producto != "salir":

    cantidad = int(input("Cantidad: "))

    if producto == "cono":
        precio = 3000
        cono += cantidad

    elif producto == "vaso":
        precio = 4000
        vaso += cantidad

    elif producto == "banana":
        precio = 9000
        banana += cantidad

    venta = precio * cantidad
    total += venta
    clientes += 1

    producto = input("Producto (cono/vaso/banana/salir): ")
# producto más pedido
if cono > vaso and cono > banana:
    mas = "cono"
elif vaso > banana:
    mas = "vaso"
else:
    mas = "banana split"
print("Total vendido:", total)
print("Clientes:", clientes)
print("Producto más pedido:", mas)