hect = int(input("Numero de hectareas:"))
if hect > 1000000 :
    pino =(hect * 0.7)/1.25
    oyamel = (hect * 0.2) / 1
    cedro = (hect * 0.1)/1.8
    print("Pinos a plantar:", pino)
    print("Oyamel a plantar:", oyamel)
    print("Cedros a plantar:", cedro)
elif hect <= 1000000 :
    pino = round((hect * 0.5)/1.25)
    oyamel = round((hect * 0.3)/1)
    cedro = round((hect * 0.2)/1.8)
    print("Pinos a plantar:", pino)
    print("Oyamel a plantar:", oyamel)
    print("Cedros a plantar:", cedro)

