costopza = int(input("Costo de pieza:")) 
numpza = int(input("Numero de piezaz:"))
totcomp = costopza * numpza
if totcomp > 500000 :
    cantiv = totcomp * 0.55
    prestamo = totcomp * 0.3
    credito = totcomp * 0.15
else :
    cantiv = totcomp * 0.7
    credito = totcomp * 0.3
    prestamo = 0
interes = credito * 0.2
print("Cantidad a invertir:", cantiv)
print("El Prestamo:", prestamo)
print("Credito:", credito)
print("Interes", interes)
