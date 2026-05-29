# num4 = 10
# num5 = 3
# print(num4 % num5)

# for i in range(2,12,3):
#     print(i) 

# notas = []
# alumnos = []

# for i in range(5,21,3):
#     print(i)

# i = 0
# while i != 5:
#     i += 1
#     print(i)

# while True:
#     i = 0
#     i += 1
#     print(i)
#     break
# while True:
#     op = int(input("Ingrese una opcion: "))

#     match op:
#         case 1:
#             print("Elegiste 1")
        
#         case 2:
#             print("dos")
        
#         case 3:
#             print("Saliendo...")
#             break

# while True:
#     print("MENU")
#     op = int(input("--> "))

#     if op == 1:
#         print("elegiste 1")

#     elif op == 2:
#         print("dos")
    
#     elif op == 3:
#         print("tres")

#     else:
#         print("SALIENDO")
#         break

notas = []
alumnos = []

for i in range (3):
    nombre =  input("Introduce tu nombre: ")
    nota = float(input("Ingrese su nota: "))

    notas.append(nota)
    alumnos.append(nombre)

    print(notas)
    print(alumnos)

total = 0
notaMax = notas[0]

for nota in notas:
    total = total + nota
    if nota > notaMax:
        notaMax = nota

media = total / len(notas)

for i in range (len(notas)):
    if notas[i] >= 4:
        estado = "Aprobado"
    else: 
        estado = "Reprobado"
    print("El alumno ", alumnos[i], " se encuentra ",estado," con un ", str(nota[i]))

print("La media es: ",media)
print("La nota mas alta es: ",notaMax)
