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
    print("error")
