hora = int (input ("digite la hora de llegada :"))
if hora >= 6 and hora <= 11:
    print("llego de mañana")
elif hora >= 12 and hora <= 17:
    print("llego en la tarde")
elif hora >= 18 and hora <= 22:
    print("llego de novhe")
else:
    print("llego fuera de horario")        