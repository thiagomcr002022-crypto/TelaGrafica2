import tkinter as tk
from tkinter import messagebox


def mudarParaPreto():

    janela.configure(bg="#02021a")

def mudarParaBranco():

    janela.configure(bg='#bfbddb')
                     
def janelaDeEscolha():
    novajanela = tk.Tk()
    novajanela.title('responda')
    novajanela.geometry('150x225')

    tk.Label(novajanela, text='qual modo e melhor').pack(pady=10)
    tk.Button (novajanela, text='noturno' ,command=mudarParaPreto).pack(pady=10)
    tk.Button (novajanela, text='diurno' ,command=mudarParaBranco).pack(pady=10)

janela = tk.Tk()
janela.title('janela principal')
janela.geometry('200x300')


tk.Button (janela, text='responda a pergunta' ,command=janelaDeEscolha).pack(pady=10)




janela.mainloop()