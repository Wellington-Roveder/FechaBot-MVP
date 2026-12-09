import os
import re
import tkinter as tk
from datetime import datetime
from reader.excel_reader import ExcelReader
from tkinter import filedialog as fd
from tkinter import messagebox
from tkinter import ttk


class APP:

    def __init__(self):
        self.dados = None
        self.excel_reader = ExcelReader()

        self.janela = tk.Tk()
        self.janela.title("FechaBot | Soma Frango")
        self.janela.geometry("760x700")
        self.janela.minsize(680, 640)
        self.janela.configure(bg="#f3f6f4")

        self._configurar_estilos()

        conteudo = ttk.Frame(self.janela, style="Page.TFrame", padding=(36, 28))
        conteudo.pack(fill="both", expand=True)
        conteudo.columnconfigure(0, weight=1)

        cabecalho = ttk.Frame(conteudo, style="Header.TFrame", padding=(28, 24))
        cabecalho.grid(row=0, column=0, sticky="ew")
        ttk.Label(cabecalho, text="SOMA FRANGO", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            cabecalho,
            text="Fechamento diário de vendas",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(5, 0))

        formulario = ttk.Frame(conteudo, style="Card.TFrame", padding=28)
        formulario.grid(row=1, column=0, sticky="ew", pady=(20, 0))
        formulario.columnconfigure(0, weight=1)

        ttk.Label(formulario, text="INFORMAÇÕES DO FECHAMENTO", style="Section.TLabel").grid(
            row=0, column=0, sticky="w", pady=(0, 20)
        )

        ttk.Label(formulario, text="Data", style="Field.TLabel").grid(
            row=1, column=0, sticky="w"
        )
        self.data_entry = ttk.Entry(formulario, font=("TkDefaultFont", 11))
        self.data_entry.grid(row=2, column=0, sticky="ew", pady=(6, 16))
        ttk.Label(formulario, text="Formato: dd/mm", style="Hint.TLabel").grid(
            row=3, column=0, sticky="w", pady=(-12, 16)
        )

        ttk.Label(formulario, text="Janta", style="Field.TLabel").grid(
            row=4, column=0, sticky="w"
        )
        self.janta_entry = ttk.Entry(formulario, font=("TkDefaultFont", 11))
        self.janta_entry.grid(row=5, column=0, sticky="ew", pady=(6, 4))
        ttk.Label(
            formulario,
            text="Opcional - Ex.: pollo:3, mix:4",
            style="Hint.TLabel",
        ).grid(row=6, column=0, sticky="w", pady=(0, 16))

        ttk.Label(formulario, text="Cortesia", style="Field.TLabel").grid(
            row=7, column=0, sticky="w"
        )
        self.cortesia_entry = ttk.Entry(formulario, font=("TkDefaultFont", 11))
        self.cortesia_entry.grid(row=8, column=0, sticky="ew", pady=(6, 4))
        ttk.Label(
            formulario,
            text="Opcional - Use o formato nome:quantidade",
            style="Hint.TLabel",
        ).grid(row=9, column=0, sticky="w", pady=(0, 20))

        acoes_arquivo = ttk.Frame(formulario, style="Card.TFrame")
        acoes_arquivo.grid(row=10, column=0, sticky="ew")
        acoes_arquivo.columnconfigure(1, weight=1)
        ttk.Button(
            acoes_arquivo,
            text="Selecionar planilha",
            command=self.ler_arquivo,
            style="Secondary.TButton",
        ).grid(row=0, column=0, sticky="w")
        self.status_arquivo = tk.StringVar(value="Nenhuma planilha selecionada")
        ttk.Label(
            acoes_arquivo,
            textvariable=self.status_arquivo,
            style="Status.TLabel",
            wraplength=360,
        ).grid(row=0, column=1, sticky="w", padx=(14, 0))

        ttk.Button(
            formulario,
            text="Gerar e copiar mensagem",
            command=self.inserir_consumo,
            style="Primary.TButton",
        ).grid(row=11, column=0, sticky="ew", ipady=5, pady=(24, 0))

        ttk.Label(
            conteudo,
            text=(
                "A mensagem será copiada para a área de transferência, "
                "pronta para colar no WhatsApp."
            ),
            style="Footer.TLabel",
            wraplength=660,
            justify="center",
        ).grid(row=2, column=0, sticky="ew", pady=(18, 0))

        self.janela.mainloop()

    def _configurar_estilos(self):
        estilo = ttk.Style(self.janela)
        if "clam" in estilo.theme_names():
            estilo.theme_use("clam")

        estilo.configure("Page.TFrame", background="#f3f6f4")
        estilo.configure("Header.TFrame", background="#173f35")
        estilo.configure("Card.TFrame", background="#ffffff")
        estilo.configure(
            "Title.TLabel",
            background="#173f35",
            foreground="#ffffff",
            font=("TkDefaultFont", 22, "bold"),
        )
        estilo.configure(
            "Subtitle.TLabel",
            background="#173f35",
            foreground="#d2e3dc",
            font=("TkDefaultFont", 11),
        )
        estilo.configure(
            "Section.TLabel",
            background="#ffffff",
            foreground="#173f35",
            font=("TkDefaultFont", 10, "bold"),
        )
        estilo.configure(
            "Field.TLabel",
            background="#ffffff",
            foreground="#263832",
            font=("TkDefaultFont", 10, "bold"),
        )
        estilo.configure(
            "Hint.TLabel",
            background="#ffffff",
            foreground="#718078",
            font=("TkDefaultFont", 9),
        )
        estilo.configure(
            "Status.TLabel",
            background="#ffffff",
            foreground="#53665d",
            font=("TkDefaultFont", 9),
        )
        estilo.configure(
            "Footer.TLabel",
            background="#f3f6f4",
            foreground="#718078",
            font=("TkDefaultFont", 9),
        )
        estilo.configure(
            "TEntry",
            padding=(10, 9),
            fieldbackground="#fbfcfb",
            bordercolor="#d8e1dc",
            lightcolor="#d8e1dc",
            darkcolor="#d8e1dc",
        )
        estilo.configure(
            "Secondary.TButton",
            padding=(16, 10),
            background="#e8f0ec",
            foreground="#173f35",
            font=("TkDefaultFont", 10, "bold"),
            borderwidth=0,
        )
        estilo.map(
            "Secondary.TButton",
            background=[("active", "#dce9e2"), ("pressed", "#d0e0d7")],
        )
        estilo.configure(
            "Primary.TButton",
            padding=(16, 12),
            background="#24745a",
            foreground="#ffffff",
            font=("TkDefaultFont", 11, "bold"),
            borderwidth=0,
        )
        estilo.map(
            "Primary.TButton",
            background=[("active", "#1e624c"), ("pressed", "#194f3e")],
            foreground=[("disabled", "#d2e3dc")],
        )

    def ler_arquivo(self):
        path = fd.askopenfilename()
        if not path:
            return

        arquivo = self.excel_reader.ler_arquivo(path)
        if arquivo is None:
            messagebox.showerror("Erro", "Não foi possível ler o arquivo.\nVerifique se o arquivo é um .xlsx válido.")
            return

        self.dados = self.excel_reader.processar_dados(arquivo)
        if self.dados is None:
            messagebox.showerror("Erro", "Coluna não encontrada na planilha.\nVerifique se a planilha está no formato correto.")
            return

        self.status_arquivo.set(f"Planilha carregada: {os.path.basename(path)}")
        messagebox.showinfo("Arquivo carregado", "Planilha lida com sucesso!")
   

    def validar_data(self, data):
        if not re.fullmatch(r"\d{2}/\d{2}", data):
            return False

        try:
            datetime.strptime(f"{data}/2000", "%d/%m/%Y")
        except ValueError:
            return False
        return True

    def validar_itens(self, texto):
        if not texto.strip():
            return True, ""

        for item in texto.split(","):
            item = item.strip()
            if not item:
                continue
            if not re.match(r"^[0-9/ a-zA-ZçÇ]+:\d+$", item):
                return False, f"Item inválido: '{item}'\nUse o formato: nome:quantidade"

        return True, ""

  

    def formatar_itens(self, texto):
        if not texto.strip():
            return ""

        resultado = []
        for item in texto.split(","):
            item = item.strip()
            if ":" in item:
                k, v = item.split(":", 1)
                resultado.append(f"{k.strip().capitalize()}: {v.strip()}")

        return "\n".join(resultado)



    def inserir_consumo(self):
        if not self.dados:
            messagebox.showerror("Erro", "Carregue o arquivo primeiro!")
            return

        janta_raw = self.janta_entry.get()
        cortesia_raw = self.cortesia_entry.get()

        ok, erro = self.validar_itens(janta_raw)
        if not ok:
            messagebox.showerror("Erro na Janta", erro)
            return

        ok, erro = self.validar_itens(cortesia_raw)
        if not ok:
            messagebox.showerror("Erro na Cortesia", erro)
            return

        data = self.data_entry.get()
        if not self.validar_data(data):
            messagebox.showerror("Erro", "Data inválida. Use o formato dd/mm")
            return

        janta = self.formatar_itens(janta_raw)
        cortesia = self.formatar_itens(cortesia_raw)

        dados = self.dados.copy()
        dados.update({"janta": janta, "cortesia": cortesia})
        dados = {k: int(v) if isinstance(v, float) else v for k, v in dados.items()}

        mensagem = f"""data {data}
*INTEIRA*
Fit: {dados['inteira_fit']}
Pollo: {dados['inteira_pollo']}
Sobrecoxa: {dados['inteira_sobrecoxa']}
Mix: {dados['mix']}
Asa: {dados['asa']}

*MEIA*
1/2 Pollo: {dados['meia_pollo']}
1/2 fit: {dados['meia_fit']}
1/2 sobrecoxa: {dados['meia_sobrecoxa']}

*JANTA*
{dados['janta']}

*CORTESIA*
{dados['cortesia']}
"""
        try:
            self.janela.clipboard_clear()
            self.janela.clipboard_append(mensagem)
            self.janela.update()
            messagebox.showinfo("Sucesso!", "Relatório gerado e COPIADO!\nAgora é só dar Ctrl+V no WhatsApp.")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao copiar: {e}")