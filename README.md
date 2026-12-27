# Python — Projetos e Automações

Coleção de projetos desenvolvidos em Python abrangendo aplicações desktop (Tkinter + SQLite), automação de arquivos, simulação de atendimento técnico via terminal e jogos (Pygame).

> Como a maioria das pessoas não vai clonar e executar cada script localmente, este README apresenta capturas de tela e o funcionamento de cada projeto.

---

## Sistema de Cadastro de Clientes

Aplicação desktop construída com **Tkinter** e **SQLite** para cadastro, consulta, exclusão e exportação de registros de clientes em formato **CSV**, com validações de preenchimento, e-mail, telefone e cidade.

### Tela Inicial
![Sistema de Cadastro de Clientes - Vazio](https://raw.githubusercontent.com/LaisMelo22/Python-Projetos-e-Automacoes/main/assets/cadastro_vazio.png)

### Exemplo com Registro Cadastrado
![Sistema de Cadastro de Clientes - Preenchido](https://raw.githubusercontent.com/LaisMelo22/Python-Projetos-e-Automacoes/main/assets/cadastro_preenchido.png)

---

## Organizador Automático de Arquivos

Script de automação que abre uma janela gráfica (**Tkinter**) para o usuário escolher a pasta alvo e organiza automaticamente os arquivos em subpastas por extensão (como `Codigos` e `imagens`) utilizando bibliotecas nativas do sistema operacional (`os`, entre outras).

### Antes da Organização
![Pasta Antes da Organização](https://raw.githubusercontent.com/LaisMelo22/Python-Projetos-e-Automacoes/main/assets/organizador_antes.png)

### Depois da Organização
![Pasta Depois da Organização](https://raw.githubusercontent.com/LaisMelo22/Python-Projetos-e-Automacoes/main/assets/organizador_depois.png)

*Observação:* documentos de texto do Microsoft Word (`.docx`/`.doc`) permanecem fora das subpastas na versão atual porque essa extensão não foi incluída nas regras de separação do código — basta adicionar a extensão desejada no dicionário de categorias para incluí-los.

---

## Central de Suporte Técnico — Fibra & Internet (Simulação CLI)

Simulação de atendimento técnico via terminal que consulta o cadastro do cliente em **banco de dados (SQLite)**, oferece um menu interativo de problemas comuns (sem conexão, lentidão, Wi-Fi), executa um roteiro de diagnóstico e registra uma ordem de serviço para visita técnica quando o problema não é resolvido.

### Início do Atendimento
![Suporte Técnico - Início](https://raw.githubusercontent.com/LaisMelo22/Python-Projetos-e-Automacoes/main/assets/suporte_inicio.png)

### Menu Interativo
![Suporte Técnico - Menu](https://raw.githubusercontent.com/LaisMelo22/Python-Projetos-e-Automacoes/main/assets/suporte_menu.png)

### Diagnóstico e Abertura de Ordem de Serviço
![Suporte Técnico - Chamado](https://raw.githubusercontent.com/LaisMelo22/Python-Projetos-e-Automacoes/main/assets/suporte_chamado.png)

---

## Snake Game (Pygame)

Versão do clássico jogo da cobrinha desenvolvida com **Pygame**. Ao atravessar uma parede, a cobra reaparece no lado oposto da tela; o jogo encerra quando há colisão dela com o próprio corpo.

### Gameplay
![Snake Game - Gameplay](https://raw.githubusercontent.com/LaisMelo22/Python-Projetos-e-Automacoes/main/assets/snake_jogo.png)

### Tela de Game Over
![Snake Game - Game Over](https://raw.githubusercontent.com/LaisMelo22/Python-Projetos-e-Automacoes/main/assets/snake_gameover.png)

*Observação para execução local:* caso utilize efeitos sonoros ou trilha musical, os arquivos de áudio precisam estar na mesma pasta do script para que o jogo carregue corretamente.
