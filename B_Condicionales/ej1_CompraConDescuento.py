"""
Construya un programa python que otorgue un 20% de descuento en una compra
si la persona tiene 65 o mas años
"""
MontoCompra = int(input("Monto de la compra:"))
Edad = int(input("Cual es tu edad:"))
Descuento = 0
if Edad >= 65:
    Descuento = int(MontoCompra*0.2)
MontoPago = MontoCompra-Descuento
print("Descuento aplicado:",Descuento)
print("Monto a pagar:", MontoPago)
