'''
Realiza una función en Python que 
reciba por parámetro una lista
de números y retorne su promedio
'''

numeros = [10, 20, 30, 40, 50]

def calcular_promedio(numeros):
    suma_num = sum(numeros)
    total_num = len(numeros)
    promedio = suma_num / total_num
    return promedio

print(calcular_promedio(numeros))