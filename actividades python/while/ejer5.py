 
c = 0

suma = 0

seguir = True

while seguir:
    N = int(input("Dame N: "))
    suma += N
    c += 1

    if N==0:
        seguir = False


print("Cantidad  :" + str(c))
print("Suma      :" + str(suma))
print("Media     :" + str(suma/c))
