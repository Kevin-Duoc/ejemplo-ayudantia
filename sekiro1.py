import random

print("=== SEKIRO: DUELO DE SOMBRAS ===")
print("Reglas: La postura sube. Si alguien llega a 100, recibe un Golpe Mortal.")
print("Opciones: [1] Atacar | [2] Bloquear | [3] Desviar (Parry)\n")

# Variables de estado
postura_jugador = 0
postura_enemigo = 0

# ==========================================
#               CHOQUE 1
# ==========================================
print("--- CHOQUE 1 ---")
# int(input()) asume que el alumno en esta prueba ingresará números correctos (Nivel base)
jugador = int(input("Elige tu movimiento (1, 2, 3): ")) 
enemigo = random.randint(1, 3)

# Mostrar qué hizo el enemigo
if enemigo == 1:
    print("-> El enemigo ATACA!")
elif enemigo == 2:
    print("-> El enemigo se pone en guardia (BLOQUEA)!")
else:
    print("-> El enemigo prepara su espada (DESVÍA)!")

# Lógica del combate
if jugador == 1: # Jugador Ataca
    if enemigo == 1:
        print("¡Choque de espadas! Ambos retroceden.")
        postura_jugador += 20
        postura_enemigo += 20
    elif enemigo == 2:
        print("El enemigo bloquea tu golpe pesado.")
        postura_jugador += 10
        postura_enemigo += 20
    else: 
        print("¡CLANG! El enemigo te hace un Parry perfecto.")
        postura_jugador += 40
        
elif jugador == 2: # Jugador Bloquea
    if enemigo == 1:
        print("Bloqueas el impacto, pero te desestabiliza.")
        postura_jugador += 30
    else:
        print("Ambos están a la defensiva. Silencio tenso.")
        
elif jugador == 3: # Jugador Desvía
    if enemigo == 1:
        print("¡CLANG! ¡Haces un PARRY perfecto!")
        postura_enemigo += 40
    else:
        print("Intentas desviar, pero el enemigo no atacó. ¡Pierdes el equilibrio!")
        postura_jugador += 20
else:
    print("Te quedas quieto por error. Recibes un golpe de lleno.")
    postura_jugador += 40

print(f"[Postura] Tú: {postura_jugador}/100 | Enemigo: {postura_enemigo}/100\n")


# ==========================================
#               CHOQUE 2
# ==========================================
print("--- CHOQUE 2 ---")
jugador = int(input("Elige tu movimiento (1, 2, 3): ")) 
enemigo = random.randint(1, 3)

if enemigo == 1:
    print("-> El enemigo ATACA!")
elif enemigo == 2:
    print("-> El enemigo se pone en guardia (BLOQUEA)!")
else:
    print("-> El enemigo prepara su espada (DESVÍA)!")

if jugador == 1:
    if enemigo == 1:
        print("¡Choque de espadas! Ambos retroceden.")
        postura_jugador += 20
        postura_enemigo += 20
    elif enemigo == 2:
        print("El enemigo bloquea tu golpe pesado.")
        postura_jugador += 10
        postura_enemigo += 20
    else: 
        print("¡CLANG! El enemigo te hace un Parry perfecto.")
        postura_jugador += 40
elif jugador == 2: 
    if enemigo == 1:
        print("Bloqueas el impacto, pero te desestabiliza.")
        postura_jugador += 30
    else:
        print("Ambos están a la defensiva. Silencio tenso.")
elif jugador == 3: 
    if enemigo == 1:
        print("¡CLANG! ¡Haces un PARRY perfecto!")
        postura_enemigo += 40
    else:
        print("Intentas desviar, pero el enemigo no atacó. ¡Pierdes el equilibrio!")
        postura_jugador += 20
else:
    print("Te quedas quieto por error. Recibes un golpe de lleno.")
    postura_jugador += 40

print(f"[Postura] Tú: {postura_jugador}/100 | Enemigo: {postura_enemigo}/100\n")


# ==========================================
#               CHOQUE 3
# ==========================================
print("--- CHOQUE 3 ---")
jugador = int(input("Elige tu movimiento (1, 2, 3): ")) 
enemigo = random.randint(1, 3)

if enemigo == 1:
    print("-> El enemigo ATACA!")
elif enemigo == 2:
    print("-> El enemigo se pone en guardia (BLOQUEA)!")
else:
    print("-> El enemigo prepara su espada (DESVÍA)!")

if jugador == 1:
    if enemigo == 1:
        print("¡Choque de espadas! Ambos retroceden.")
        postura_jugador += 20
        postura_enemigo += 20
    elif enemigo == 2:
        print("El enemigo bloquea tu golpe pesado.")
        postura_jugador += 10
        postura_enemigo += 20
    else: 
        print("¡CLANG! El enemigo te hace un Parry perfecto.")
        postura_jugador += 40
elif jugador == 2: 
    if enemigo == 1:
        print("Bloqueas el impacto, pero te desestabiliza.")
        postura_jugador += 30
    else:
        print("Ambos están a la defensiva. Silencio tenso.")
elif jugador == 3: 
    if enemigo == 1:
        print("¡CLANG! ¡Haces un PARRY perfecto!")
        postura_enemigo += 40
    else:
        print("Intentas desviar, pero el enemigo no atacó. ¡Pierdes el equilibrio!")
        postura_jugador += 20
else:
    print("Te quedas quieto por error. Recibes un golpe de lleno.")
    postura_jugador += 40

print(f"[Postura] Tú: {postura_jugador}/100 | Enemigo: {postura_enemigo}/100\n")

# ==========================================
#            RESOLUCIÓN FINAL
# ==========================================
print("=== RESULTADO DEL DUELO ===")
if postura_jugador >= 100 and postura_enemigo >= 100:
    print("Ambos cayeron por el cansancio. ¡Empate!")
elif postura_jugador >= 100:
    print("☠️  Tú postura fue rota... HAS MUERTO.")
elif postura_enemigo >= 100:
    print("🗡️  Rompiste la postura del enemigo... ¡SHINOBI EXECUTION!")
else:
    if postura_jugador < postura_enemigo:
        print("El duelo termina. Lograste mantener mejor el equilibrio. ¡Ganas por puntos!")
    elif postura_jugador > postura_enemigo:
        print("El duelo termina. El enemigo está en mejor estado. ¡Pierdes por puntos!")
    else:
        print("El duelo termina en un empate técnico.")