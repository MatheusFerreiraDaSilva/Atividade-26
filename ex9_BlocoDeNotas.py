import tkinter as tk
from tkinter import messagebox

def contar():
    conteudo = texto.get("1.0", "end-1c")

    if conteudo.strip() == "":
        messagebox.showwarning("Aviso", "Não há nada escrito.")
        return

    palavras = len(conteudo.split())
    caracteres = len(conteudo)

    messagebox.showinfo(
        "Contagem",
        f"Palavras: {palavras}\nCaracteres: {caracteres}"
    )

    total.config(text=f"Caracteres: {caracteres}")

def maiusculas():
    conteudo = texto.get("1.0", "end-1c")

    if conteudo.strip() == "":
        messagebox.showwarning("Aviso", "Não há nada escrito.")
        return

    texto.delete("1.0", tk.END)
    texto.insert("1.0", conteudo.upper())

    total.config(text=f"Caracteres: {len(conteudo)}")

def limpar():
    resposta = messagebox.askyesno("Confirmação", "Deseja apagar tudo?")

    if resposta:
        texto.delete("1.0", tk.END)
        total.config(text="Caracteres: 0")

def sair():
    resposta = messagebox.askyesno("Confirmação", "Deseja sair?")

    if resposta:
        janela.destroy()

janela = tk.Tk()
janela.title("Bloco de Notas")

texto = tk.Text(janela, width=50, height=12)
texto.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

tk.Button(janela, text="Contar palavras", command=contar).grid(row=1, column=0, padx=5, pady=5)

tk.Button(janela, text="Maiúsculas", command=maiusculas).grid(row=1, column=1, padx=5, pady=5)

tk.Button(janela, text="Limpar", command=limpar).grid(row=1, column=2, padx=5, pady=5)

tk.Button(janela, text="Sair", command=sair).grid(row=1, column=3, padx=5, pady=5)

total = tk.Label(janela, text="Caracteres: 0")
total.grid(row=2, column=0, columnspan=4, pady=5)

janela.mainloop()
