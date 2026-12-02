

import tkinter as tk

# Criar janela
janela = tk.Tk()
janela.title("Mudando o visual da janela")
janela.geometry("400x350")

# Variáveis
cor = tk.StringVar(value="lightblue")
tamanho = tk.IntVar(value=16)
negrito = tk.BooleanVar(value=False)

# Texto de exemplo
texto = tk.Label(
    janela,
    text="Este é o meu texto.",
    font=("Arial", 16),
    bg="lightblue"
)
texto.pack(pady=15)


# Função para mudar o visual
def mudar_visual():

    estilo = "bold" if negrito.get() else "normal"

    texto.config(
        bg=cor.get(),
        font=("Arial", tamanho.get(), estilo)
    )

    informacao.config(
        text=f"Cor: {cor.get()} | Letra: {tamanho.get()}"
    )


# Grupo de cores
tk.Label(janela, text="Escolha uma cor:").pack()

tk.Radiobutton(
    janela, 
    text="Azul claro",
    variable=cor, 
    value="lightblue",
    command=mudar_visual
).pack()

tk.Radiobutton(
    janela, 
    text="Verde claro",
    variable=cor, 
    value="lightgreen",
    command=mudar_visual
).pack()

tk.Radiobutton(
    janela, 
    text="Amarelo",
    variable=cor, 
    value="yellow",
    command=mudar_visual
).pack()

tk.Radiobutton(
    janela, 
    text="Rosa",
    variable=cor, 
    value="pink",
    command=mudar_visual
).pack()



tk.Label(janela, text="Escolha o tamanho da letra:").pack()

tk.Radiobutton(
    janela, 
    text="Pequena (12)",
    variable=tamanho, value=12,
    command=mudar_visual
).pack()

tk.Radiobutton(
    janela, 
    text="Média (16)",
    variable=tamanho, value=16,
    command=mudar_visual
).pack()

tk.Radiobutton(
    janela, 
    text="Grande (22)",
    variable=tamanho, value=22,
    command=mudar_visual
).pack()



tk.Checkbutton(
    janela, text="Negrito",
    variable=negrito,
    command=mudar_visual
).pack(pady=5)



informacao = tk.Label(
    janela,
    text="Cor: lightblue | Letra: 16"
)
informacao.pack(pady=5)



def restaurar():
    cor.set("lightblue")
    tamanho.set(16)
    negrito.set(False)

    mudar_visual()


tk.Button(
    janela,
    text="Restaurar",
    command=restaurar
).pack(pady=10)


janela.mainloop()
