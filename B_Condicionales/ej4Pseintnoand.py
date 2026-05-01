a = int(input("Colocar primer numero:"))
b = int(input("Colocar segundo numero:"))
c = int(input("Colocar tercer numero:"))
if a > b :
   if a > c :
      print("El mayor es:", a)
   else:
      print("El mayor es:", c)
else:
   if b > c :
      print("El mayor es:", b)
   else:
      print("El mayor es:", c)
