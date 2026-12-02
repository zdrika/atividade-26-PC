
import tkinter as tk
from tkinter import ttk, messagebox


janela = tk.Tk()
janela.title("Cadastro de Aluno")
janela.geometry("500x750")
janela.resizable(False, False)



nome = tk.StringVar()
turma = tk.StringVar()
periodo = tk.StringVar()

programacao = tk.BooleanVar()
redes = tk.BooleanVar()
design = tk.BooleanVar()
regras = tk.BooleanVar()



titulo = tk.Label(
    janela,
    text="Ficha de Cadastro de Aluno",
    font=("Arial", 16, "bold")
)
titulo.pack(pady=10)



frame_dados = tk.Frame(janela)
frame_dados.pack(pady=5)

tk.Label(frame_dados, text="Nome completo:").grid(
    row=0, column=0, sticky="w"
)

entrada_nome = tk.Entry(
    frame_dados, textvariable=nome, width=35
)
entrada_nome.grid(row=1, column=0, pady=5)

tk.Label(frame_dados, text="Turma:").grid(
    row=2, column=0, sticky="w"
)

opcoes_turma = ttk.Combobox(
    frame_dados,
    textvariable=turma,
    values=[
        "1MA", "1MB", "1MC", "1MG", "1ME", "1MS",
        "1MI", "1ML", "1MGA",

        "2MA", "2MB", "2MC", "2MG", "2ME", "2MS",
        "2MI", "2ML", "2MGA",

        "3MA", "3MB", "3MC", "3MG", "3ME", "3MS"
    ],
    state="readonly",
    width=32
)

opcoes_turma.grid(row=3, column=0, pady=5)



frame_periodo = tk.Frame(janela)
frame_periodo.pack(pady=5)

tk.Label(
    frame_periodo,
    text="Escolha o período:",
    font=("Arial", 10, "bold")
).pack()

tk.Radiobutton(
    frame_periodo,
    text="Manhã",
    variable=periodo,
    value="Manhã"
).pack(anchor="w")

tk.Radiobutton(
    frame_periodo,
    text="Tarde",
    variable=periodo,
    value="Tarde"
).pack(anchor="w")

tk.Radiobutton(
    frame_periodo,
    text="Noite",
    variable=periodo,
    value="Noite"
).pack(anchor="w")



frame_interesses = tk.Frame(janela)
frame_interesses.pack(pady=5)

tk.Label(
    frame_interesses,
    text="Escolha seus interesses:",
    font=("Arial", 10, "bold")
).pack()

tk.Checkbutton(
    frame_interesses,
    text="Programação",
    variable=programacao
).pack(anchor="w")

tk.Checkbutton(
    frame_interesses,
    text="Redes",
    variable=redes
).pack(anchor="w")

tk.Checkbutton(
    frame_interesses,
    text="Design",
    variable=design
).pack(anchor="w")



tk.Checkbutton(
    janela,
    text="Li e aceito as regras",
    variable=regras
).pack(pady=5)


def validar():

    if nome.get().strip() == "":
        messagebox.showwarning(
            "Atenção", "Digite seu nome completo!"
        )
        return False

    if turma.get() == "":
        messagebox.showwarning(
            "Atenção", "Escolha uma turma!"
        )
        return False

    if periodo.get() == "":
        messagebox.showwarning(
            "Atenção", "Escolha um período!"
        )
        return False

    if regras.get() == False:
        messagebox.showwarning(
            "Atenção", "Você precisa aceitar as regras!"
        )
        return False

    return True



def cadastrar():

    if validar():

        interesses = []

        if programacao.get():
            interesses.append("Programação")

        if redes.get():
            interesses.append("Redes")

        if design.get():
            interesses.append("Design")

        if len(interesses) == 0:
            interesses.append("Nenhum")

        resumo = (
            f"Nome: {nome.get()}\n"
            f"Turma: {turma.get()}\n"
            f"Período: {periodo.get()}\n"
            f"Interesses: {', '.join(interesses)}"
        )

        messagebox.showinfo(
            "Cadastro realizado",
            resumo
        )


        lista_alunos.insert(
            tk.END,
            f"{nome.get()} - {turma.get()}"
        )



def limpar():

    nome.set("")
    turma.set("")
    periodo.set("")

    programacao.set(False)
    redes.set(False)
    design.set(False)
    regras.set(False)



def sair():

    resposta = messagebox.askyesno(
        "Sair", "Deseja fechar o programa?"
    )

    if resposta:
        janela.destroy()



frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=10)

tk.Button(
    frame_botoes,
    text="Cadastrar",
    command=cadastrar,
    width=12
).grid(row=0, column=0, padx=5)

tk.Button(
    frame_botoes,
    text="Limpar",
    command=limpar,
    width=12
).grid(row=0, column=1, padx=5)

tk.Button(
    frame_botoes,
    text="Sair",
    command=sair,
    width=12
).grid(row=0, column=2, padx=5)



frame_lista = tk.Frame(janela)
frame_lista.pack(pady=10)

tk.Label(
    frame_lista,
    text="Alunos cadastrados:",
    font=("Arial", 11, "bold")
).pack()

lista_alunos = tk.Listbox(
    frame_lista,
    width=45,
    height=6
)
lista_alunos.pack(pady=5)



def remover():

    selecionado = lista_alunos.curselection()

    if len(selecionado) == 0:
        messagebox.showwarning(
            "Atenção", "Selecione um aluno para remover!"
        )
    else:
        lista_alunos.delete(selecionado[0])



tk.Button(
    frame_lista,
    text="Remover selecionado",
    command=remover
).pack(pady=5)


janela.mainloop()
