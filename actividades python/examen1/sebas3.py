 
print("evaluare si es un candidato valido de esta subvencion")
edad = int(input("Dime edad: "))
ingresos = int(input("Dime ingresos: "))
Nhermanos = int(input("Dime el numero de hermanos: "))

if (edad == 17) or (edad < 17) or (ingresos < 20000):
 print("Subvencion concedida")

else:
 print("No tienes derecho a subvencion ")
