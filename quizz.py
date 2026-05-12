import tkinter as tk

def func_pergunta1(resposta):
    if resposta == True:
        resultado.config(text="vc acertou")
    if resposta == False:
         resultado.config(text="vc errou newba")

janela = tk.Tk()
janela.geometry("300x200")

janela.title("Quiz")

pergunta1 = tk.Label(janela, text="O sol é azul?", font="Arial, 20")
pergunta1.pack()

frame = tk.Frame(janela)
frame.pack()

botao1 = tk.Button(frame, text="Sim", font="Arial, 20", command=lambda: func_pergunta1(True))
botao1.pack(side="left", )

botao2 = tk.Button(frame, text="Nao", font="Arial, 20", command=lambda: func_pergunta1(False))
botao2.pack(side="left")

resultado = tk.Label(janela, font="Arial, 20")
resultado.pack()

def func_pergunta2(resposta):
    if resposta == True:
        resultado2.config(text="vc acertou")
    if resposta == False:
         resultado2.config(text="vc errou newba")

pergunta1 = tk.Label(janela, text="20+20+20+7 =67", font="Arial, 20")
pergunta1.pack()

frame2 = tk.Frame(janela)
frame2.pack()

botao3 = tk.Button(frame2, text="Sim", font="Arial, 20", command=lambda: func_pergunta2(True))
botao3.pack(side="left", )

botao4 = tk.Button(frame2, text="Nao", font="Arial, 20", command=lambda: func_pergunta2(False))
botao4.pack(side="left")

resultado2 = tk.Label(janela, font="Arial, 20")
resultado2.pack()


janela.mainloop()