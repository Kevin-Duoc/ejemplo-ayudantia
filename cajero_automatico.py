retiro = int(input("Ingrese el monto a retirar: "))

if retiro % 5000 != 0:
    print("Error, monto inválido. Solo tenemos billetes de $10.000 y $5.000")
else:
    billetes_10k = retiro // 10000

    resto = retiro % 10000

    billetes_5k = resto // 5000

    print(f"Se han entregado {billetes_10k} billetes de $10.000 y {billetes_5k} billetes de $5.000")