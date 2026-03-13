capacidad = int(input("Capacidad de la sala: "))
ninos = 0
adultos = 0
mayores = 0
for i in range(capacidad):

    edad = int(input("Edad de la persona: "))

    if edad < 18:
        print("Niño")
        ninos += 1

    elif edad < 60:
        print("Adulto")
        adultos += 1

    else:
        print("Adulto mayor")
        mayores += 1
print("Total personas ingresadas:", capacidad)
print("Niños:", ninos)
print("Adultos:", adultos)
print("Adultos mayores:", mayores)
print("La sala se lleno")