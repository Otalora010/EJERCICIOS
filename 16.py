alimento_total = 0
juguete_total = 0
accesorio_total = 0

for i in range(10):
    categoria = input("Ingrese la categoria (alimento, juguete, accesorio): ")
    valor = int(input("Ingrese el valor de la compra: "))
    if categoria == "alimento":
        alimento_total = alimento_total + valor
    elif categoria == "juguete":
        juguete_total = juguete_total + valor
    elif categoria == "accesorio":
        accesorio_total = accesorio_total + valor
    else:
        print("Categoria no valida")

print("Total vendido en alimento:", alimento_total)
print("Total vendido en juguete:", juguete_total)
print("Total vendido en accesorio:", accesorio_total)

if alimento_total > juguete_total and alimento_total > accesorio_total:
    print("La categoria que genero mas dinero fue: alimento")
elif juguete_total > alimento_total and juguete_total > accesorio_total:
    print("La categoria que genero mas dinero fue: juguete")
else:
    print("La categoria que genero mas dinero fue: accesorio")