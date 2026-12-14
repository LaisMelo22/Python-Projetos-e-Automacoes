import datetime
import re
import socket
import sqlite3
import time
import unicodedata


class SuporteInternetBot:
    def __init__(self):
        self.nome = ""
        self.email = ""
        self.montar_banco()

        # Diagnósticos rápidos antes de acionar visita técnica
        self.diagnosticos = [
            {
                "id": "1",
                "titulo": "Sem conexão / Internet caiu totalmente",
                "palavras_chave": ["caiu", "sem", "conexao", "internet", "offline", "parou", "desconectado", "los", "vermelha"],
                "passos": (
                    "Vamos fazer uma verificação rápida antes de acionar um técnico:\n"
                    "  1. Verifique se há alguma luz VERMELHA (LOS) piscando no aparelho da fibra (ONU/roteador).\n"
                    "  2. Caso não haja luz vermelha, desligue o roteador da tomada por 30 segundos e ligue novamente.\n"
                    "  3. Aguarde 2 minutos para a reconexão automática."
                ),
            },
            {
                "id": "2",
                "titulo": "Internet lenta ou oscilando muito",
                "palavras_chave": ["lenta", "lentidao", "oscilando", "travando", "ping", "velocidade", "caindo"],
                "passos": (
                    "Para diagnosticar lentidão ou oscilação:\n"
                    "  1. Teste a conexão próximo ao roteador (preferencialmente na rede Wi-Fi 5GHz ou cabo de rede).\n"
                    "  2. Reinicie o roteador para limpar o cache de conexões ativas.\n"
                    "  3. Verifique se há downloads pesados ou atualizações em segundo plano consumindo a banda."
                ),
            },
            {
                "id": "3",
                "titulo": "Problema no Wi-Fi (sinal fraco ou senha)",
                "palavras_chave": ["wifi", "wi-fi", "sinal", "senha", "alcance", "wireless", "conecta"],
                "passos": (
                    "Sobre problemas exclusivos no Wi-Fi:\n"
                    "  1. Confira se o cabo de rede conectado à porta WAN do roteador está bem encaixado.\n"
                    "  2. Evite deixar o roteador dentro de armários ou atrás de espelhos/eletrônicos que bloqueiam o sinal.\n"
                    "  3. Se precisar redefinir a senha ou trocar o canal Wi-Fi, podemos registrar uma solicitação."
                ),
            },
        ]

    # Banco de dados SQLite
    def conecta_bd(self):
        self.conn = sqlite3.connect("suporte_internet.db")
        self.cursor = self.conn.cursor()

    def desconecta_bd(self):
        self.conn.close()

    def montar_banco(self):
        self.conecta_bd()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS chamados (
                protocolo INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente_nome TEXT NOT NULL,
                cliente_email TEXT NOT NULL,
                problema TEXT NOT NULL,
                endereco TEXT NOT NULL,
                turno_preferencia TEXT NOT NULL,
                status TEXT NOT NULL,
                data_abertura TEXT NOT NULL
            );
        """)
        self.conn.commit()
        self.desconecta_bd()

    def registrar_chamado(self, problema, endereco, turno):
        data_atual = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
        self.conecta_bd()
        self.cursor.execute("""
            INSERT INTO chamados (cliente_nome, cliente_email, problema, endereco, turno_preferencia, status, data_abertura)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (self.nome, self.email.lower(), problema, endereco, turno, "Aberto - Aguardando técnico", data_atual))
        protocolo_id = self.cursor.lastrowid
        self.conn.commit()
        self.desconecta_bd()
        return protocolo_id, data_atual

    def consultar_chamados_cliente(self):
        self.conecta_bd()
        self.cursor.execute("""
            SELECT protocolo, problema, endereco, turno_preferencia, status, data_abertura
            FROM chamados
            WHERE LOWER(cliente_email) = ?
            ORDER BY protocolo DESC
        """, (self.email.lower(),))
        registros = self.cursor.fetchall()
        self.desconecta_bd()
        return registros

    # Utilitários de conversa e validação
    def normalizar(self, texto):
        sem_acento = unicodedata.normalize("NFD", texto)
        sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
        return re.sub(r"[^\w\s-]", "", sem_acento.lower()).strip()

    def saudacao_horario(self):
        hora = datetime.datetime.now().hour
        if hora < 12:
            return "Bom dia"
        elif hora < 18:
            return "Boa tarde"
        return "Boa noite"

    def validar_email(self, email):
        # 1. Valida sintaxe estrita e bloqueia pontos consecutivos ou domínios genéricos falsos
        padrao = r"^[a-zA-Z0-9](?:[a-zA-Z0-9._-]*[a-zA-Z0-9])?@([a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)+)$"
        correspondencia = re.match(padrao, email)
        if not correspondencia or ".." in email:
            return False, "Formato inválido. Utilize o padrão usuario@dominio.com"

        dominio = correspondencia.group(1).lower()
        extensao = dominio.split(".")[-1]
        if len(extensao) < 2 or extensao.isdigit():
            return False, "Extensão de domínio inválida."

        dominios_bloqueados = {"teste.com", "exemplo.com", "example.com", "email.com", "dominio.com"}
        if dominio in dominios_bloqueados:
            return False, f"O domínio '@{dominio}' não é aceito. Informe um e-mail real."

        # 2. Consulta o DNS para confirmar se o domínio existe na internet
        try:
            socket.getaddrinfo(dominio, None)
            return True, ""
        except socket.gaierror:
            return False, f"O domínio '@{dominio}' não existe ou não pôde ser encontrado."

    def falar(self, texto):
        print("\nAtendente: ", end="", flush=True)
        for char in texto:
            print(char, end="", flush=True)
            time.sleep(0.008)
        print("\n")

    def exibir_menu(self):
        print("-" * 70)
        print("Como posso ajudar com sua conexão hoje? (Digite o número ou descreva)")
        for item in self.diagnosticos:
            print(f"  [{item['id']}] - {item['titulo']}")
        print("  [4] - Consultar meus chamados abertos")
        print("  [5] - Solicitar visita técnica diretamente")
        print("  [0] - Encerrar atendimento")
        print("-" * 70)

    def fluxo_abertura_visita(self, descricao_problema):
        self.falar(
            f"Certo, {self.nome}. Vou registrar uma ordem de serviço para visita técnica na sua residência."
        )

        while True:
            endereco = input("Informe o endereço completo (Rua, número, bairro e cidade): ").strip()
            if len(endereco) >= 8:
                break
            print("Por favor, informe um endereço válido com rua, número e bairro.")

        while True:
            turno = input("Qual o melhor turno para receber o técnico? (Manhã / Tarde): ").strip().capitalize()
            if turno in ("Manha", "Manhã", "Tarde"):
                turno = "Manhã" if turno in ("Manha", "Manhã") else "Tarde"
                break
            print("Digite apenas 'Manhã' ou 'Tarde'.")

        protocolo, data_abertura = self.registrar_chamado(descricao_problema, endereco, turno)

        resumo = (
            f"Chamado registrado com sucesso!\n"
            f"  • Protocolo: #{protocolo:04d}\n"
            f"  • Titular: {self.nome} ({self.email})\n"
            f"  • Ocorrência: {descricao_problema}\n"
            f"  • Endereço: {endereco}\n"
            f"  • Turno agendado: {turno}\n"
            f"  • Data/Hora: {data_abertura}\n"
            f"  • Status: Aberto - Aguardando técnico"
        )
        self.falar(resumo)

    def identificar_diagnostico(self, entrada):
        texto_limpo = self.normalizar(entrada)

        for item in self.diagnosticos:
            if texto_limpo == item["id"]:
                return item

        palavras = set(texto_limpo.split())
        melhor_item = None
        maior_pontuacao = 0

        for item in self.diagnosticos:
            pontos = len(palavras.intersection(item["palavras_chave"]))
            if pontos > maior_pontuacao:
                maior_pontuacao = pontos
                melhor_item = item

        return melhor_item if maior_pontuacao >= 1 else None

    def iniciar(self):
        print("=" * 70)
        print(f"{self.saudacao_horario()}! Central de Suporte Técnico — Fibra & Internet")
        print("=" * 70)

        while not self.nome:
            self.nome = input("Por favor, informe seu nome completo: ").strip()

        while True:
            email = input("Informe o e-mail cadastrado na assinatura: ").strip().lower()
            valido, msg_erro = self.validar_email(email)
            if valido:
                self.email = email
                break
            print(f"Atenção: {msg_erro}")

        self.falar(f"Olá, {self.nome}! Já localizei seu cadastro ({self.email}). Vamos verificar sua conexão.")
        self.exibir_menu()

        while True:
            entrada = input(f"{self.nome}: ").strip()
            if not entrada:
                continue

            comando = self.normalizar(entrada)

            if comando in ("0", "sair", "encerrar", "tchau"):
                self.falar(f"Atendimento finalizado, {self.nome}. Sempre que precisar, estamos à disposição!")
                break

            if comando in ("menu", "ajuda", "opcoes"):
                self.exibir_menu()
                continue

            # Consulta de chamados salvos no SQLite
            if comando in ("4", "chamados", "protocolo", "status", "consultar"):
                chamados = self.consultar_chamados_cliente()
                if not chamados:
                    self.falar(f"{self.nome}, você ainda não possui chamados registrados em nosso sistema.")
                else:
                    linhas = [f"Encontrei {len(chamados)} chamado(s) vinculado(s) ao e-mail {self.email}:"]
                    for prot, prob, end, turno, status, data in chamados:
                        linhas.append(
                            f"\n  • Protocolo #{prot:04d} ({data})\n"
                            f"    Problema: {prob} | Turno: {turno}\n"
                            f"    Endereço: {end}\n"
                            f"    Status: {status}"
                        )
                    self.falar("\n".join(linhas))
                continue

            # Abertura direta de visita técnica
            if comando in ("5", "tecnico", "visita", "agendar"):
                problema_direto = input("Descreva brevemente o problema observado: ").strip()
                if not problema_direto:
                    problema_direto = "Solicitação direta de visita técnica"
                self.fluxo_abertura_visita(problema_direto)
                continue

            # Fluxo de triagem técnica + confirmação se resolveu
            diagnostico = self.identificar_diagnostico(entrada)
            if diagnostico:
                self.falar(f"{self.nome}, {diagnostico['passos']}")
                confirmacao = self.normalizar(
                    input("Esses passos resolveram o problema na sua conexão? (sim/não): ")
                )
                if confirmacao in ("sim", "s", "resolveu", "voltou", "ok"):
                    self.falar(f"Excelente, {self.nome}! Ficamos felizes que sua internet normalizou sem precisar aguardar visita.")
                else:
                    self.fluxo_abertura_visita(diagnostico["titulo"])
            else:
                self.falar(
                    f"Não consegui identificar o tipo de falha, {self.nome}. "
                    "Digite 'menu' para ver as opções ou '5' para solicitar um técnico."
                )

if __name__ == "__main__":
    bot = SuporteInternetBot()
    bot.iniciar()