seguir = True

total_recaudado = 0

basico = 0
premium = 0
familiar = 0

while seguir:
    nombre = input("Ingrese el nombre o escriba salir: ")

    if nombre == "salir":
        seguir = False
        break
    edad = int(input("Ingrese la edad: "))
    plan = input("Ingrese el tipo de plan (basico, premium, familiar): ")

    if edad < 18:
        print("Registro juvenil")
    elif edad >= 60:
        print("Beneficio senior")

    if plan == "basico":
        precio = 50000
        basico = basico + 1
    elif plan == "premium":
        precio = 90000
        premium = premium + 1
    elif plan == "familiar":
        precio = 130000
        familiar = familiar + 1
    else:
        print("Plan no valido")
        precio = 0

    total_recaudado = total_recaudado + precio

print("Total recaudado:", total_recaudado)
print("Personas en plan basico:", basico)
print("Personas en plan premium:", premium)
print("Personas en plan familiar:", familiar)

if basico > premium and basico > familiar:
    print("El plan mas vendido fue: basico")
elif premium > basico and premium > familiar:
    print("El plan mas vendido fue: premium")
else:
    print("El plan mas vendido fue: familiar")