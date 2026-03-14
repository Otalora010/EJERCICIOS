caro = 0

for i in range (6):
    producto  = int(input(f"ingrese el precio del producto {i+1}: "))
    
    if producto > 100000:
        caro += 1
    
print ("productos que cuenten mas de 100000: ", caro)