import random

L=0
while L<1 or L>6:
    L = int(input("dame 1-6: "))

dado = 0
while dado != L:
    dado = random.randit(1,6)
    Print("tirada: " + str(dado))
