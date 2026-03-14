cv = "si"
while cv.lower() == "si":
    hora = int(input("Ingrese la hora de llegada (0 a 23): "))
    if hora >= 6 and hora <= 11:
        print("Turno: mañana")
    elif hora >= 12 and hora <= 17:
        print("Turno: tarde")
    elif 18 >= hora <= 22:
        print("Turno: noche")
    else:
        print("Fuera de horario")
    cv =input("Quieres saber otro horario: (si/no)")