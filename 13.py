seguir = True
total_dia = 0

while seguir:

    producto = input("Ingrese producto (cafe, capuchino, pastel) o 'salir': ")

    if producto == "salir":
        seguir = False
        break
    
    cantidad = int(input("Ingrese cantidad: "))
    if producto == "cafe":
        precio = 4000
    elif producto == "capuchino":
        precio = 7000
    elif producto == "pastel":
        precio = 6000
    else:
        print("Producto no válido")
        continue
    subtotal = precio * cantidad
    if subtotal > 20000:
        descuento = subtotal * 0.10
        total = subtotal - descuento
        print("Se aplicó descuento del 10%")
    else:
        total = subtotal
    print("Total del cliente:", total)
    total_dia += total
print("Total acumulado del día:", total_dia)