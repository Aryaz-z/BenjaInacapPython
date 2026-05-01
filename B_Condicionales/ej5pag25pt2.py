tc = int(input("Total de compra:"))
bolita = input("Color de bolita:").lower()
if bolita == "blanco" :
    d = 0
elif bolita == "verde" :
    d = tc * 0.10
elif bolita == "amarillo" :
    d = tc * 0.25
elif bolita == "azul" :
    d = tc * 0.5
elif bolita == "rojo" :
    d = tc * 1
print("Descuento del:", d)
print("Tu toal de compra es:", tc - d)