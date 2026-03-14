seguir = True

total_vendido = 0
clientes = 0

cono_total = 0
vaso_total = 0
banana_total = 0

while seguir: 
    producto = input("Ingrese producto (cono, vaso, banana split) o 'salir': ")
    if producto == "salir":
        seguir = False
        break
    cantidad = int(input("Ingrese cantidad: "))
    if producto == "cono":
        precio = 3000
        cono_total += cantidad
    elif producto == "vaso":
        precio = 4000
        vaso_total += cantidad
    elif producto == "banana split":
        precio = 9000
        banana_total += cantidad
    else:
        print("Producto no válido")
        continue

    total = precio * cantidad
    print("Total del cliente:", total)

    total_vendido += total
    clientes += 1
    
if cono_total > vaso_total and cono_total > banana_total:
    mas_pedido = "cono"
elif vaso_total > cono_total and vaso_total > banana_total:
    mas_pedido = "vaso"
else:
    mas_pedido = "banana split"


print("Total vendido:", total_vendido)
print("Clientes atendidos:", clientes)
print("Producto más pedido:", mas_pedido)