primera_hora = 5000
hora_adicional= 3000
total= 0
horas = int(input("cuantas horas vas a usar el parqueadero :"))
if horas == 1:
    print("debes pagar 5000")
elif horas > 1:
    total = primera_hora + (horas - 1) * hora_adicional  
    print(f"el total a pagar por {horas}, es en total: {total}")  
