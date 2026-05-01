nota = float(input("Ingrese una nota:"))
while nota < 1 or nota > 7:
    nota = float(input("Ingrese una nota entre 1 y 7:"))
    if nota < 1 or nota > 7:
        print("Ingrese un valor dentro del rango:")
