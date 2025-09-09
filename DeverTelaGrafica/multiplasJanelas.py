import tkinter as tk

def abrir_janela():
    nova_janela = tk.Toplevel(janela)
    nova_janela.title('Segunda Janela')

    nova_janela.geometry('200x150')
    tk.Label(nova_janela, text='Está é outra janela').pack(pady=20)
    tk.Button(nova_janela, text='Fechar', command=nova_janela.destroy).pack(pady=10)


janela = tk.Tk()
janela.title('Janela Principal')
janela.geometry('300x200')

tk.Button(janela, text='Abrir outra janela', command=abrir_janela).pack(pady=50)

janela.mainloop()

