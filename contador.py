import tkinter as tk

#Crear ventana
ventana = tk.Tk()
ventana.title("Mi contador")

contador = 0

#Función que suma
def sumar():
    global contador
    contador += 1
    texto.config(text = str(contador))

#Muestra el número
texto = tk.Label(ventana, text="0", font=("Calibri",20))
texto.pack()

#Boton
boton = tk.Button(ventana, text="Sumar", command=sumar)
boton.pack()

ventana.mainloop()