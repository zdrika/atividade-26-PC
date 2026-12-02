
import tkinter as tk
from tkinter import messagebox


def atualizar_total():
    total = lista.size()
    label_total.config(text=f"Itens: {total}")


def adicionar():
    item = entrada.get().strip()

    if item == "":
        messagebox.showwarning(
            "Atenção", "Digite um item para adicionar."
        )
        return


    itens = lista.get(0, tk.END)

    if item in itens:
        messagebox.showwarning(
            "Atenção", "Esse item já está na lista."
        )
        return

    lista.insert(tk.END, item)
    entrada.delete(0, tk.END)

    atualizar_total()


def remover():
    selecionado = lista.curselection()

    if not selecionado:
        messagebox.showinfo(
            "Atenção", "Selecione um item para remover."
        )
        return

    lista.delete(selecionado[0])
    atualizar_total()


def limpar():
    resposta = messagebox.askyesno(
        "Confirmar", "Deseja apagar todos os itens?"
    )

    if resposta:
        lista.delete(0, tk.END)
        atualizar_total()


janela = tk.Tk()
janela.title("Lista de Compras")
janela.geometry("350x400")
janela.resizable(False, False)


tk.Label(janela, text="Digite um item:").pack(pady=5)

entrada = tk.Entry(janela, width=30)
entrada.pack(pady=5)


tk.Button(
    janela, text="Adicionar", command=adicionar
).pack(pady=5)


lista = tk.Listbox(janela, width=35, height=12)
lista.pack(pady=10)


tk.Button(
    janela, text="Remover selecionado", command=remover
).pack(pady=5)


tk.Button(
    janela, text="Limpar lista inteira", command=limpar
).pack(pady=5)


label_total = tk.Label(janela, text="Itens: 0")
label_total.pack(pady=10)

janela.mainloop()
