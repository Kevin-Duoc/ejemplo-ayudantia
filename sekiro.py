import random as rd

print("~~~PVP SEKIRO~~~")
print("Opciones: [1] Atacar | [2] Bloquear | [3] Parry |[4]Esquivar\n")
postura_jugador = 0
postura_enemigo = 0
print("~~~CHOQUE 1~~~")
jugador = int(input("Elige tu movimiento (1, 2, 3, 4): "))
dado = rd.randint(1, 8)

if dado <= 3:
    enemigo = "Ataque Normal"
elif dado == 4:
    enemigo = "Bloqueo"
elif dado <= 6:
    enemigo = "Estocada"
else:
    enemigo = "Agarre"
print(f"Enemigo: {enemigo}")

if enemigo == "Ataque Normal":
    if jugador == 1:
        print("Choque de espadas.")
        postura_jugador += 30
        postura_enemigo += 30
    elif jugador == 2:
        print("Bloqueas el golpe.")
        postura_jugador += 10
    elif jugador == 3:
        print("¡Parry Perfecto!")
        postura_enemigo += 40
    else:
        print("Esquivas el ataque normal.")
elif enemigo == "Bloqueo":
    if jugador == 1:
        print("Atacas su defensa.")
        postura_jugador += 20
        postura_enemigo += 10
    else:
        print("Ambos a la defensiva. No pasa nada.")
elif enemigo == "Estocada":
    if jugador == 3:
        print("¡Parry Perfecto!")
        postura_enemigo += 60
    elif jugador == 1:
        print("Intentas atacar pero te empala.")
        postura_jugador += 50
    elif jugador == 2:
        print("La estocada rompe tu bloqueo.")
        postura_jugador += 40
    else:
        print("Esquivas el ataque de estocada.")
elif enemigo == "Agarre":
    if jugador == 4:
        print("Esquivas justo a tiempo y contraatacas.")
        postura_enemigo += 20
    else:
        print("Te agarra. No puedes bloquear ni hacer parry a esto.")
        postura_jugador += 50
print(f"Postura -> Tú: {postura_jugador}/100 | Enemigo: {postura_enemigo}/100\n")

print("~~~CHOQUE 2~~~")
jugador = int(input("Elige tu movimiento (1, 2, 3, 4): "))
dado = rd.randint(1, 8)

if dado <= 3:
    enemigo = "Ataque Normal"
elif dado == 4:
    enemigo = "Bloqueo"
elif dado <= 6:
    enemigo = "Estocada"
else:
    enemigo = "Agarre"
print(f"Enemigo: {enemigo}")

if enemigo == "Ataque Normal":
    if jugador == 1:
        print("Choque de espadas.")
        postura_jugador += 30
        postura_enemigo += 30
    elif jugador == 2:
        print("Bloqueas el golpe.")
        postura_jugador += 10
    elif jugador == 3:
        print("¡Parry Perfecto!")
        postura_enemigo += 40
    else:
        print("Esquivas el ataque normal.")
elif enemigo == "Bloqueo":
    if jugador == 1:
        print("Atacas su defensa.")
        postura_jugador += 20
        postura_enemigo += 10
    else:
        print("Ambos a la defensiva. No pasa nada.")
elif enemigo == "Estocada":
    if jugador == 3:
        print("¡Parry Perfecto!")
        postura_enemigo += 60
    elif jugador == 1:
        print("Intentas atacar pero te empala.")
        postura_jugador += 50
    elif jugador == 2:
        print("La estocada rompe tu bloqueo.")
        postura_jugador += 40
    else:
        print("Esquivas el ataque de estocada.")
elif enemigo == "Agarre":
    if jugador == 4:
        print("Esquivas justo a tiempo y contraatacas.")
        postura_enemigo += 20
    else:
        print("Te agarra. No puedes bloquear ni hacer parry a esto.")
        postura_jugador += 50
print(f"Postura -> Tú: {postura_jugador}/100 | Enemigo: {postura_enemigo}/100\n")

print("~~~CHOQUE 3~~~")
jugador = int(input("Elige tu movimiento (1, 2, 3, 4): "))
dado = rd.randint(1, 8)

if dado <= 3:
    enemigo = "Ataque Normal"
elif dado == 4:
    enemigo = "Bloqueo"
elif dado <= 6:
    enemigo = "Estocada"
else:
    enemigo = "Agarre"
print(f"Enemigo: {enemigo}")

if enemigo == "Ataque Normal":
    if jugador == 1:
        print("Choque de espadas.")
        postura_jugador += 30
        postura_enemigo += 30
    elif jugador == 2:
        print("Bloqueas el golpe.")
        postura_jugador += 10
    elif jugador == 3:
        print("¡Parry Perfecto!")
        postura_enemigo += 40
    else:
        print("Esquivas el ataque normal.")
elif enemigo == "Bloqueo":
    if jugador == 1:
        print("Atacas su defensa.")
        postura_jugador += 20
        postura_enemigo += 10
    else:
        print("Ambos a la defensiva. No pasa nada.")
elif enemigo == "Estocada":
    if jugador == 3:
        print("¡Parry Perfecto!")
        postura_enemigo += 60
    elif jugador == 1:
        print("Intentas atacar pero te empala.")
        postura_jugador += 50
    elif jugador == 2:
        print("La estocada rompe tu bloqueo.")
        postura_jugador += 40
    else:
        print("Esquivas el ataque de estocada.")
elif enemigo == "Agarre":
    if jugador == 4:
        print("Esquivas justo a tiempo y contraatacas.")
        postura_enemigo += 20
    else:
        print("Te agarra. No puedes bloquear ni hacer parry a esto.")
        postura_jugador += 50
print(f"Postura -> Tú: {postura_jugador}/100 | Enemigo: {postura_enemigo}/100\n")

print("~~~RESULTADO~~~")
if postura_jugador >= 100 and postura_enemigo >= 100:
    print("Empate. Ambos caen.")
elif postura_jugador >= 100:
    print("HAS MUERTO.")
elif postura_enemigo >= 100:
    print("GOLPE MORTAL.")
else:
    if postura_jugador < postura_enemigo:
        print("Ganas por puntos de postura.")
    elif postura_jugador > postura_enemigo:
        print("Pierdes por puntos de postura.")
    else:
        print("Empate técnico.")