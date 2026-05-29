"""
Convierte minutos a horas y minutos:
fácil, visual y útil para toda la familia
"""
mins = int(input("Minutos: "))

horas = mins // 60

resto = mins % 60

print(f"Hora: {horas}:{resto}")