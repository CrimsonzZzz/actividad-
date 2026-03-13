asistencia = int(input("ingresa la cantidad de clases a las que asististe :"))
if asistencia in range(0,5):
    print("asistencia baja")
elif asistencia in range(5,9):
    print("asistencia media")
else:
    print("asistencia alta") 
