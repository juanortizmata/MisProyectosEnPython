import tkinter as tk




# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Mi Primera App Visual")
ventana.geometry("300x200")

# Añadir una etiqueta
etiqueta = tk.Label(ventana, text="¡Hola Mundo Visual!")
etiqueta.pack(pady=20)

# Añadir un botón
boton = tk.Button(ventana, text="Salir", command=ventana.quit)
boton.pack()

# Ejecutar el bucle principal
ventana.mainloop()
