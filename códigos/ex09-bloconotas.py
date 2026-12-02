
import tkinter as tk
from tkinter import messagebox


janela = tk.Tk()
janela.title("Bloco de Notas")
janela.geometry("500x450")


titulo = tk.Label(
    janela,
    text="Meu Bloco de Notas",
    font=("Arial", 16, "bold")
)
titulo.pack(pady=10)


texto = tk.Text(janela, width=50, height=12)
texto.pack(pady=10)



def contar_palavras():
    conteudo = texto.get("1.0", "end-1c")

    if conteudo.strip() == "":
        messagebox.showwarning(
            "Aviso", "Você ainda não escreveu nada!"
        )
        return

    palavras = conteudo.split()
    caracteres = len(conteudo)

    messagebox.showinfo(
        "Contagem",
        f"Palavras: {len(palavras)}\nCaracteres: {caracteres}"
    )

    informacao.config(
        text=f"Quantidade de caracteres: {caracteres}"
    )



def maiusculas():
    conteudo = texto.get("1.0", "end-1c")

    if conteudo.strip() == "":
        messagebox.showwarning(
            "Aviso", "Você ainda não escreveu nada!"
        )
        return

    texto.delete("1.0", "end")
    texto.insert("1.0", conteudo.upper())



def limpar():
    resposta = messagebox.askyesno(
        "Limpar", "Deseja apagar todo o texto?"
    )

    if resposta:
        texto.delete("1.0", "end")
        informacao.config(text="Quantidade de caracteres: 0")



def sair():
    resposta = messagebox.askyesno(
        "Sair", "Deseja fechar o programa?"
    )

    if resposta:
        janela.destroy()


tk.Button(
    janela,
    text="Contar palavras",
    command=contar_palavras
).pack(pady=5)

tk.Button(
    janela,
    text="Maiúsculas",
    command=maiusculas
).pack(pady=5)

tk.Button(
    janela,
    text="Limpar",
    command=limpar
).pack(pady=5)

tk.Button(
    janela,
    text="Sair",
    command=sair
).pack(pady=5)



informacao = tk.Label(
    janela,
    text="Quantidade de caracteres: 0"
)
informacao.pack(pady=10)



janela.mainloop()
