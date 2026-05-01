"""
Un teatro otorga descuentos según la edad del cliente. 
Determine la cantidad de dinero que el teatro deja de percibir
por cada una de las categorías.
Tome en cuenta que los niños menores de 5 años no pueden
entrar al teatro y que existe un precio único en los asientos. 
Los descuentos se hacen tomando en cuenta el 
siguiente cuadro (considere que son “n” clientes):
					    Edad			Descuento
	Categoría 1			05 - 17			   10 %
	Categoría 2			18 - 50			   20 %
	Categoría 3			51 y más	   	   30 %

"""
while True:
    n=int(input("Ingrese la cantidad de clientes"))
    if n > 0:
        break
    else:
        print("El numero de clientes debe ser mayor a 0")
valorentrada=int(input("Valor de la entrada al teatro: "))

contacat1=contacat2=contacat3=0
for i in range(n):
    while True:
        edad=int(input("Ingresa tu edad (mayor o igual 5): "))
        if edad >= 5:
            break
        else:
            print("La edad debe ser mayor a 5 ")
    if edad <= 17:
        descuento=int(valorentrada*0.1)
        contacat1+=descuento
    elif edad <=50:
        descuento=int(valorentrada*0.2)
        contacat2+=descuento
    else:
        descuento=int(valorentrada*0.3)
        contacat3+=descuento
print("\nReporte final: ")
print("Descuento realizados en categoria 1 (05-17 años): ", contacat1)
print("Descuento realizados en categoria 2 (18-50 años): ", contacat2)
print("Descuento realizados en categoria 3 (51 y + años): ", contacat3)
print("Total de no ingresos del teatro:", contacat1+contacat2+contacat3)