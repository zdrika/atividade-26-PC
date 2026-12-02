
import tkinter as tk
from tkinter import messagebox

def converter():
    try:
        celsius = float(entrada.get().replace(",", "."))
        fahrenheit = celsius * 9 / 5 + 32
        resultado.config(
            text=f"{celsius:.1f} °C = {fahrenheit:.1f} °F"
        )
    except ValueError:
        messagebox.showerror("Erro", "Digite uma temperatura válida!")

def limpar():
    entrada.delete(0, tk.END)
    resultado.config(text="")

def converter_reverso():
    try:
        fahrenheit = float(entrada.get().replace(",", "."))
        celsius = (fahrenheit - 32) * 5 / 9
        resultado.config(
            text=f"{fahrenheit:.1f} °F = {celsius:.1f} °C"
        )
    except ValueError:
        messagebox.showerror("Erro", "Digite uma temperatura válida!")


janela = tk.Tk()
janela.title("Conversor de Temperatura")
janela.geometry("350x250")
janela.resizable(False, False)


tk.Label(janela, text="Celsius:").grid(
    row=0, column=0, padx=10, pady=15
)

entrada = tk.Entry(janela)
entrada.grid(row=0, column=1, padx=10)


tk.Button(
    janela, 
    text="Converter", 
    command=converter
).grid(row=1, column=0, padx=5, pady=10)

tk.Button(
    janela, 
    text="Limpar", 
    command=limpar
).grid(row=1, column=1, padx=5)

resultado = tk.Label(
    janela, 
    text="", 
    font=("Arial", 12))
resultado.grid(row=2, column=0, columnspan=2, pady=10)


tk.Button(
    janela, 
    text="Fahrenheit para Celsius",
    command=converter_reverso
).grid(row=3, column=0, columnspan=2, pady=10)

janela.mainloop()
