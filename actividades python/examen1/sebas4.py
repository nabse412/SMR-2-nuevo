print("----------------------")
print(" EXAMEN python 1 ")
print("----------------------")
print("1.- Pitagoras")
print("2.- Cuestionario")
print("3.- Subvencion")
print("0.- Salir")
opcion = int(input("Elige opcion: "))

if opcion == 1:
    a= float(input("introduce a: "))
    b= float(input("introduce b: "))
    pitagoras = ((a*a)+(b*b))**(0.5)
    print(pitagoras)

if opcion == 2:

    print("hola")
    nombre = input("dime tu nombre: ")

    print("hola", nombre)

    sabeprogramar = input("Sabes programar???(Ss/Nn):" )

    if (sabeprogramar == "N") or (sabeprogramar == "n") :
        print("Looser")

    if (sabeprogramar == "S") or (sabeprogramar == "s") :
        print("Vale vale sigamos")
        anyosprogamando = int(input("cuantos años llevas programando: " ))

        if anyosprogamando < 2:
            print("Novatooo!")
        if anyosprogamando == 2 or anyosprogamando == 3 or  anyosprogamando == 4 or anyosprogamando == 5:
            print("Experto!")
        if anyosprogamando > 5:
            print("Oh Maestro! Te adoramos!")
        else:
            print("sabes escribir?")






if opcion == 3:

    print("evaluare si es un candidato valido de esta subvencion")
    edad = int(input("Dime edad: "))
    ingresos = int(input("Dime ingresos: "))
    Nhermanos = int(input("Dime el numero de hermanos: "))

    if edad == 17 or edad < 17 or ingresos < 20000:
        print("Subvencion concedida")

    else:
        print("No tienes derecho a subvencion ")


if opcion == 0:
    print("Saliendo")

