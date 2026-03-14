bajo = 0 
medio = 0 
alto = 0 
for i in range (5): 
    nombre = input("ingrese su nombre: ")
    dias = int(input("ingrese los dias aisitidos: "))
    minutos = int(input("ingrese los minutos entrenados por dia: "))

    if dias < 3:
        bajo += 1 
    elif dias >= 3 and dias <= 4: 
         medio += 1 
    else:
        alto += 1
print("personas con bajo compromiso:", bajo)
print("personas con compromiso medio:", medio)
print("personas con compromiso alto:", alto)