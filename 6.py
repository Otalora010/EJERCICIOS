hora = 5000
adicional_hora = 3000
hora = int(input("¿Cuantas horas estuvo en el parqueadero? "))
if hora == 1:
    total = 5000 
else:
    adicional_hora = hora - 1
    total = 5000 + (adicional_hora * 3000)
print("total a pagar:", total)