from tkinter import *


vent= Tk()
vent.title("Ejemplo de place")
vent.geometry("400x200")

def fnSuma():
    n1 = txt1.get()
    n2 = txt2.get()
    r = float(n1) + float(n2)
    txt3.delete(0,'end')
    txt3.insert(0,r)


lbl1 = Label(vent, text="Primer Número", bg="yellow")
lbl1.place(relx=0.03, rely=0.03, relwidth=0.25, relheight=0.10)
txt1 = Entry(vent, bg="Pink")
txt1.place(relx=0.35, rely=0.03, relwidth=0.25, relheight=0.10)

lbl2 = Label(vent, text="Segundo Número", bg="yellow")
lbl2.place(relx=0.03, rely=0.25, relwidth=0.25, relheight=0.10)
txt2 = Entry(vent, bg="Pink")
txt2.place(relx=0.35, rely=0.25, relwidth=0.25, relheight=0.10)

btn1=Button(vent, text="Sumar", command=fnSuma)
btn1.place(relx=0.75, rely=0.75, relwidth=0.25, relheight=0.10)

lbl3 = Label(vent, text="Resultado", bg="yellow")
lbl3.place(relx=0.03, rely=0.75, relwidth=0.25, relheight=0.10)
txt3 = Entry(vent, bg="Pink")
txt3.place(relx=0.35, rely=0.75, relwidth=0.25, relheight=0.10)

vent.mainloop()