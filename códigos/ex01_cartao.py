import tkinter as tk

janela = tk.Tk()
janela.title("Cartão de visita")
janela.geometry("360x200")

texto = tk.Label(janela, text= "Adriana Andrade", font= ("times new roman", 30), fg="blue").pack(pady=40)
texto = tk.Label(janela, text= "Etec Alberto Santos Dumont", font= ("times new roman", 10)).pack()
texto = tk.Label(janela, text= "Ensino Médio com Téc. em Informática", font= ("times new roman", 10), fg="#041eb5").pack()



janela.mainloop()