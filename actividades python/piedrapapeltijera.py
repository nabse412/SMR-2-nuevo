import random

def traduce(num):
    salida = ""
    if num == 1:
        salida = "Piedra"
    elif num == 2:
        salida = "Papel"
    elif num == 3:
        salida = "Tijera"
    else:
        salida = "ERROR"

    return salida



empate = True
while empate:

    tira = 0
    while tira > 3 or tira < 1:
        tira = int (input("(1)Piedra (2)Papel (3)Tijera:") )

    pc = random.randint(1,3)

    if pc == tira:
        print("Empate")
    elif (tira == 1 and pc == 3) or (tira == 2 and pc == 1) or (tira == 3 and pc == 2):
        print("Ganaste")
        empate = False
    else:
        print("Perdiste")
        empate = False

    print("Tu: " + traduce(tira) + " - PC: " + traduce(pc))


