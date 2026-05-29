def mostrar_historial(lista):
    print("\n========Historial========")
    if len(lista) == 0:
        print("no hay elementos todavía")
    else:
        for calculo in lista:
            print(f"~ {calculo}")
    print("=========================\n")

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
                mostrar_historial(historial)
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
                mostrar_historial(historial)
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
                mostrar_historial(historial)
                continue
                
            if entrada in ["+","-","*","/"]:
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

mostrar_historial(historial)
print("\nSaliendo...")