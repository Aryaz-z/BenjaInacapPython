"""
Leer dos notas reales (float)
Calcular y mostrar el promedio 
Luego mostrar APROBADO o REPROBADO dependiendo del promedio
>= 4.0 APROBADO
< 4.0 REPROBADO
"""
Nota1 = float(input("Insertar nota:"))
Nota2 = float(input("Insertar nota:"))
promedio = round((Nota1+Nota2)/2)
if promedio >=4.0:
    print("Tu promedio es:",promedio)
    print("aprobaste")
else:
    if promedio < 3 :
        print("Tu promedio es:",promedio)
        print("reprobaste")
    else:
        print("Tu promedio es:",promedio)
        print("Recuperativo")