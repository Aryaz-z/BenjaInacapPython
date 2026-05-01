ht = int(input("Insertar horas trabajadas:"))
pph = int(input("Insertar pago por horas:"))
if ht <= 40 :
    tp = ht*pph
else :
    he = ht - 40
    if  he <=8 :
        pe = he * pph * 2
    else :
        pd = 8* pph * 2
        pt = (he - 8) * pph * 3
        pe = pd+pt
    tp = 40*pph+pe
print(tp)
    