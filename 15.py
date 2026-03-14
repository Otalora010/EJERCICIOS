total_recaudado = 0
carros = 0
motos = 0

mayor_pago = 0
placa_mayor = ""

for i in range(8):

    placa = input("Ingrese la placa del vehiculo: ")
    tipo = input("Ingrese el tipo (carro o moto): ")
    horas = int(input("Ingrese las horas parqueado: "))

    if tipo == "carro":
        precio = 4000
        carros = carros + 1
    elif tipo == "moto":
        precio = 2000
        motos = motos + 1
    else:
        print("Tipo no valido, se tomara como moto")
        precio = 2000
        motos = motos + 1
    total = precio * horas
    print("El vehiculo", placa, "debe pagar:", total)

    total_recaudado = total_recaudado + total
    if total > mayor_pago:
        mayor_pago = total
        placa_mayor = placa
print("Total recaudado:", total_recaudado)
print("Cantidad de carros:", carros)
print("Cantidad de motos:", motos)
print("El vehiculo que pago mas fue:", placa_mayor, "con", mayor_pago)