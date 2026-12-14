# Projetos, Dados & Automações em Python

Repositório dedicado a aplicações desenvolvidas em **Python**, reunindo soluções de **qualidade e persistência de dados (SQLite)**, **automação de processos** e **lógica de programação**.

> **Projetos de Inteligência Artificial & Machine Learning:** Modelos supervisionados (KNN, Árvores de Decisão ID3) e notebooks analíticos estão reunidos em repositório dedicado no meu perfil.

---

## Estrutura & Projetos

### `01_Dados_e_Aplicacoes_Desktop/`
* **`cadastro-cliente-tkinter.py`**: Aplicação desktop com interface gráfica (**Tkinter**) integrada a banco de dados relacional **SQLite**. Implementa regras de *Data Quality* na entrada (validação de domínio de e-mail, verificação de cidade e restrição numérica para telefone) e exportação direta das bases tratadas para **CSV**.

### `02_Automacao_e_CLI/`
* **`chatbot_suporte_internet.py`**: Assistente conversacional em terminal (POO) para triagem de suporte técnico de internet, com reconhecimento de intenção por palavras-chave (`unicodedata` + `re`), autodiagnóstico guiado e abertura/consulta de protocolos em **SQLite**.
* **`organizador_arquivos.py`**: Script de automação de diretórios utilizando `os` e `tkinter.filedialog` com mapeamento dinâmico via dicionários para categorizar e mover arquivos automaticamente por extensão.

### `03_Logica_e_Jogos/`
* **`Snake_Game.py`**: Implementação clássica do jogo da cobrinha com efeitos sonoros integrados, voltada ao exercício de estruturas de repetição, controle de estado e lógica orientada a eventos.

---

## Tecnologias & Conceitos Aplicados

`Python 3` • `SQLite` • `Tkinter` • `Expressões Regulares (Regex)` • `Programação Orientada a Objetos (POO)` • `Automação de Sistema (OS)` • `Exportação CSV / Data Quality`
