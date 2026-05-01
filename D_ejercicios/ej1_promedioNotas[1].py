"""
Crear un programa que permita calcular el promedio de 
notas de los/as estudiantes
1. No se conoce la cantidad de estudiantes
2. No se conoce la cantidad de notas de cada estudiante
3. Debes considerar:
   a) validar rango de la nota (1-7)
   b) validar respuesta (S o N) debe validar la letra ingresada
   c) Calcular el promedio
"""
while True:
   # MODULO NOTAS
   print("\n** CALCULANDO PROMEDIO DEL/LA ESTUDIANTE ***")
   n=suma=0    # n: contador de notas
   while True:
      while True:
         mensaje="Ingresa nota # "+str(n+1)+": "
         nota=float(input(mensaje))
         if nota>=1 and nota<=7:
            n+=1
            suma+=nota
            break
         else:
            print("Nota fuera de rango...")
      while True:
         res=input("\nDeseas ingresar otra nota (S/N): ").upper()
         if res=="S" or res=="N":
            break
         else:
            print("Debes ingresar sólo 'S' o 'N'")
      if res=="N":
         break
   print("Tu promedio es:",round(suma/n,1))
   # control respuesta para más estudiantes
   while True:
      res=input("\nDeseas ingresar otro estudiante (S/N): ").upper()
      if res=="S" or res=="N":
         break
      else:
         print("Debes ingresar sólo 'S' o 'N'")
   if res=="N":
      break
print("\n*** PROCESO FINALIZADO ***")
