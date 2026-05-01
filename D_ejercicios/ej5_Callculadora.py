"""
f1 funcion 4 operadores (calculadora)
f2 recibir textos de caracteres y cuente vocales 
f3 numero entre 1 y 999 y lo separe (234 -> 2,3,4 / 98 -> 0,9,8 / 8 -> 0,0,8)
f4 numero entero de max 10 digitos mayor que cero y lo devuelva invertido (397 -> 793)
"""
ejecutar = "S"
while ejecutar == "S":
    vocales = "AEIOU"
    contavocal = 0
    funcion = int(input("Eliga la funcion: \n1 = calculadora simple \n2 = contador de vocales \n3 = separador de numeros de 1 al 999 max \n4 invertidor de numeros (max 10 digitos): "))
    while funcion > 5 or funcion < 1:
        funcion = int(input("Numero invalido:"))
        if funcion >5 or funcion <1:
            print("\n***Escoja uno de los 4 modos (1-2-3-4)***")



    if funcion == 1:
        print("Modo calculadora:")
        numero1 = int(input("ingrese su numero:"))
        operador = input("Seleccione su operador matematico (+ - * /):")
        numero2 = int(input("ingrese su numero:"))
        if operador == "+" :
            resultado = numero1 + numero2
            print("Resultado:", resultado)
        elif operador == "-" :
            resultado = numero1 - numero2
            print("Resultado:", resultado)
        elif operador == "*" :
            resultado = numero1 * numero2
            print("Resultado:", resultado)
        elif operador == "/" :
            resultado = numero1 / numero2
            print("Resultado:", resultado)
    elif funcion == 2:
        print("Modo contador de vocales")
        texto = str(input("Ingrese su texto:")).upper()
        for letra in texto:
            if letra in vocales:
                contavocal += 1
        print(contavocal)
    elif funcion == 3:
        print("Modo separador unidad,decena,centena:")
        numerosep = int(input("Ingrese su numero a separar:"))
        while numerosep < 1 or numerosep > 999:
            numerosep = int(input("Numero invalido:"))
            if numerosep < 1 or numerosep > 999:
                print("Escoja del 1 al 999")
        centena = numerosep//100
        decima = (numerosep//10)%    10
        unidad = (numerosep % 10)
        print(centena,decima,unidad)
    elif funcion == 4:
        print("Modo Invertidor") 
        oremun = int(input("Ingrese el numero a invertir/reflejar:"))
        while oremun > 9999999999:
            oremun = int(input("Numero invalido:"))
            if oremun > 9999999999:
                print("Escoja un numero de max 10 cifras")
        espejo = int(str(oremun)[::-1])
        print(espejo)
    ejecutar = input("\n¿Desea realizar otra operacion? |S||N|: ").upper()

print("\nGracias por usar el programa")
    


        

    

