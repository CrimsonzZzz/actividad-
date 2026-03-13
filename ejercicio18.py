total_promedios = 0
bajo = 0
medio = 0
alto = 0
mayor = 0
mejor_estudiante = ""
n = int(input("Cantidad de estudiantes: "))
for i in range(n):

    nombre = input("Nombre: ")
    speaking = int(input("Nota speaking: "))
    listening = int(input("Nota listening: "))
    reading = int(input("Nota reading: "))
    promedio = (speaking + listening + reading) / 3
    print("Promedio:", promedio)
    total_promedios += promedio
    if promedio < 60:
        print("Nivel bajo")
        bajo += 1

    elif promedio <= 79:
        print("Nivel medio")
        medio += 1

    else:
        print("Nivel alto")
        alto += 1

    if promedio > mayor:
        mayor = promedio
        mejor_estudiante = nombre
promedio_grupo = total_promedios / n
print("Promedio general del grupo:", promedio_grupo)
print("Mejor estudiante:", mejor_estudiante)
print("Nivel bajo:", bajo)
print("Nivel medio:", medio)
print("Nivel alto:", alto)