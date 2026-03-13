carros = 0
for i in range (1,7):
    precio = float(input(f"ingresael precio del producto {i}: "))
    if precio > 100000:
        carros +=1
print(f"\n total de productos que cuestanmas de 100000: {carros}")