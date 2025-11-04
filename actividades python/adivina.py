import random
num = random.randint(0,100)
ad = -1
op = 5

while num!=ad and op > 0:
	ad = int(input("    Adivina (" + str(op) + " oportunidades): "))
	if num < ad:
		print("    Menor")
		op-=1
	elif num > ad:
		print("    Mayor")
		op-=1
		
if op>0:
	print("    Lo adivinaste")
else:
	print("    Perdiste. Era:" + str(num))
