
tc = int(input("Total de compra:"))
print("Ingrese 1 = blanco, 2 = verde, 3 = amarillo, 4 = azul, 5 = rojo")
bolita = int(input("Color de bolita:"))
if bolita == 1 :
    d = 0
elif bolita == 2 :
    d = tc * 0.10
elif bolita == 3 :
    d = tc * 0.25
elif bolita == 4 :
    d = tc * 0.5
elif bolita == 5 :
    d = tc * 1
print("Descuento del:", d,"%")
print("Tu toal de compra es:", tc - d)