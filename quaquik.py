import tkinter as tk
from tkinter import PhotoImage
from PIL import Image, ImageTk
import os
import random

ARQUIVO_RANKING = "ranking.txt"

def carregar_ranking():
    if not os.path.exists(ARQUIVO_RANKING):
        return []
    with open(ARQUIVO_RANKING, "r") as f:
        linhas = f.readlines()
    ranking = []
    for linha in linhas:
        partes = linha.strip().split("|")
        if len(partes) == 2:
            ranking.append((partes[0], int(partes[1])))
    return sorted(ranking, key=lambda x: x[1], reverse=True)[:10]

def salvar_ranking(nome, pontos):
    ranking = carregar_ranking()
    ranking.append((nome, pontos))
    ranking = sorted(ranking, key=lambda x: x[1], reverse=True)[:10]
    with open(ARQUIVO_RANKING, "w") as f:
        for nome, pontos in ranking:
            f.write(f"{nome}|{pontos}\n")

def cor_aleatoria():
    return random.choice(["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7", "#DDA0DD", "#98D8C8"])

janela = tk.Tk()
janela.attributes('-fullscreen', True)
janela.title("*QUIZ*")

perguntas = [
    ("Qual apresentador brasileiro é conhecido por dizer 'Ma oeee'?", "silvio santos"),
    ("O Brasil fica na América do Sul?", True),
    ("2 + 2 é igual a 4?", True),
    ("O sol é uma estrela?", True),
    ("A água ferve a 100°C?", True),
    ("O Brasil ganhou 5 títulos de Copa do Mundo?", False)
]

i, acertos = [0], [0]
cor_fundo = ["#1a1a2e"]

img = Image.open("wp15405240.jpg")
img = img.resize((janela.winfo_screenwidth(), janela.winfo_screenheight()))
img = ImageTk.PhotoImage(img)
fundo = tk.Label(janela, image=img)
fundo.place(x=0, y=0, relwidth=1, relheight=1)

def limpar_tela():
    for widget in janela.winfo_children():
        if widget != fundo:
            widget.pack_forget()
            widget.place_forget()

def anim_titulo(label, texto, pos=0):
    if pos < len(texto):
        label.config(text=texto[:pos+1])
        janela.after(50, lambda: anim_titulo(label, texto, pos+1))

def mostrar_menu():
    limpar_tela()
    cor = cor_aleatoria()
    
    titulo = tk.Label(janela, text="", font=("impact", 80), bg="#1a1a2e", fg=cor)
    titulo.pack(pady=60)
    anim_titulo(titulo, "*QUIZ*")
    
    btn1 = tk.Button(janela, text="🎮 JOGAR", font=("arial", 25, "bold"), bg=cor, fg="white", bd=0, padx=40, pady=15, command=iniciar_jogo)
    btn1.pack(pady=15)
    
    btn2 = tk.Button(janela, text="🏆 RANKING", font=("arial", 25, "bold"), bg=cor, fg="white", bd=0, padx=40, pady=15, command=mostrar_ranking)
    btn2.pack(pady=15)
    
    btn3 = tk.Button(janela, text="❌ SAIR", font=("arial", 25, "bold"), bg="#e74c3c", fg="white", bd=0, padx=40, pady=15, command=janela.quit)
    btn3.pack(pady=15)

def mostrar_ranking():
    limpar_tela()
    ranking = carregar_ranking()
    
    cores = ["#FFD700", "#C0C0C0", "#CD7F32", "#4ECDC4", "#4ECDC4"]
    
    titulo = tk.Label(janela, text="🏆 RANKING", font=("impact", 50), bg="#1a1a2e", fg="#FFD700")
    titulo.pack(pady=40)
    
    if not ranking:
        tk.Label(janela, text="Nenhum jogador ainda!", font=("arial", 25), bg="#1a1a2e", fg="white").pack(pady=30)
    else:
        frame = tk.Frame(janela, bg="#1a1a2e")
        frame.pack(pady=20)
        for idx, (nome, pontos) in enumerate(ranking):
            cor = cores[idx] if idx < 3 else "#4ECDC4"
            tk.Label(frame, text=f"{idx+1}. {nome}", font=("arial", 22), bg="#1a1a2e", fg="white").pack()
            tk.Label(frame, text=f"   {pontos} acertos", font=("arial", 18, "bold"), bg="#1a1a2e", fg=cor).pack(pady=(0,15))
    
    btn = tk.Button(janela, text="🏠 VOLTAR", font=("arial", 20, "bold"), bg="#4ECDC4", fg="white", bd=0, padx=30, pady=10, command=mostrar_menu)
    btn.pack(pady=30)

