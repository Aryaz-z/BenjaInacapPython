"""
Construya un Programa Python usando ciclos:

Un teatro otorga descuentos según la edad del cliente. Determine la cantidad de dinero que el teatro deja de percibir por cada una de las categorías. Tome en cuenta que los niños menores de 5 años no pueden entrar al teatro y que existe un precio único en los asientos. Los descuentos se hacen tomando en cuenta el siguiente cuadro (considere que son “n” clientes):
					    Edad			Descuento
	Categoría 1			 5 - 17			   10 %
	Categoría 2			18 - 50			   20 %
	Categoría 3			51 y más	   	   30 %
"""
# solicitan el número de clientes (n) y validando
# que sea mayor a cero
while True:
    n=int(input("Ingresa la cantidad clientes: "))
    if n>0:
        break
    else:
        print("El número de clientes debe ser > 0")
# ¿Se puede hacer este ciclo sin usar un while True? >> TAREA !!!

# solicitando el valor de la entrada, queda de TAREA validar que > 0
valorEntrada=int(input("Valor de la entrada al teatro: "))

contaCat1=contaCat2=contaCat3=0
for i in range(n):
    # este ciclo sólo lee y valida la edad sea >5
    while True:
        edad=int(input("Ingresa tu edad (>5): "))
        if edad>5:
            break
        else:
            print("La edad debe ser > 5")
        # ¿Se puede hacer este ciclo sin usar un while True? >> TAREA !!!
    if edad <= 17:
        # se aplica un 10% de descuento
        descuento=int(valorEntrada*0.1) #round(valorEntrada*0.1,0)
        contaCat1+=descuento
    elif edad <= 50:
        # se aplica un 20% de descuento
        descuento=int(valorEntrada*0.2) #round(valorEntrada*0.2,0)
        contaCat2+=descuento
    else:
        # se aplica un 30% de descuento
        descuento=int(valorEntrada*0.3) #round(valorEntrada*0.3,0)
        contaCat3+=descuento
print("\nReporte final:")
print("Descuento realizados en categotia 1 (05-17  años):",contaCat1)
print("Descuento realizados en categotia 2 (18-50  años):",contaCat2)
print("Descuento realizados en categotia 3 (51 y + años):",contaCat3)
