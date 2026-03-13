total = 0
basico = 0
premium = 0
familiar = 0
for i in range(10):
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    plan = input("Plan (basico/premium/familiar): ")
    if plan == "basico":
        pago = 50000
        basico += 1

    elif plan == "premium":
        pago = 90000
        premium += 1

    elif plan == "familiar":
        pago = 130000
        familiar += 1

    total += pago

    if edad < 18:
        print("Registro juvenil")

    if edad >= 60:
        print("Beneficio senior")
print("Total recaudado:", total)
print("Plan basico:", basico)
print("Plan premium:", premium)
print("Plan familiar:", familiar)
if basico > premium and basico > familiar:
    mas = "basico"
elif premium > familiar:
    mas = "premium"
else:
    mas = "familiar"
print("Plan mas vendido:", mas)