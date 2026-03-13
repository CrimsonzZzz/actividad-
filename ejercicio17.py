total = 0
corte = 0
cepillado = 0
tintura = 0
for i in range(7):

    nombre = input("Nombre: ")
    servicio = input("Servicio (corte/cepillado/tintura): ")
    valor = int(input("Valor pagado: "))

    total += valor

    if servicio == "corte":
        corte += 1

    elif servicio == "cepillado":
        cepillado += 1

    elif servicio == "tintura":
        tintura += 1
print("Total del dia:", total)
print("Clientes corte:", corte)
print("Clientes cepillado:", cepillado)
print("Clientes tintura:", tintura)
if corte > cepillado and corte > tintura:
    mas = "corte"
elif cepillado > tintura:
    mas = "cepillado"
else:
    mas = "tintura"
print("Servicio mas solicitado:", mas)