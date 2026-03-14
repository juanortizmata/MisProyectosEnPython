from tkinter import *

def miFuncion():
    print("Este mensaje es del boton")
          

ventana = Tk()
ventana.title("Hola Munnndo")

ventana.geometry("400x200")

lbl= Label(ventana,text="Este es un label")
lbl.pack()

btn = Button(ventana, text="Presionar", command=miFuncion)
btn.config(fg="red", bg="yellow")
btn.pack()

ventana.mainloop()