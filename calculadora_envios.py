peso = float(input("Ingrese peso del paquete en kilos: "))
distancia = float(input("Ingrese la distancia en kilometros: "))

if peso > 5:
    print("No transportamos paquetes tan pesados")
else:
    tarifa = 2000
    if peso > 2:
        tarifa += 1000
    
    if distancia > 50:
        tarifa += 3000

    print(f"Precio final: ${tarifa}")