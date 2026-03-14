seguir = True

total_promedios = 0
cantidad_estudiantes = 0

bajo = 0
medio = 0
alto = 0

mejor_promedio = 0
mejor_estudiante = ""
while seguir:
    nombre = input("Ingrese el nombre del estudiante o escriba salir: ")

    if nombre == "salir":
        seguir = False
        break
    speaking = float(input("Ingrese nota speaking: "))
    listening = float(input("Ingrese nota listening: "))
    reading = float(input("Ingrese nota reading: "))

    promedio = (speaking + listening + reading) / 3

    print("Promedio:", promedio)

    total_promedios = total_promedios + promedio
    cantidad_estudiantes = cantidad_estudiantes + 1
    if promedio < 60:
        bajo = bajo + 1
    elif promedio < 80:
        medio = medio + 1
    else:
        alto = alto + 1
    if promedio > mejor_promedio:
        mejor_promedio = promedio
        mejor_estudiante = nombre
if cantidad_estudiantes > 0:
    promedio_general = total_promedios / cantidad_estudiantes
else:
    promedio_general = 0
print("Promedio general del grupo:", promedio_general)
print("Mejor estudiante:", mejor_estudiante, "con promedio", mejor_promedio)
print("Nivel bajo:", bajo)
print("Nivel medio:", medio)
print("Nivel alto:", alto)