alimento = 0
juguete = 0
accesorio = 0 
for i in range(10):
    categoria = input("Categoria (alimento/juguete/accesorio): ")
    valor = int(input("Valor de la compra: "))
    if categoria == "alimento":
        alimento += valor

    elif categoria == "juguete":
        juguete += valor

    elif categoria == "accesorio":
        accesorio += valor
print("Ventas alimento:", alimento)
print("Ventas juguete:", juguete)
print("Ventas accesorio:", accesorio)
if alimento > juguete and alimento > accesorio:
    mayor = "alimento"
elif juguete > accesorio:
    mayor = "juguete"
else:
    mayor = "accesorio"
print("Categoria que genero mas dinero:", mayor)