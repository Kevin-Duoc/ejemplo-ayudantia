import tkinter as tk

# --- Funciones de la calculadora ---

def presionar_tecla(valor):
    """Añade el número o símbolo a la pantalla."""
    actual = pantalla.get()
    pantalla.delete(0, tk.END)
    pantalla.insert(0, str(actual) + str(valor))

def limpiar():
    """Borra todo el contenido de la pantalla."""
    pantalla.delete(0, tk.END)

def calcular():
    """Toma la operación matemática de la pantalla y la resuelve."""
    try:
        # eval() es una función de Python que resuelve operaciones matemáticas en texto
        resultado = eval(pantalla.get()) 
        pantalla.delete(0, tk.END)
        pantalla.insert(0, str(resultado))
    except Exception:
        # Si hay un error (como dividir por cero o escribir "++"), muestra "Error"
        pantalla.delete(0, tk.END)
        pantalla.insert(0, "Error")


# --- Interfaz Gráfica ---

ventana = tk.Tk()
ventana.title("Calculadora")

# Pantalla de la calculadora (Widget Entry)
pantalla = tk.Entry(ventana, width=20, font=("Calibri", 20), justify="right")
# columnspan=4 hace que la pantalla ocupe 4 columnas de ancho
pantalla.grid(row=0, column=0, columnspan=4, padx=10, pady=10) 

# Lista con la disposición de los botones (Texto, Fila, Columna)
botones = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('x', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3)
]

# Crear y colocar los botones en la cuadrícula usando un bucle
for (texto, fila, columna) in botones:
    if texto == '=':
        boton = tk.Button(ventana, text=texto, width=5, height=2, command=calcular)
    elif texto == 'C':
        boton = tk.Button(ventana, text=texto, width=5, height=2, command=limpiar)
    else:
        # Usamos lambda para que cada botón recuerde qué texto debe enviar a la pantalla
        boton = tk.Button(ventana, text=texto, width=5, height=2, command=lambda t=texto: presionar_tecla(t))
    
    boton.grid(row=fila, column=columna, padx=5, pady=5)

ventana.mainloop()