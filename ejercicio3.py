# cafeteria
cafe = 4000
te = 3500
jugo = 5000
opcion = input(" 1. cafe\n 2. te\n 3. jugo \n Que bebida quieres: ")
cantidad = int(input("que cantidad quieres: "))
resultado = opcion * cantidad
if opcion == "1":
    resultado = cafe * cantidad
elif opcion == "2":
    resultado = te * cantidad
elif opcion == "3":
    resultado = jugo * cantidad
else:
    print("opcion invalida")           
print(f"el total a pagar es : {resultado}")