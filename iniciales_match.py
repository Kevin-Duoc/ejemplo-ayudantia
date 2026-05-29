import json
import time

ROJO, RESET = "\033[91m", "\033[0m"

with open("letras.json", "r", encoding="utf-8") as f:
    letras = json.load(f)

inicial_1 = input("Inicial de tu persona especial: ").strip().upper()
inicial_2 = input("Tu inicial: ").strip().upper()

print("\n")
print(f"{ROJO}Uniéndolos....{RESET}")
print("\n\n")
time.sleep(1)

letra1 = [linea.ljust(20)[:20] for linea in letras.get(inicial_1,
                                                       [inicial_1*20]*20)]
letra1 += [" "*20] * (20 - len(letra1))
letra1 =letra1[:20]

corazon = [linea.ljust(20)[:20] for linea in letras.get("CORAZON",
                                                        [" "*20]*20)]
corazon += [" "*20] * (20 - len(corazon))
corazon = corazon[:20]

letra2 = [linea.ljust(20)[:20] for linea in letras.get(inicial_2,
                                                       [inicial_2*20]*20)]
letra2 += [" "*20] * (20 - len(letra2))
letra2 =letra2[:20]

for i in range(20):
    linea_corazon = corazon[i].replace("♥", f"{ROJO}♥{RESET}")
    print(f"{letra1[i]}   {linea_corazon}   {letra2[i]}")
    time.sleep(0.5)
