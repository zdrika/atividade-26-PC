import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Contador de Cliques")
janela.geometry("360x200")

contador = 0

label = tk.Label(janela, text="0", font=("Times new roman", 40))
label.pack(pady=20)


def atualizar():
    label.config(text=str(contador))

def aumentar():
    global contador
    contador += 1
    atualizar()

    if contador == 10:
        messagebox.showinfo("Aviso", "Você chegou a 10!")
        label.config(fg="#ce0303")

def diminuir():
    global contador

    if contador > 0:
        contador -= 1
    atualizar()

def zerar():
    global contador
    contador = 0
    atualizar()


maise = tk.Button(
     janela,
        text="+1",
        font= ("Times new roman", 15),
        command=aumentar,
        bg = "#b0bcfd"
)
maise.place(x= 45, y=80)

zeror = tk.Button(
    janela,
    text="Zerar",
    font= ("Times new roman", 15),
    command=zerar,
    bg = "#b0bcfd"
)
zeror.place(x= 146, y= 125)



menus= tk.Button(
     janela,
        text="-1",
        font= ("Times new roman", 15),
        command=diminuir,
        bg = "#b0bcfd"
)
menus.place(x= 270, y=80)



janela.resizable(False, False)
janela.mainloop()