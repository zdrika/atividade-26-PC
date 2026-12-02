
import tkinter as tk
from tkinter import messagebox


janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("400x400")


def ler_numeros():
    try:
        n1 = float(entrada1.get().replace(",", "."))
        n2 = float(entrada2.get().replace(",", "."))
        return n1, n2

    except ValueError:
        messagebox.showerror("Erro", "Digite números válidos!")
        return None



def calcular(operacao):
    numeros = ler_numeros()

    if numeros is None:
        return

    n1, n2 = numeros

    try:
        if operacao == "+":
            resultado = n1 + n2

        elif operacao == "-":
            resultado = n1 - n2

        elif operacao == "*":
            resultado = n1 * n2

        elif operacao == "/":
            if n2 == 0:
                messagebox.showerror(
                    "Erro", "Não é possível dividir por zero!"
                )
                return

            resultado = n1 / n2

        elif operacao == "**":
            resultado = n1 ** n2

        texto_resultado = f"Resultado: {resultado:g}"
        resultado_label.config(text=texto_resultado)

        historico_label.config(
            text=f"Última conta: {n1:g} {operacao} {n2:g} = {resultado:g}"
        )

    except OverflowError:
        messagebox.showerror("Erro", "Resultado muito grande!")



def limpar():
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)

    resultado_label.config(text="Resultado:")
    historico_label.config(text="Última conta:")



frame_numeros = tk.Frame(janela)
frame_numeros.pack(pady=10)

tk.Label(frame_numeros, text="Número 1:").grid(row=0, column=0)
entrada1 = tk.Entry(frame_numeros)
entrada1.grid(row=0, column=1)

tk.Label(frame_numeros, text="Número 2:").grid(row=1, column=0)
entrada2 = tk.Entry(frame_numeros)
entrada2.grid(row=1, column=1)



frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=15)

tk.Button(
    frame_botoes, text="+",
    command=lambda: calcular("+")
).grid(row=0, column=0, padx=5)

tk.Button(
    frame_botoes, text="-",
    command=lambda: calcular("-")
).grid(row=0, column=1, padx=5)

tk.Button(
    frame_botoes, text="×",
    command=lambda: calcular("*")
).grid(row=0, column=2, padx=5)

tk.Button(
    frame_botoes, text="÷",
    command=lambda: calcular("/")
).grid(row=0, column=3, padx=5)

tk.Button(
    frame_botoes, text="Potência",
    command=lambda: calcular("**")
).grid(row=1, column=0, columnspan=4, pady=8)



frame_resultado = tk.Frame(janela)
frame_resultado.pack(pady=10)

resultado_label = tk.Label(
    frame_resultado, text="Resultado:",
    font=("Arial", 12, "bold")
)
resultado_label.pack()

historico_label = tk.Label(
    frame_resultado, text="Última conta:"
)
historico_label.pack(pady=5)



tk.Button(
    janela, text="Limpar",
    command=limpar
).pack(pady=10)



janela.mainloop()
