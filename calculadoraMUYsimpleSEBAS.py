num1 = float(input("introduce el primer numero: "))
num2 = float(input("introduce el segundo numero: "))
print("elegiste:", num1, "y", num2)

print("Operaciones disponibles:")
print("1. Sumar")
print("2 restar")
print("3 multiplicas")
print("4 divides")
elige = input("Elige una opcion (1 , 2 , 3 o 4): ")
     
# aqui en opcion se pone == por comparar ya que se compara lo que pones como 1 
# 2 o lo que pongas entonces por eso son doble ==? verdad
# de todas formas lo pruebo sin y no funciona supongo que si 
if elige == "1":
   print("resuelto", num1 + num2)

elif elige == "2":
    print("resuelto", num1 - num2)

elif elige == "3":
    print("resuelto", num1 * num2)

elif elige == "4":
    print("resuelto", num1 // num2)
 
#lo hago entero que si no da error

else: print("algo has puesto mal")
