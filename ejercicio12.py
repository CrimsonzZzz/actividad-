bajo = 0
medio = 0
alto = 0
for i in range(5):

    nombre = input("Nombre: ")
    dias = int(input("Días asistidos: "))
    minutos = int(input("Minutos promedio por día: "))

    if dias < 3:
        print("Compromiso bajo")
        bajo += 1
    elif dias <= 4:
        print("Compromiso medio")
        medio += 1
    else:
        print("Compromiso alto")
        alto += 1
print("Personas con compromiso bajo:", bajo)
print("Personas con compromiso medio:", medio)
print("Personas con compromiso alto:", alto)