
print("Bienvenido a clase de Naturales")
print("")
NumInsec = float(input("Cual es el numero de insec: "))
Numarac = float(input("Cual es el numero de arac: "))
NumCrust = float(input("Cual es el numero de crust: "))
Numciempies = float(input("cual es el numero de ciempies: "))
segmentocien = float(input("cuantos segmentos: "))
Nummilpies = float(input("Cual es el numero de milpies: "))
segmentomil = float(input("cuantos segmentos: "))



insectos = (NumInsec*6)
aracnidos = (Numarac*8)
crustaceos = (NumCrust*10)
ciempies = (Numciempies*(2*segmentocien))
milpies = (Nummilpies*(4*segmentomil))


NumeroTotal = float(insectos+aracnidos+crustaceos+ciempies+milpies)

print("Este es el numero total de patas: ", NumeroTotal)

