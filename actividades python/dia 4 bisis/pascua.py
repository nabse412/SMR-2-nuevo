ano = float(input("Que año: "))

a= (ano%19)
b= (ano%4)
c= (ano%7)
d= (((19*a)+24)%30)
e= (((2*b)+(4*c)+(6*d)+(5))%7)

if (d+e) < 10:
    print("el dia es : " + str(22+d+e) + "marzo" )

elif (d+e) > 9:
    print("el dia es : " + str(d+e-9) + "abril" )
