cacapacidad = int(input("Ingrese la capacidad de la sala: "))
total_personas = 0
ninos = 0
adultos = 0
adultos_mayores = 0

for i in range("capacidad"):
    edad = int(input("Ingrese la edad: "))
    total_personas = total_personas + 1

    if edad < 12:
        ninos = ninos + 1
    elif edad >= 12 and edad < 60:
        adultos = adultos + 1
    else:
        adultos_mayores = adultos_mayores + 1

print("Total de personas ingresadas:", total_personas)
print("Cantidad de niños:", ninos)
print("Cantidad de adultos:", adultos)
print("Cantidad de adultos mayores:", adultos_mayores)

if total_personas == "capacidad":
    print("La sala se lleno")
else:
    print("La sala no se lleno")