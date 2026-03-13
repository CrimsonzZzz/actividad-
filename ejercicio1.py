#sabor mas pedido
vainilla=0
chocolate=0
fresa=0
for i in range(0,5,1):
    print(" 1. vainilla\n 2. chocolate\n 3. fresa")
    eleccion=(input("elige un sabor de helado: "))
    if(eleccion ==  "1"):
        vainilla+=1
    elif(eleccion == "3"):
        fresa +=1
    elif(eleccion == "2"):
        chocolate +=1
    else:
        print("Opción no valida")
    print(f"cantidad de vainilla {vainilla}, cantidad de chocolate {chocolate}, cantidad de fresa {fresa},")