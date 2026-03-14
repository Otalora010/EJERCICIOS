total_dia = 0

corte = 0
cepillado = 0
tintura = 0

for i in range(7):
    nombre = input("Ingrese el nombre del cliente: ")
    servicio = input("Ingrese el servicio (corte, cepillado, tintura): ")
    valor = int(input("Ingrese el valor pagado: "))

    total_dia = total_dia + valor

    if servicio == "corte":
        corte = corte + 1
    elif servicio == "cepillado":
        cepillado = cepillado + 1
    elif servicio == "tintura":
        tintura = tintura + 1
    else:
        print("Servicio no valido")
print("Total del dia:", total_dia)
print("Clientes en corte:", corte)
print("Clientes en cepillado:", cepillado)
print("Clientes en tintura:", tintura)

if corte > cepillado and corte > tintura:
    print("El servicio mas solicitado fue: corte")
elif cepillado > corte and cepillado > tintura:
    print("El servicio mas solicitado fue: cepillado")
else:
    print("El servicio mas solicitado fue: tintura")