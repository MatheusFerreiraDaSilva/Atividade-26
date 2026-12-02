import tkinter as tk
from tkinter import ttk, messagebox

def validar():
    nome = entrada_nome.get().strip()

    if nome == "":
        messagebox.showwarning("Aviso", "Digite seu nome completo.")
        return False

    if turma.get() == "":
        messagebox.showwarning("Aviso", "Selecione uma turma.")
        return False

    if periodo.get() == "":
        messagebox.showwarning("Aviso", "Selecione um período.")
        return False

    if not regras.get():
        messagebox.showwarning("Aviso", "Você precisa aceitar as regras.")
        return False

    return True

def cadastrar():
    if not validar():
        return

    nome = entrada_nome.get().strip()
    interesses_escolhidos = [nome_item for nome_item, var in interesses if var.get()]

    if not interesses_escolhidos:
        interesses_escolhidos = ["Nenhum"]

    mensagem = (
        f"Nome: {nome}\n"
        f"Turma: {turma.get()}\n"
        f"Período: {periodo.get()}\n"
        f"Interesses: {', '.join(interesses_escolhidos)}"
    )

    messagebox.showinfo("Cadastro realizado", mensagem)

    alunos.insert(tk.END, f"{nome} - {turma.get()}")

def limpar():
    entrada_nome.delete(0, tk.END)
    turma.set("")
    periodo.set("")
    regras.set(False)

    for nome_item, var in interesses:
        var.set(False)

def remover():
    selecionado = alunos.curselection()

    if not selecionado:
        messagebox.showinfo("Aviso", "Selecione um aluno para remover.")
    else:
        alunos.delete(selecionado[0])

def sair():
    resposta = messagebox.askyesno("Confirmação", "Deseja sair?")

    if resposta:
        janela.destroy()

janela = tk.Tk()
janela.title("Cadastro de Aluno")
janela.resizable(False, False)

tk.Label(janela, text="FICHA DE CADASTRO DE ALUNO", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(janela, text="Nome completo:").grid(row=1, column=0, sticky="w", padx=5, pady=5)

entrada_nome = tk.Entry(janela, width=30)
entrada_nome.grid(row=1, column=1, padx=5, pady=5)

tk.Label(janela, text="Turma:").grid(row=2, column=0, sticky="w", padx=5, pady=5)

turma = tk.StringVar()

combo_turma = ttk.Combobox(
    janela,
    textvariable=turma,
    values=["1MI", "1MA", "1ML"],
    state="readonly"
)
combo_turma.grid(row=2, column=1, padx=5, pady=5)

tk.Label(janela, text="Período:").grid(row=3, column=0, sticky="w", padx=5, pady=5)

periodo = tk.StringVar(value="")

frame_periodo = tk.Frame(janela)
frame_periodo.grid(row=3, column=1, sticky="w")

tk.Radiobutton(frame_periodo, text="Manhã", variable=periodo, value="Manhã").pack(side="left")

tk.Radiobutton(frame_periodo, text="Tarde", variable=periodo, value="Tarde").pack(side="left")

tk.Radiobutton(frame_periodo, text="Noite", variable=periodo, value="Noite").pack(side="left")

tk.Label(janela, text="Interesses:").grid(row=4, column=0, sticky="w", padx=5, pady=5)

frame_interesses = tk.Frame(janela)
frame_interesses.grid(row=4, column=1, sticky="w")

programacao = tk.BooleanVar()
redes = tk.BooleanVar()
design = tk.BooleanVar()

interesses = [
    ("Programação", programacao),
    ("Redes", redes),
    ("Design", design)
]

for nome_item, var in interesses:
    tk.Checkbutton(frame_interesses, text=nome_item, variable=var).pack(anchor="w")

regras = tk.BooleanVar()

tk.Checkbutton(
    janela,
    text="Li e aceito as regras",
    variable=regras
).grid(row=5, column=0, columnspan=2, pady=5)

frame_botoes = tk.Frame(janela)
frame_botoes.grid(row=6, column=0, columnspan=2, pady=10)

tk.Button(frame_botoes, text="Cadastrar", command=cadastrar).pack(side="left", padx=5)

tk.Button(frame_botoes, text="Limpar", command=limpar).pack(side="left", padx=5)

tk.Button(frame_botoes, text="Sair", command=sair).pack(side="left", padx=5)

tk.Label(janela, text="Alunos cadastrados:").grid(row=7, column=0, columnspan=2, pady=5)

alunos = tk.Listbox(janela, width=40, height=5)
alunos.grid(row=8, column=0, columnspan=2, padx=5, pady=5)

tk.Button(janela, text="Remover selecionado", command=remover).grid(row=9, column=0, columnspan=2, pady=5)

janela.mainloop()
