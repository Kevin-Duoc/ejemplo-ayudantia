entrada = ""
historial = []

while entrada != "s":
    try:
        print("\n[s] Salir | [h] Historial")
        
        while True:
            entrada = input("Número 1: ").strip().lower()
            if entrada == "s":
                break
            
            elif entrada == "h":
                print("\n========Historial========")
                if len(historial) == 0:
                    print("no hay elementos todavía")
                else:
                    for calculo in historial:
                        print(f"~ {calculo}")
                print("=========================\n")
                continue
            
            try:
                num1 = float(entrada)
                break
            except ValueError:
                print("Error, ingresar un número")
                
        if entrada == "s":
            continue

        while True:
            entrada = input("Número 2: ").strip().lower()
            if entrada == "s":
                break

            elif entrada == "h":
                print("\n========Historial========")
                if len(historial) == 0:
                    print("no hay elementos todavía")
                else:
                    for calculo in historial:
                        print(f"~ {calculo}")
                print("========================\n")
                continue

            try:
                num2 = float(entrada)
                break
            except ValueError:
                print("Error, ingresar un número")
        if entrada == "s":
            continue
        
        while True:
            entrada = input("       ( + - * / )\nIntroduce una operacion: ").strip().lower()
            if entrada == "s":
                break
            elif entrada == "h":
                print("\n========Historial========")
                if len(historial) == 0:
                    print("No hay elementos todavía")
                else:
                    for calculo in historial:
                        print(f"~ {calculo}")
                print("=========================\n")
                continue
            if entrada in ["+","-","*","/"]:
            #if entrada == "+" or entrada == "-" or entrada == "*" or entrada == "/":
            # if entrada in "+-*/":     <--no optimo
                break
            else:
                print("Operador inválido")
        if entrada == "s":
            continue

        op = entrada
        match op:
            case "+":
                res = num1 + num2
            case "-":
                res = num1 - num2
            case "*":
                res = num1 * num2
            case "/":
                res = num1 / num2
        
        memoria_op = f"{num1} {op} {num2} = {res}"
        print(f"\n{memoria_op}")
        historial.append(memoria_op) 

    except ZeroDivisionError:
        print("Error: No se puede dividir en 0\n")
    except (KeyboardInterrupt, EOFError):
        entrada = "s"

print("\n========Historial========")
if len(historial) == 0:
    print()
else:
    for calculo in historial:
        print(f"- {calculo}")
print("\nSaliendo...")