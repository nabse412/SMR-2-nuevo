print("Hola muy buenas tardes caballero ¿Qué cafe quiere?")
cafe = input("Eliga un cafe;( Solo , Cortado o Bombon )")
 
if cafe == "Solo":
   print("Perfecto! ¿Quiere sacarina o azucar?") 
   dulce = input("Elige (Sacarina , Azucar)")
   if dulce in ("Sacarina","Azucar"):
       print("Genial marchando el café")
   else:
       print("opcion no valida")
if cafe == "Cortado":
   print("Perfecto! ¿Quiere sacarina o azucar?") 
   dulce = input("Elige (Sacarina , Azucar)")
   if dulce in ("Sacarina","Azucar"):
       print("Genial marchando el café")
   else:
       print("opcion no valida")

if cafe == "Bombon":
   print("Perfecto! ¿Quiere sacarina o azucar?") 
   dulce = input("Elige (Leche Condensada , Azucar)")
   if dulce in ("Leche Condensada","Azucar"):
       print("Genial marchando el café")
   else:
       print("opcion no valida")

else: 
    print("error")

print("Genial ahora ¿Qué quiere para almorzar?")

almuerzo = input("Eliga una opcion;(Bocadillo , Empanada o nada)")

if almuerzo == "Empanada":
    print("¿De qué quiere la empanada?")
    sabor = input("Tenemos de;(Carne o Verdura)")
    if sabor == "Verdura":
       print("Aquí tiene su empanada de verdura")
    if sabor == "Carne":
        print("Aquí tiene su empanada de carne")
else:
        print("Estas tonto?")

if almuerzo == "Bocadillo":
    print("¿De qué quiere el bocadillo?")
    sabor == input("Tenemos de;(Tortilla , Bacon)")
    if sabor == "Tortilla":
        print("Aquí tiene su bocata de tortilla")
    if sabor == "Bacon":
        print("Aquií tiene su bocata de Bacon")
    else:
        print("estas tonto")
if almuerzo == "nada":
    print("Perfecto bebase usted su cafe")