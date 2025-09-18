print("Hola muy buenas tardes caballero ¿Qué cafe quiere?")
cafe = input("Eliga un cafe;( Solo , Cortado o Bombon )")
 
if cafe == "Solo":
   print("Perfecto! ¿Quiere sacarina o azucar?") 
   dulce = input("Elige (Sacarina , Azucar)")
   if dulce in ("Sacarina","Azucar"):
       print("Genial marchando el café")
   else:
       print("opcion no valida")

else: 
    print("error")