def iniciar_jogo():
    i[0] = 0
    acertos[0] = 0
    cor_fundo[0] = cor_aleatoria()
    limpar_tela()
    
    frame_perg = tk.Frame(janela, bg=cor_fundo[0])
    frame_perg.pack(fill="both", expand=True)
    
    num_perg = tk.Label(frame_perg, text="1/6", font=("arial", 18), bg=cor_fundo[0], fg="white")
    num_perg.pack(pady=10)
    
    btn_voltar = tk.Button(frame_perg, text="⬅️", font=("arial", 20), bg="#e74c3c", fg="white", command=mostrar_menu)
    btn_voltar.place(x=20, y=20)
    
    lbl = tk.Label(frame_perg, text="", font=("arial", 35, "bold"), bg=cor_fundo[0], fg="white", wraplength=800)
    lbl.pack(pady=30)
    
    resposta_lbl = tk.Label(frame_perg, text="", font=("arial", 30, "bold"), bg=cor_fundo[0])
    resposta_lbl.pack(pady=20)
    
    entrada = tk.Entry(frame_perg, font=("arial", 25), justify="center")
    btn_enviar = tk.Button(frame_perg, text="ENVIAR", font=("arial", 18, "bold"), bg="#2ecc71", fg="white", bd=0, padx=30)
    
    btn_sim = tk.Button(frame_perg, text="✅ SIM", font=("arial", 25, "bold"), bg="#2ecc71", fg="white", bd=0, padx=30)
    btn_nao = tk.Button(frame_perg, text="❌ NÃO", font=("arial", 25, "bold"), bg="#e74c3c", fg="white", bd=0, padx=30)
    
    entrada.pack(pady=15)
    btn_enviar.pack(pady=10)
    
    def verificar_texto():
        resp = entrada.get().strip().lower()
        if resp == perguntas[0][1]:
            acertos[0] += 1
            resposta_lbl.config(text="✅ ACERTOU!", fg="#2ecc71")
        else:
            resposta_lbl.config(text=f"❌ ERROU!\nResposta: {perguntas[0][1].title()}", fg="#e74c3c")
            i[0] = 0
            janela.after(1500, lambda: proxima(num_perg, lbl, resposta_lbl, entrada, btn_enviar, btn_sim, btn_nao))
            return
        i[0] += 1
        janela.after(1500, lambda: proxima(num_perg, lbl, resposta_lbl, entrada, btn_enviar, btn_sim, btn_nao))
    
    def prox(resposta_usuario):
        if i[0] >= len(perguntas):
            return
        p, r = perguntas[i[0]]
        if resposta_usuario == r:
            acertos[0] += 1
            resposta_lbl.config(text="✅ ACERTOU!", fg="#2ecc71")
        else:
            resposta_lbl.config(text="❌ ERROU!", fg="#e74c3c")
            i[0] = 0
            janela.after(1000, lambda: proxima(num_perg, lbl, resposta_lbl, entrada, btn_enviar, btn_sim, btn_nao))
            return
        i[0] += 1
        janela.after(800, lambda: proxima(num_perg, lbl, resposta_lbl, entrada, btn_enviar, btn_sim, btn_nao))
    
    def proxima(num_perg, lbl, resposta_lbl, entrada, btn_enviar, btn_sim, btn_nao):
        entrada.delete(0, "end")
        resposta_lbl.config(text="")
        num_perg.config(text=f"{i[0]+1}/{len(perguntas)}")
        
        if i[0] < len(perguntas):
            lbl.config(text=perguntas[i[0]][0])
            if isinstance(perguntas[i[0]][1], str):
                entrada.pack(pady=15)
                btn_enviar.pack(pady=10)
                btn_sim.pack_forget()
                btn_nao.pack_forget()
            else:
                entrada.pack_forget()
                btn_enviar.pack_forget()
                btn_sim.pack(side="left", padx=30)
                btn_nao.pack(side="right", padx=30)
        else:
            btn_sim.pack_forget()
            btn_nao.pack_forget()
            entrada.pack_forget()
            btn_enviar.pack_forget()
            
            lbl.config(text=f"FIM! 🎉\n\nAcertos: {acertos[0]}/{len(perguntas)}")
            rank = acertos[0]
            if rank == 6:
                msg = "🏆 S GRANDMASTER!"
                cor = "#FFD700"
            elif rank >= 4:
                msg = "⭐⭐⭐ MESTRE!"
                cor = "#FF6B6B"
            elif rank >= 3:
                msg = "⭐⭐ INTERMEDIÁRIO!"
                cor = "#4ECDC4"
            elif rank >= 1:
                msg = "⭐ INICIANTE!"
                cor = "#45B7D1"
            else:
                msg = "😢 NOVICE!"
                cor = "#95a5a6"
            
            resposta_lbl.config(text=msg, fg=cor)
            
            entrada_nome = tk.Entry(frame_perg, font=("arial", 20), justify="center")
            entrada_nome.pack(pady=15)
            btn_salvar = tk.Button(frame_perg, text="💾 SALVAR", font=("arial", 18, "bold"), bg="#f39c12", fg="white", bd=0, padx=30)
            btn_salvar.pack(pady=10)
            
            def salvar_pontuacao():
                nome = entrada_nome.get().strip() or "Anônimo"
                salvar_ranking(nome, acertos[0])
                entrada_nome.pack_forget()
                btn_salvar.pack_forget()
                btn_menu.pack(pady=20)
            
            btn_menu = tk.Button(frame_perg, text="🏠 MENU", font=("arial", 18, "bold"), bg="#9b59b6", fg="white", bd=0, padx=30, command=mostrar_menu)
            
            btn_enviar.config(command=verificar_texto)
            btn_sim.config(command=lambda: prox(True))
            btn_nao.config(command=lambda: prox(False))
            btn_salvar.config(command=salvar_pontuacao)
    
    btn_enviar.config(command=verificar_texto)
    btn_sim.config(command=lambda: prox(True))
    btn_nao.config(command=lambda: prox(False))
    
    entrada.pack(pady=15)
    btn_enviar.pack(pady=10)
    btn_sim.pack_forget()
    btn_nao.pack_forget()
    lbl.config(text=perguntas[0][0])

mostrar_menu()
janela.mainloop()