import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime, timedelta
import re

ctk.set_appearance_mode("light")

COR_VERMELHO = "#AD2003"
COR_VERDE = "#2E7D32"
COR_VERDE_CLARO = "#E0E6AE"
COR_VERDE_MEDIO = "#BDD3B6"
COR_MARROM = "#836868"
COR_VERMELHO_ESC = "#5F0609"
COR_BRANCO = "#FFFFFF"

def validar_hora(h):
    return re.match(r"^\d{2}:\d{2}$", h)

def to_time(h):
    return datetime.strptime(h, "%H:%M")

class Card(ctk.CTkFrame):
    def __init__(self, master, titulo):
        super().__init__(master,
                         fg_color=COR_VERDE_MEDIO,
                         border_width=2,
                         border_color=COR_MARROM,
                         corner_radius=12)

        self.pack(fill="x", pady=10)

        self.inner = ctk.CTkFrame(self, fg_color="transparent")
        self.inner.pack(fill="both", expand=True, padx=15, pady=10)

        ctk.CTkLabel(self.inner, text=titulo,
                     font=("Arial", 16, "bold")).pack(anchor="w", pady=(0,10))

class RelogioCard(ctk.CTkFrame):
    def __init__(self, master, titulo, cor):
        super().__init__(master,
                         fg_color=COR_BRANCO,
                         corner_radius=15,
                         border_width=2,
                         border_color=cor,
                         height=130)

        self.grid_propagate(False)

        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(expand=True, fill="both", padx=10, pady=10)

        ctk.CTkLabel(container, text=titulo,
                     font=("Arial", 13),
                     text_color=COR_MARROM).pack(anchor="w")

        self.valor = ctk.CTkLabel(container,
                                 text="00:00:00",
                                 font=("Arial", 22, "bold"),
                                 text_color=cor)
        self.valor.pack(expand=True)

    def atualizar(self, valor, cor=None):
        if cor:
            self.configure(border_color=cor)
            self.valor.configure(text_color=cor)
        self.valor.configure(text=valor)

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Calculadora de Horas")
        self.geometry("1000x720")
        self.configure(fg_color=COR_VERDE_CLARO)

        self.criar_header()
        self.criar_conteudo()
        self.criar_footer()

    def criar_header(self):
        frame = ctk.CTkFrame(self, fg_color=COR_VERMELHO_ESC, height=80)
        frame.pack(fill="x")

        ctk.CTkLabel(frame, text="⏱ Calculadora de Horas",
                     font=("Arial", 22, "bold"),
                     text_color=COR_BRANCO).pack(pady=(10,0))

        ctk.CTkLabel(frame, text="Controle de Jornada do Funcionário",
                     text_color=COR_BRANCO).pack()

    def criar_conteudo(self):
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True, padx=20, pady=10)

        self.criar_identificacao()
        self.criar_jornada()
        self.criar_config()
        self.criar_botoes()
        self.criar_resultado()

    def criar_identificacao(self):
        card = Card(self.container, "👤 Identificação")
        self.entry_nome = ctk.CTkEntry(card.inner, placeholder_text="Nome")
        self.entry_nome.pack(fill="x")

    def criar_jornada(self):
        card = Card(self.container, "⏰ Jornada")

        grid = ctk.CTkFrame(card.inner, fg_color="transparent")
        grid.pack(fill="x")

        labels = ["Entrada", "Saída Almoço", "Retorno", "Saída"]
        self.entries = []

        for i, txt in enumerate(labels):
            col = i % 2
            row = (i // 2) * 2

            ctk.CTkLabel(grid, text=txt).grid(row=row, column=col, padx=10, sticky="w")

            e = ctk.CTkEntry(grid, placeholder_text="HH:MM")
            e.grid(row=row+1, column=col, padx=10, pady=5, sticky="ew")

            self.entries.append(e)

        grid.grid_columnconfigure((0,1), weight=1)

    def criar_config(self):
        card = Card(self.container, "⚙️ Configurações")

        grid = ctk.CTkFrame(card.inner, fg_color="transparent")
        grid.pack(fill="x")

        self.entry_jornada = ctk.CTkEntry(grid, placeholder_text="08:00")
        self.entry_atraso = ctk.CTkEntry(grid, placeholder_text="00:00")

        ctk.CTkLabel(grid, text="Jornada").grid(row=0, column=0, padx=10, sticky="w")
        self.entry_jornada.grid(row=1, column=0, padx=10, pady=5, sticky="ew")

        ctk.CTkLabel(grid, text="Atraso").grid(row=0, column=1, padx=10, sticky="w")
        self.entry_atraso.grid(row=1, column=1, padx=10, pady=5, sticky="ew")

       
        ctk.CTkLabel(grid, text="Intervalo mín (min)").grid(row=0, column=2, padx=10, sticky="w")

        self.valor_intervalo = ctk.CTkLabel(grid, text="60 min", font=("Arial", 12, "bold"))
        self.valor_intervalo.grid(row=1, column=2, sticky="n")

        self.slider_intervalo = ctk.CTkSlider(
            grid,
            from_=0,
            to=120,
            number_of_steps=6,
            command=self.atualizar_slider,
            progress_color=COR_VERMELHO_ESC,
            button_color=COR_VERMELHO_ESC,
            button_hover_color=COR_VERMELHO
        )
        self.slider_intervalo.set(60)
        self.slider_intervalo.grid(row=2, column=2, padx=10, pady=5, sticky="ew")

        grid.grid_columnconfigure((0,1,2), weight=1)

    def atualizar_slider(self, valor):
        self.valor_intervalo.configure(text=f"{int(valor)} min")

    def criar_botoes(self):
        frame = ctk.CTkFrame(self.container, fg_color="transparent")
        frame.pack(pady=15)

        ctk.CTkButton(frame, text="Calcular",
                      width=150, height=45,
                      fg_color=COR_VERMELHO,
                      command=self.calcular).grid(row=0, column=0, padx=10)

        ctk.CTkButton(frame, text="Limpar",
                      width=150, height=45,
                      fg_color=COR_MARROM,
                      command=self.limpar).grid(row=0, column=1, padx=10)

    def criar_resultado(self):
        card = Card(self.container, "📊 Resultado")

        grid = ctk.CTkFrame(card.inner, fg_color="transparent")
        grid.pack(fill="x")

        self.card_nome = RelogioCard(grid, "Funcionário", COR_MARROM)
        self.card_horas = RelogioCard(grid, "Horas Trabalhadas", COR_VERMELHO)
        self.card_saldo = RelogioCard(grid, "Saldo", COR_VERMELHO_ESC)
        self.card_almoco = RelogioCard(grid, "Intervalo Almoço", COR_VERDE)

        self.card_nome.grid(row=0, column=0, padx=8, sticky="ew")
        self.card_horas.grid(row=0, column=1, padx=8, sticky="ew")
        self.card_saldo.grid(row=0, column=2, padx=8, sticky="ew")
        self.card_almoco.grid(row=0, column=3, padx=8, sticky="ew")

        grid.grid_columnconfigure((0,1,2,3), weight=1)

    def calcular(self):
        try:
            nome = self.entry_nome.get()

            entrada, almoco_s, almoco_r, saida = [to_time(e.get()) for e in self.entries]
            jornada = to_time(self.entry_jornada.get())

            intervalo_min = int(self.slider_intervalo.get())
            intervalo_real = almoco_r - almoco_s

            cor_intervalo = COR_VERDE if intervalo_real >= timedelta(minutes=intervalo_min) else COR_VERMELHO

            total = (almoco_s - entrada) + (saida - almoco_r)
            jornada_td = timedelta(hours=jornada.hour, minutes=jornada.minute)

            saldo = total - jornada_td

            self.card_nome.atualizar(nome)
            self.card_horas.atualizar(str(total))
            self.card_saldo.atualizar(str(saldo))
            self.card_almoco.atualizar(str(intervalo_real), cor_intervalo)

        except:
            messagebox.showerror("Erro", "Preencha corretamente (HH:MM)")

    def limpar(self):
        self.entry_nome.delete(0, "end")

        for e in self.entries:
            e.delete(0, "end")

        self.entry_jornada.delete(0, "end")
        self.entry_atraso.delete(0, "end")

        self.slider_intervalo.set(60)
        self.valor_intervalo.configure(text="60 min")

        self.card_nome.atualizar("--")
        self.card_horas.atualizar("00:00:00")
        self.card_saldo.atualizar("00:00:00")
        self.card_almoco.atualizar("00:00:00", COR_VERDE)

    def criar_footer(self):
        frame = ctk.CTkFrame(self, fg_color=COR_VERMELHO_ESC, height=30)
        frame.pack(fill="x")

        ctk.CTkLabel(frame,
                     text="Sistema RH • Dashboard Profissional",
                     text_color=COR_BRANCO).pack()


if __name__ == "__main__":
    app = App()
    app.mainloop()

    