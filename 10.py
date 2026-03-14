asistencias = int(input("clases asistidas en un mes: "))
if asistencias < 5:
    print("asistencia baja")
elif 5 <= asistencias <= 8:
    print("asistencia media")
else: 
    print("asistencia alta")