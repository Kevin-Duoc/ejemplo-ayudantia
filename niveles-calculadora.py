# CÓDIGO AL FINAL DEL NIVEL 1
entrada = ""
while entrada != "s":
    print("Presione \"s\" para salir")
    
    num1 = float(input("Número 1: ").strip().lower())
    num2 = float(input("Número 2: ").strip().lower())
    op = input("Introduce una operacion (+ - * /): ").strip().lower()

    match op:
        case "+": res = num1 + num2
        case "-": res = num1 - num2
        case "*": res = num1 * num2
        case "/": res = num1 / num2
    
    print(f"\n{num1} {op} {num2} = {res}\n")
    

# CÓDIGO AL FINAL DEL NIVEL 2
entrada = ""
while entrada != "s":
    try:
        print("Presione \"s\" para salir")
        
        entrada = input("Número 1: ").strip().lower()
        if entrada == "s":
            break # Sale si la primera entrada es 's'
            
        num1 = float(entrada)
        num2 = float(input("Número 2: ").strip().lower()) # Si aquí meten una letra (o la 's'), salta al except y se reinicia
        op = input("Introduce una operacion (+ - * /): ").strip().lower()

        match op:
            case "+": res = num1 + num2
            case "-": res = num1 - num2
            case "*": res = num1 * num2
            case "/": res = num1 / num2
        
        print(f"\n{num1} {op} {num2} = {res}\n")
        
    except ValueError:
        print("Error, ingresar un número")

    
# CÓDIGO AL FINAL DEL NIVEL 3
entrada = ""
while entrada != "s":
    try:
        print("Presione \"s\" para salir")
        
        # Sub-bucle Num 1
        while True:
            entrada = input("Número 1: ").strip().lower()
            try:
                num1 = float(entrada)
                break # Rompe el sub-bucle si es válido
            except ValueError:
                print("Error, ingresar un número")
                
        # Sub-bucle Num 2
        while True:
            entrada = input("Número 2: ").strip().lower()
            try:
                num2 = float(entrada)
                break # Rompe el sub-bucle si es válido
            except ValueError:
                print("Error, ingresar un número") # Si meten "s" aquí, se quedan ATRAPADOS.
                
        # Sub-bucle Op
        while True:
            op = input("Introduce una operacion (+ - * /): ").strip().lower()
            if op in ["+", "-", "*", "/"]:
                break
            else:
                print("operador invalido")

        match op:
            case "+": res = num1 + num2
            case "-": res = num1 - num2
            case "*": res = num1 * num2
            case "/": res = num1 / num2
        
        print(f"\n{num1} {op} {num2} = {res}\n")
        
    except ValueError:
        pass # Ya no se usa tanto el general, porque se maneja en los sub-bucles


# CÓDIGO AL FINAL DEL NIVEL 4
entrada = ""
while entrada != "s":
    print("Presione \"s\" para salir")
    
    # Sub-bucle Num 1
    while True:
        entrada = input("Número 1: ").strip().lower()
        if entrada == "s":
            break
        try:
            num1 = float(entrada)
            break
        except ValueError:
            print("Error, ingresar un número")
    
    if entrada == "s": continue # Interrumpe el ciclo principal si se presionó "s"

    # Sub-bucle Num 2
    while True:
        entrada = input("Número 2: ").strip().lower()
        if entrada == "s":
            break
        try:
            num2 = float(entrada)
            break
        except ValueError:
            print("Error, ingresar un número")
            
    if entrada == "s": continue

    # Sub-bucle Op
    while True:
        entrada = input("Introduce una operacion (+ - * /): ").strip().lower()
        if entrada == "s":
            break
        if entrada in ["+", "-", "*", "/"]:
            break
        else:
            print("operador invalido")
            
    if entrada == "s": continue

    op = entrada
    match op:
        case "+": res = num1 + num2
        case "-": res = num1 - num2
        case "*": res = num1 * num2
        case "/": res = num1 / num2
    
    print(f"\n{num1} {op} {num2} = {res}\n")


# CÓDIGO FINAL (NIVELES 5 Y 6 COMPLETADOS)
entrada = ""
while entrada != "s":
    try: 
        print("Presione \"s\" para salir")
        
        # ... (Todo el código del Nivel 4 va aquí adentro exactamente igual) ...
        # (Sub-bucle Num1, Sub-bucle Num2, Sub-bucle Op, y el match-case)
        # ...

        print(f"\n{num1} {op} {num2} = {res}\n")
        
    except ZeroDivisionError: # NIVEL 5
        print("No se puede dividir en 0")
    except (KeyboardInterrupt, EOFError): # NIVEL 6
        entrada = "s" # Forzamos la salida limpia

print("\nSaliendo...")