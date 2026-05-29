edad = int(input("Ingrese su edad: "))
lista_vip = int(input("Se encuentra en la lista? 1 = SI 2 = NO"))

if edad <= 17:
    print("Acceso denegado. Eres menor de edad.")
elif edad >= 18 and lista_vip == 2:
    print("Puedes entrar. La entrada cuesta $10.000")
elif edad >= 18 and lista_vip == 1:
    print("Puedes entrar gratis. ¡Tienes un trago de cortesía!")

