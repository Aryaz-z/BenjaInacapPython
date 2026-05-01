"""
En pseint
repetir
    Bloque
Hata la condicion

Importante: Python no tiene repetir, pero se puede emular 
con un ciclo while true
"""

while True:
    print("Estoy en el ciclo while...")
    if input("Deseas continuar (S/N):").upper()=="N":
        break





""""
    res = input("Deseas continuar (S/N):").upper()
    if res == "N":
        break
"""