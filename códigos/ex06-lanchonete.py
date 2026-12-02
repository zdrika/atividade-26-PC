
import tkinter as tk
from tkinter import messagebox


janela = tk.Tk()
janela.title("Pedido de Lanchonete")
janela.geometry("350x400")


titulo = tk.Label(janela, text="🍔 Pedido de Lanchonete",
                  font=("Arial", 16, "bold"))
titulo.pack(pady=10)

precos = {
    "Hambúrguer": 18,
    "Batata frita": 10,
    "Refrigerante": 6,
    "Suco": 7
}


hamburguer = tk.BooleanVar()
batata = tk.BooleanVar()
refrigerante = tk.BooleanVar()
suco = tk.BooleanVar()
gorjeta = tk.BooleanVar()


tk.Checkbutton(janela, text="Hambúrguer - R$ 18,00",
               variable=hamburguer).pack(anchor="w", padx=30)

tk.Checkbutton(janela, text="Batata frita - R$ 10,00",
               variable=batata).pack(anchor="w", padx=30)

tk.Checkbutton(janela, text="Refrigerante - R$ 6,00",
               variable=refrigerante).pack(anchor="w", padx=30)

tk.Checkbutton(janela, text="Suco - R$ 7,00",
               variable=suco).pack(anchor="w", padx=30)

tk.Checkbutton(janela, text="Adicionar gorjeta de 10%",
               variable=gorjeta).pack(pady=10)


resultado = tk.Label(janela, text="Total: R$ 0,00",
                     font=("Arial", 12, "bold"))
resultado.pack(pady=10)



def calcular_total():
    total = 0

    if hamburguer.get():
        total += 18

    if batata.get():
        total += 10

    if refrigerante.get():
        total += 6

    if suco.get():
        total += 7

    if total == 0:
        messagebox.showwarning(
            "Aviso", "Selecione pelo menos um item!"
        )
        return

    if gorjeta.get():
        total += total * 0.10

    valor = f"{total:.2f}".replace(".", ",")
    resultado.config(text=f"Total: R$ {valor}")



def novo_pedido():
    hamburguer.set(False)
    batata.set(False)
    refrigerante.set(False)
    suco.set(False)
    gorjeta.set(False)

    resultado.config(text="Total: R$ 0,00")



tk.Button(janela, text="Calcular total",
          command=calcular_total).pack(pady=5)

tk.Button(janela, text="Novo pedido",
          command=novo_pedido).pack(pady=5)



janela.mainloop()
