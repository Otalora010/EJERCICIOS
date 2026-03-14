print("choose_sabor:fresa. vainilla. chocolate")
fresa = 0
vainilla = 0
chocolate = 0
for i in range(0,5,1):
    sabor = input("ingrese un sabor ")
    if sabor == "fresa":
        fresa + 1 
    elif sabor == "vainilla":
        vainilla + 1 
    else:
        sabor == "chocolate"
        chocolate + 1
        
print("cantidad de fresa", fresa )
print("cantidad de vainilla", vainilla )
print("cantidad de chocolate", chocolate )


