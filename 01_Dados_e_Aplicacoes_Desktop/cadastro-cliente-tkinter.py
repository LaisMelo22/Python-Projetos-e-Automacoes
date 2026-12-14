import csv
import json
import re
import socket
import sqlite3
import unicodedata
import urllib.error
import urllib.request
from tkinter import *
from tkinter import filedialog
from tkinter import messagebox
from tkinter import ttk

janela = Tk()

class Aplicacao():
    def __init__(self):
        self.janela = janela
        self.montar_tabelas()
        self.tela()
        self.configurar_estilos()
        self.frames()
        self.widgets_frame1()
        self.widgets_frame2()
        self.carregar_dados_tabela()

        self.entry_nome.bind("<Return>", lambda e: self.entry_email.focus())
        self.entry_email.bind("<Return>", lambda e: self.entry_telefone.focus())
        self.entry_telefone.bind("<Return>", lambda e: self.entry_cidade.focus())
        self.entry_cidade.bind("<Return>", lambda e: self.cadastrar_cliente())

        self.entry_telefone.bind("<KeyRelease>", self.formatar_telefone)

        self.janela.bind("<Escape>", lambda e: self.limpar_campos())

        self.janela.mainloop()

    # Banco de dados SQLite
    def conecta_bd(self):
        self.conn = sqlite3.connect("clientes.db")
        self.cursor = self.conn.cursor()

    def desconecta_bd(self):
        self.conn.close()

    def montar_tabelas(self):
        self.conecta_bd()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL,
                telefone TEXT NOT NULL,
                cidade TEXT NOT NULL
            );
        """)
        self.conn.commit()
        self.desconecta_bd()

    def carregar_dados_tabela(self):
        self.limpar_tabela_visual()
        self.conecta_bd()
        lista = self.cursor.execute("""
            SELECT id, nome, email, telefone, cidade FROM clientes ORDER BY nome ASC;
        """)
        for idx, item in enumerate(lista):
            tag = "par" if idx % 2 == 0 else "impar"
            self.lista_clientes.insert("", "end", values=item, tags=(tag,))
        self.desconecta_bd()

    # Configuração de cores e estilos
    def configurar_estilos(self):
        self.cor_fundo = "#F1F5F9"
        self.cor_card = "#FFFFFF"
        self.cor_borda = "#CBD5E1"
        self.cor_texto = "#1E293B"
        self.cor_primaria = "#1E3A8A"
        self.cor_primaria_hv = "#1D4ED8"
        self.cor_secundaria = "#475569"
        self.cor_sucesso = "#15803D"
        self.cor_alerta = "#D97706"
        self.cor_perigo = "#DC2626"

        style = ttk.Style()
        style.theme_use("clam")

        # Estilos do cabeçalho e linhas da tabela
        style.configure(
            "Treeview",
            background="#FFFFFF",
            foreground=self.cor_texto,
            rowheight=28,
            fieldbackground="#FFFFFF",
            bordercolor=self.cor_borda,
            borderwidth=0,
            font=("Segoe UI", 9)
        )
        style.configure(
            "Treeview.Heading",
            background=self.cor_primaria,
            foreground="#FFFFFF",
            relief="flat",
            font=("Segoe UI", 9, "bold")
        )
        style.map(
            "Treeview.Heading",
            background=[("active", self.cor_primaria_hv)]
        )
        style.map(
            "Treeview",
            background=[("selected", "#DBEAFE")],
            foreground=[("selected", "#1E3A8A")]
        )

    # Estrutura da janela e frames
    def tela(self):
        self.janela.title("Sistema de Cadastro de Clientes")
        self.janela.configure(background="#F1F5F9")
        self.janela.geometry('800x600')
        self.janela.resizable(True, True)

    def frames(self):
        self.frame_1 = Frame(
            self.janela,
            bd=0,
            bg=self.cor_card,
            highlightbackground=self.cor_borda,
            highlightthickness=1
        )
        self.frame_1.place(relx=0.02, rely=0.02, relheight=0.44, relwidth=0.96)

        self.frame_2 = Frame(
            self.janela,
            bd=0,
            bg=self.cor_card,
            highlightbackground=self.cor_borda,
            highlightthickness=1
        )
        self.frame_2.place(relx=0.02, rely=0.48, relheight=0.48, relwidth=0.96)

    # Campos e botões do formulário
    def criar_entry_estilizado(self, parent, width):
        return Entry(
            parent,
            width=width,
            font=("Segoe UI", 10),
            bg="#F8FAFC",
            fg=self.cor_texto,
            relief="flat",
            highlightbackground=self.cor_borda,
            highlightcolor=self.cor_primaria,
            highlightthickness=1
        )

    def widgets_frame1(self):
        fonte_label = ("Segoe UI", 10, "bold")
        fonte_botao = ("Segoe UI", 9, "bold")

        Label(self.frame_1, text="Nome:", bg=self.cor_card, fg=self.cor_texto, font=fonte_label).place(x=20, y=22)
        self.entry_nome = self.criar_entry_estilizado(self.frame_1, width=42)
        self.entry_nome.place(x=105, y=22, height=26)

        Label(self.frame_1, text="E-mail:", bg=self.cor_card, fg=self.cor_texto, font=fonte_label).place(x=20, y=64)
        self.entry_email = self.criar_entry_estilizado(self.frame_1, width=42)
        self.entry_email.place(x=105, y=64, height=26)

        Label(self.frame_1, text="Telefone:", bg=self.cor_card, fg=self.cor_texto, font=fonte_label).place(x=20, y=106)
        self.entry_telefone = self.criar_entry_estilizado(self.frame_1, width=20)
        self.entry_telefone.place(x=105, y=106, height=26)

        self.lbl_aviso_tel = Label(self.frame_1, text="", bg=self.cor_card, fg=self.cor_perigo, font=("Segoe UI", 9, "bold"))
        self.lbl_aviso_tel.place(x=265, y=108)

        Label(self.frame_1, text="Cidade:", bg=self.cor_card, fg=self.cor_texto, font=fonte_label).place(x=20, y=148)
        self.entry_cidade = self.criar_entry_estilizado(self.frame_1, width=32)
        self.entry_cidade.place(x=105, y=148, height=26)

        Button(
            self.frame_1, text="Cadastrar", command=self.cadastrar_cliente,
            bg=self.cor_primaria, fg="#FFFFFF", activebackground=self.cor_primaria_hv,
            activeforeground="#FFFFFF", font=fonte_botao, relief="flat", cursor="hand2", width=14
        ).place(x=105, y=200, height=30)

        Button(
            self.frame_1, text="Limpar Campos", command=self.limpar_campos,
            bg=self.cor_secundaria, fg="#FFFFFF", activebackground="#334155",
            activeforeground="#FFFFFF", font=fonte_botao, relief="flat", cursor="hand2", width=14
        ).place(x=230, y=200, height=30)

    # Tabela de listagem e botões inferiores
    def widgets_frame2(self):
        fonte_botao = ("Segoe UI", 9, "bold")

        self.lista_clientes = ttk.Treeview(
            self.frame_2,
            columns=("id", "nome", "email", "telefone", "cidade"),
            show='headings'
        )

        self.lista_clientes.heading("id", text="ID")
        self.lista_clientes.heading("nome", text="Nome")
        self.lista_clientes.heading("email", text="E-mail")
        self.lista_clientes.heading("telefone", text="Telefone")
        self.lista_clientes.heading("cidade", text="Cidade")

        self.lista_clientes.column("id", width=45, anchor="center")
        self.lista_clientes.column("nome", width=170)
        self.lista_clientes.column("email", width=210)
        self.lista_clientes.column("telefone", width=130, anchor="center")
        self.lista_clientes.column("cidade", width=130)

        self.lista_clientes.tag_configure("par", background="#FFFFFF")
        self.lista_clientes.tag_configure("impar", background="#F8FAFC")

        self.lista_clientes.place(relx=0, rely=0, relwidth=0.975, relheight=0.80)

        self.scrollbar = Scrollbar(self.frame_2, orient='vertical', command=self.lista_clientes.yview)
        self.lista_clientes.configure(yscroll=self.scrollbar.set)
        self.scrollbar.place(relx=0.975, rely=0, relheight=0.80)

        Button(
            self.frame_2, text="Limpar Tudo", command=self.limpar_tudo,
            bg=self.cor_perigo, fg="#FFFFFF", activebackground="#B91C1C",
            activeforeground="#FFFFFF", font=fonte_botao, relief="flat", cursor="hand2", width=14
        ).place(relx=0.015, rely=0.835, height=30)

        Button(
            self.frame_2, text="Excluir Selecionado", command=self.excluir_cliente_selecionado,
            bg=self.cor_alerta, fg="#FFFFFF", activebackground="#B45309",
            activeforeground="#FFFFFF", font=fonte_botao, relief="flat", cursor="hand2", width=18
        ).place(relx=0.18, rely=0.835, height=30)

        Button(
            self.frame_2, text="Exportar CSV", command=self.exportar_csv,
            bg=self.cor_sucesso, fg="#FFFFFF", activebackground="#166534",
            activeforeground="#FFFFFF", font=fonte_botao, relief="flat", cursor="hand2", width=15
        ).place(relx=0.83, rely=0.835, height=30)

    # Validações de telefone, e-mail e cidade
    def formatar_telefone(self, event=None):
        if event and event.keysym in ("BackSpace", "Delete", "Left", "Right", "Tab", "Return"):
            return

        texto_atual = self.entry_telefone.get()

        if re.search(r"[^0-9()\s-]", texto_atual):
            self.lbl_aviso_tel.config(text="Digite apenas números!")
        else:
            self.lbl_aviso_tel.config(text="")

        apenas_numeros = re.sub(r"\D", "", texto_atual)[:11]

        formatado = ""
        if len(apenas_numeros) > 0:
            formatado += f"({apenas_numeros[:2]}"
        if len(apenas_numeros) >= 3:
            formatado += f") {apenas_numeros[2:7]}"
        if len(apenas_numeros) >= 8:
            formatado += f"-{apenas_numeros[7:11]}"

        self.entry_telefone.delete(0, END)
        self.entry_telefone.insert(0, formatado)

    def validar_email_e_dominio(self, email):
        padrao = r"^[\w\.-]+@([\w\.-]+\.[a-zA-Z]{2,})$"
        correspondencia = re.match(padrao, email)
        if not correspondencia:
            return False, "Formato inválido. Use o padrão exemplo@dominio.com"

        # Consulta o DNS para confirmar se o domínio existe
        dominio = correspondencia.group(1)
        try:
            socket.getaddrinfo(dominio, None)
            return True, ""
        except socket.gaierror:
            return False, f"O domínio '@{dominio}' não existe ou não pôde ser encontrado."

    def normalizar_texto(self, texto):
        sem_acento = unicodedata.normalize("NFD", texto)
        sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
        return sem_acento.lower().strip()

    def validar_cidade_ibge(self, cidade_digitada):
        if not re.match(r"^[A-Za-zÀ-ÿ\s'-]{2,}$", cidade_digitada):
            return False, "Nome de cidade inválido. Digite apenas letras."

        # Consulta a base de municípios do IBGE
        url = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=5) as resposta:
                municipios = json.loads(resposta.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError):
            return False, "Não foi possível consultar a base de cidades. Verifique sua conexão."

        alvo = self.normalizar_texto(cidade_digitada)
        for municipio in municipios:
            nome_oficial = municipio["nome"]
            if self.normalizar_texto(nome_oficial) == alvo:
                return True, nome_oficial

        return False, f"A cidade '{cidade_digitada}' não foi encontrada na base de municípios do Brasil."

    # CRUD
    def cadastrar_cliente(self):
        nome = self.entry_nome.get().strip()
        email = self.entry_email.get().strip()
        telefone = self.entry_telefone.get().strip()
        cidade = self.entry_cidade.get().strip()

        if not nome or not email or not telefone or not cidade:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos.")
            return

        email_valido, msg_erro = self.validar_email_e_dominio(email)
        if not email_valido:
            messagebox.showerror("E-mail Inválido", msg_erro)
            self.entry_email.focus()
            return

        apenas_numeros = re.sub(r"\D", "", telefone)
        if len(apenas_numeros) != 11:
            messagebox.showerror("Telefone Inválido", "O celular deve conter 11 números: (xx) xxxxx-xxxx")
            self.entry_telefone.focus()
            return

        cidade_valida, resultado_cidade = self.validar_cidade_ibge(cidade)
        if not cidade_valida:
            messagebox.showerror("Cidade Inválida", resultado_cidade)
            self.entry_cidade.focus()
            return

        self.conecta_bd()
        self.cursor.execute("""
            INSERT INTO clientes (nome, email, telefone, cidade)
            VALUES (?, ?, ?, ?)
        """, (nome, email, telefone, resultado_cidade))
        self.conn.commit()
        self.desconecta_bd()

        self.carregar_dados_tabela()
        messagebox.showinfo("Sucesso", f"Cliente {nome} cadastrado com sucesso!")
        self.limpar_campos()

    def limpar_campos(self):
        self.entry_nome.delete(0, END)
        self.entry_email.delete(0, END)
        self.entry_telefone.delete(0, END)
        self.entry_cidade.delete(0, END)
        self.lbl_aviso_tel.config(text="")
        self.entry_nome.focus()

    def limpar_tabela_visual(self):
        for item in self.lista_clientes.get_children():
            self.lista_clientes.delete(item)

    def limpar_tudo(self):
        if not self.lista_clientes.get_children():
            return
        if messagebox.askyesno("Confirmar", "Deseja apagar todos os clientes cadastrados?"):
            self.conecta_bd()
            self.cursor.execute("DELETE FROM clientes")
            self.cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'clientes'")
            self.conn.commit()
            self.desconecta_bd()
            self.limpar_tabela_visual()

    def excluir_cliente_selecionado(self):
        selecao = self.lista_clientes.selection()
        if not selecao:
            messagebox.showwarning("Atenção", "Selecione um cliente para excluir.")
            return

        item_valores = self.lista_clientes.item(selecao[0], "values")
        cliente_id = item_valores[0]

        self.conecta_bd()
        self.cursor.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))

        self.cursor.execute("SELECT COUNT(*) FROM clientes")
        if self.cursor.fetchone()[0] == 0:
            self.cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'clientes'")

        self.conn.commit()
        self.desconecta_bd()

        self.carregar_dados_tabela()
        messagebox.showinfo("Removido", "Cliente excluído com sucesso.")

    # Exportação de dados
    def exportar_csv(self):
        self.conecta_bd()
        self.cursor.execute("SELECT id, nome, email, telefone, cidade FROM clientes ORDER BY nome ASC;")
        registros = self.cursor.fetchall()
        self.desconecta_bd()

        if not registros:
            messagebox.showwarning("Atenção", "Não há clientes cadastrados para exportar.")
            return

        caminho_arquivo = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("Arquivo CSV", "*.csv")],
            initialfile="clientes.csv",
            title="Salvar lista de clientes"
        )

        if not caminho_arquivo:
            return

        with open(caminho_arquivo, mode="w", newline="", encoding="utf-8-sig") as arquivo:
            escritor = csv.writer(arquivo, delimiter=";")
            escritor.writerow(["ID", "Nome", "E-mail", "Telefone", "Cidade"])
            escritor.writerows(registros)

        messagebox.showinfo("Exportado", "Arquivo CSV salvo com sucesso.")

Aplicacao()