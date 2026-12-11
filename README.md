# 🐍 Trabalhos em Grupo — Fundamentos de Dados e Lógica de Programação

Repositório dedicado aos projetos práticos desenvolvidos em grupo utilizando a linguagem **Python**, com foco em lógica de programação, modularização e estruturas de dados.

🔗 **Repositório Oficial:** [trabalho_grupo_python_dados](https://github.com/BernardoChrist/trabalho_grupo_python_dados)

---

## 📂 Estrutura do Repositório

O repositório está organizado em pastas independentes para cada desafio prático:

```text
trabalho_grupo_python_dados/
├── atividade_cinema/     # Desafio 1: Sistema de Reserva de Assentos (Concluído)
├── atividade_hospital/   # Desafio 2: Sistema do Hospital XPTO (Em desenvolvimento 🚧)
└── README.md
```

---

## 📌 Projetos Desenvolvidos

### 1. 🎬 Sistema de Reserva de Cinema (`atividade_cinema`)
Algoritmo para gerenciamento e ocupação de uma sala de cinema com **120 lugares** (matriz $10 \times 12$).

* **Regras e Funcionalidades:**
  * Inicialização de todos os assentos livres (`0`) e marcação de ocupação (`1`) via escolha de fileira e poltrona.
  * Validação e crítica contra assentos já reservados ou coordenadas inexistentes na sala.
  * Encerramento do sistema ao digitar um valor negativo, gerando um relatório final com estatísticas de ocupação (%) e total arrecadado (R\$ 25,00 por ingresso).
* **Conceitos de Python aplicados:** Matrizes (listas aninhadas), modularização com funções (`def`), laços `for` e `while`, tratamento de exceções (`try/except IndexError`) e formatação com *f-strings*.

---

### 2. 🏥 Sistema de Gerenciamento — Hospital XPTO (`atividade_hospital`)
> **Status:** 🚧 *Em desenvolvimento pela equipe em branches dedicadas.*

Sistema interativo via menu em terminal para controle de atendimentos, leitos e faturamento hospitalar.

* **Regras e Funcionalidades:**
  * **Consultas Ambulatoriais:** Cadastro de paciente (nome, telefone e especialidade, bloqueando nomes vazios) e cálculo de valores (R\$ 150,00 para *Pediatria* e R\$ 120,00 para demais especialidades).
  * **Internações e Altas:** Controle de ocupação de **20 quartos** (validação de intervalo entre 1 e 20). Permite internar pacientes (custo de R\$ 500,00) e registrar altas hospitalares liberando o quarto, mantendo o histórico total de internações realizadas.
  * **Monitoramento e Faturamento:** Listagem em tempo real de quartos livres/ocupados e fechamento financeiro detalhando o volume de consultas, internações e a receita total arrecadada.
* **Conceitos de Python aplicados:** Listas, dicionários, funções modulares de validação e cadastro, estruturas condicionais (`if/elif/else`), laços de repetição (`while`/`for`) e manipulação de dados em memória.

---

## 💻 Como Executar os Projetos no VS Code

### 1. Pré-requisitos
* [**Python 3.x**](https://www.python.org/downloads/) e [**Git**](https://git-scm.com/downloads) instalados.
* [**Visual Studio Code**](https://code.visualstudio.com/) com a extensão oficial do **Python**.

### 2. Clonando o Repositório
Abra o terminal ou o VS Code e clone o projeto para a sua máquina:
```bash
git clone https://github.com/BernardoChrist/trabalho_grupo_python_dados.git
cd trabalho_grupo_python_dados
```

### 3. Executando uma Atividade
1. Abra a pasta `trabalho_grupo_python_dados` no **VS Code** (**File > Open Folder...**).
2. Navegue pelo explorador lateral até a pasta desejada (`atividade_cinema` ou `atividade_hospital`) e abra o arquivo `.py` correspondente.
3. Clique no botão **Run Python File (▷)** no canto superior direito ou execute via terminal integrado (`Ctrl + '`):

```bash
# Exemplo para rodar a atividade do cinema:
cd atividade_cinema
python Atividade_Cinema.py
```
*(Em sistemas Linux/macOS, utilize `python3` caso necessário).*

---
*Projetos acadêmicos desenvolvidos em equipe — Unidade Curricular: Fundamentos de Dados e Lógica de Programação.*
