# Utilizei IA para criar este código com a parte gráfica.

import tkinter as tk
from tkinter import messagebox
from validate_docbr import CPF

def verificar_cpf():
    validador = CPF()
    documento = entrada.get() # Pega o que o usuário digitou
    
    if validador.validate(documento):
        messagebox.showinfo("Resultado", "CPF válido!")
    else:
        messagebox.showerror("Resultado", "CPF inválido!")

# 1. Configuração da Janela Principal
janela = tk.Tk()
janela.title("Validador de CPF")
janela.geometry("300x150")

# 2. Elementos da Interface
label_instrucao = tk.Label(janela, text="Digite o CPF:")
label_instrucao.pack(pady=10)

entrada = tk.Entry(janela)
entrada.pack(pady=5)

botao = tk.Button(janela, text="Validar", command=verificar_cpf)
botao.pack(pady=10)

# 3. Iniciar o Aplicativo
janela.mainloop()