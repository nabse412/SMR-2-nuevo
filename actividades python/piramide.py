filas = int(input("Dame filas: "))

f = 0

while f < filas:
    f+=1
    texto = ""

    c=0
    while c < f:
        c+=1
        texto += str(c)
    c-=1
    while c > 0:
        texto += str(c)
        c-=1

    print(texto)
