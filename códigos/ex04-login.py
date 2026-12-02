
import tkinter as tk
from tkinter import messagebox


usuario_correto = "aluno"
senha_correta = "1234"


tentativas = 0

def entrar():
    global tentativas

    usuario = entrada_usuario.get()
    senha = entrada_senha.get()

   
    if usuario == "" or senha == "":
        messagebox.showwarning(
            "Atenção", "Preencha todos os campos."
        )
        return

    if usuario == usuario_correto and senha == senha_correta:
        messagebox.showinfo(
            "Bem-vindo", f"Bem-vindo(a), {usuario}!"
        )
        tentativas = 0
    else:
        tentativas += 1

        messagebox.showerror(
            "Erro", "Usuário ou senha incorretos."
        )

        if tentativas >= 3:
            messagebox.showerror(
                "Bloqueado", "Você errou 3 vezes. O programa será fechado."
            )
            janela.destroy()

def limpar():
    entrada_usuario.delete(0, tk.END)
    entrada_senha.delete(0, tk.END)


janela = tk.Tk()
janela.title("Tela de Login")
janela.geometry("350x220")
janela.resizable(False, False)


tk.Label(
    janela, 
    text="Usuário:").grid(
    row=0, column=0, padx=10, pady=15
)

entrada_usuario = tk.Entry(janela)
entrada_usuario.grid(row=0, column=1)


tk.Label(
    janela, 
    text="Senha:").grid(
    row=1, column=0, padx=10, pady=10
)

entrada_senha = tk.Entry(janela, show="*")
entrada_senha.grid(row=1, column=1)


tk.Button(
    janela, text="Entrar", 
    command=entrar
).grid(row=2, column=0, padx=10, pady=20)


tk.Button(
    janela, 
    text="Limpar", 
    command=limpar
).grid(row=2, column=1)

janela.mainloop()
