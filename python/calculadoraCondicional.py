print("===================================")
print("            MI CALCULADORA         ")
print("===================================")

while True:
    print("")
    print("¿que operacion deceas relizar")
    print("1 suma")
    print("2 resta")
    print("3 mmultiplicacion")
    print("4 divicion")
    print("5 potencia")
    print("6 radicacion")
    print("7 salir")

    opcion=input ("elije una opcion")

    if opcion == "1":
        num1 = input ("ingrese el primer mumero")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero")
        num2 = int(num2)
        print("el resultado de la suma es",num1+num2)
    elif opcion == "2":
        num1 = input("ingresa el primer numero")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la resta es",num1-num2)
    elif opcion == "3":
        num1 = input("ingresa el primer numero")    
        num1 = int(num1)
        num2 = input("ingresa el seundo numero")
        num2 = int(num2)
        print("el resultado de la multiplicacion es num1*num2 ")
        