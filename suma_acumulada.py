"""
Suma acumulada: recorre del 0 al número indicado 
e imprime actual, anterior y su suma
"""
num = int(input("¿Hasta qué número?: "))

anterior = 0
for actual in range(num + 1):
    print("Actual: ", actual)
    print("Anterior: ", anterior)
    print("Suma: ", anterior + actual)
    anterior = actual