# 🐍 Trabalhos em Grupo — Fundamentos de Dados e Lógica de Programação

Repositório oficial dedicado aos projetos práticos desenvolvidos em equipe utilizando **Python**, com foco em lógica de programação, modularização, estruturas de dados relacionais, validação de entradas e persistência de arquivos.

🔗 **Repositório Oficial:** [trabalho_grupo_python_dados](https://github.com/BernardoChrist/trabalho_grupo_python_dados)

---

## 📂 Estrutura do Repositório

O repositório está organizado em diretórios independentes para cada desafio prático da disciplina, culminando no Projeto Final:

```text
trabalho_grupo_python_dados/
├── atividade_cinema/     # Desafio 1: Sistema de Reserva de Assentos
├── atividade_hospital/   # Desafio 2: Sistema de Gestão — Hospital XPTO
├── atividade_oficina/    # 🏆 Projeto Final: Sistema de Gestão de Oficina Mecânica
│   ├── assets/           # Banco de dados local persistente (.json)
│   └── atividade_oficina.py
└── README.md
```

---

## 🏆 Projeto Final: Sistema de Gestão de Oficina Mecânica (`atividade_oficina`)

O projeto principal da disciplina consiste em um sistema completo para administração operacional e financeira de uma oficina mecânica. Desenvolvido de forma colaborativa utilizando fluxo de branches no Git, o software gerencia desde o cadastro de clientes e frota até a abertura de ordens de serviço (OS), fechamento e apuração de receita, contando com **persistência de dados em arquivos JSON**, **tabelas estilizadas no terminal (`rich`)** e **janelas interativas de diálogo (`tkinter`)**.

### 🔗 Arquitetura de Dados e Relacionamentos

O sistema opera com quatro dicionários principais em memória (sincronizados com arquivos `.json` na pasta `assets/`), estruturados em cascata relacional (simulando chaves primárias e estrangeiras):

1. **`clientes` (Base Independente):** Indexado por um ID inteiro sequencial (`int`), armazena `nome`, `telefone` e `cpf` validado (11 dígitos únicos).
2. **`catalogo_servicos` (Base Independente):** Tabela fixa com os 6 serviços padrão da oficina (*Troca de óleo, Alinhamento, Balanceamento, Revisão completa, Pastilhas de freio e Diagnóstico eletrônico*) e seus respectivos preços.
3. **`veiculos` (Depende de `clientes`):** Indexado pela `placa` padronizada (7 caracteres em maiúsculas), armazena `codigo_veiculo`, `marca`, `modelo`, `motorizacao`, `ano` e vincula o automóvel ao proprietário através da chave estrangeira `id_cliente`.
4. **`servicos` (Depende de `veiculos` e `catalogo_servicos`):** Indexado pelo código único da Ordem de Serviço (`int`), vincula-se à `placa` do veículo e registra `descricao`, `valor`, `data_entrada`, `data_conclusao` e `status` (`"Em andamento"` ou `"Finalizado"`).

### ⚙️ Principais Funções Desenvolvidas

* **Fluxo Principal e Utilitários de Sistema:**
  * `main()` e `mostrar_menu()`: Gerenciam o loop principal do programa utilizando `match/case` (Python 3.10+) e tratamento de exceções (`ValueError`, `KeyboardInterrupt`) para navegação segura entre as opções de `0` a `7`.
  * `atribuir_variaveis()` e `limpar_tela()`: Inicializam as estruturas padrão caso não haja banco prévio e garantem limpeza multiplataforma do console (`cls`/`clear`) via `subprocess`.
* **Persistência de Dados (Banco JSON):**
  * `import_db()`: Lê automaticamente os arquivos `catalogo_servicos.json`, `clientes.json`, `servicos.json` e `veiculos.json` no diretório `assets/`, reconvertendo chaves numéricas para `int`.
  * `export_db()`: Serializa e salva todos os dicionários atualizados em formato JSON (UTF-8, indentado) ao encerrar o sistema, garantindo que nenhum dado seja perdido entre execuções.
* **Gestão de Clientes e Frota:**
  * `cadastrar_cliente(clientes)`: Coleta e higieniza os dados do proprietário, bloqueando campos vazios, validando formato numérico de 11 dígitos do CPF e impedindo duplicidade cadastral.
  * `cadastro_veiculos(veiculos, clientes)`: Fluxo guiado por interface gráfica de pop-ups (`input_popup`, `msg_popup` e `confirmar_acao` via `tkinter`). Localiza o proprietário pelo CPF, valida placa de 7 dígitos contra duplicidade, exige faixa de ano válida (`1900` a `2027`) e gera código sequencial automático.
* **Operação de Ordens de Serviço (OS):**
  * `registrar_servico(veiculos, catalogo_servicos, servicos, clientes)`: Renderiza o catálogo em tabelas formatadas com a biblioteca `rich`. Verifica a existência da placa (oferecendo atalho direto para `cadastro_veiculos` caso não exista), permite adicionar múltiplos serviços em uma mesma entrada, carimba a data atual (`datetime.date`) e define o status inicial como `"Em andamento"`.
  * `finalizar_servico(servicos)`: Localiza a OS pelo código único, bloqueia tentativas de encerrar serviços já concluídos, atualiza o status para `"Finalizado"` e registra automaticamente a `data_conclusao`.
* **Consultas e Inteligência Financeira:**
  * `listar_veiculos(veiculos, clientes)`: Exibe toda a frota cadastrada cruzando o `id_cliente` para mostrar o nome completo do proprietário.
  * `consultar_servicos(veiculos, servicos, clientes)`: Busca um veículo pela placa, exibe sua ficha técnica e lista todo o histórico de manutenções vinculadas com datas, status e valores.
  * `relatorio_faturamento(servicos)` e `formatar_moeda(valor)`: Contabilizam o volume total de ordens separando serviços em andamento dos finalizados, apresentando os montantes no padrão monetário brasileiro (`R$ 1.250,00`) e destacando apenas os serviços `"Finalizado"` como **Receita Disponível**.

### 👥 Divisão de Responsabilidades (Equipe)

| Integrante | Módulo / Escopo Desenvolvido |
| :--- | :--- |
| **Rodrigo Jandre** | Arquitetura base, catálogo inicial, limpeza de tela e loop principal (`main` com `match/case`). |
| **Matheus** | Módulo de cadastro de clientes e validações de integridade/unicidade de CPF. |
| **Bernardo Christ** | Módulo de cadastro de veículos com interface de pop-ups (`tkinter`) e vínculo por CPF/Cliente. |
| **Wallace** | Registro de ordens de serviço com tabelas interativas (`rich`) e múltiplos itens por atendimento. |
| **Kevin** | Módulos de leitura, listagem geral de frota e consulta de histórico completo por placa. |
| **Fabiano** | Finalização de OS, relatório financeiro de faturamento e motor de persistência JSON (`import_db`/`export_db`). |

---

## 📌 Projetos Anteriores da Disciplina

Além do projeto final, o repositório preserva a evolução prática da equipe nos dois desafios anteriores:

### 1. 🎬 Sistema de Reserva de Cinema (`atividade_cinema`)
Algoritmo para controle de ocupação de uma sala de cinema de **120 lugares** (matriz $10 \times 12$). Inicializa assentos livres (`0`) e ocupados (`1`), critica coordenadas inválidas ou poltronas já reservadas via `try/except IndexError` e, ao receber entrada negativa, encerra exibindo o percentual de ocupação e a receita total (R\$ 25,00 por assento).

### 2. 🏥 Sistema de Gerenciamento — Hospital XPTO (`atividade_hospital`)
Sistema via menu interativo para administração hospitalar. Gerencia **Consultas Ambulatoriais** (diferenciando valores de Pediatria a R\$ 150,00 das demais especialidades a R\$ 120,00), **Internações e Altas** em **20 quartos** (R\$ 500,00 por internação, liberando o leito na alta sem perder o histórico acumulado), listagem de vagas em tempo real e fechamento de faturamento geral.

---

## 💻 Como Executar os Projetos no VS Code

### 1. Pré-requisitos
* [**Python 3.10+**](https://www.python.org/downloads/) instalado (necessário para suporte ao `match/case` e tipagem moderna).
* [**Git**](https://git-scm.com/downloads) e [**Visual Studio Code**](https://code.visualstudio.com/) com a extensão oficial do **Python**.
* Biblioteca **`rich`** instalada para renderização das tabelas da Oficina (o `tkinter` já acompanha a instalação padrão do Python no Windows/macOS).

### 2. Clonando o Repositório e Instalando Dependências
Abra o terminal integrado do VS Code (`Ctrl + '`) ou o terminal do seu sistema e execute:

```bash
git clone https://github.com/BernardoChrist/trabalho_grupo_python_dados.git
cd trabalho_grupo_python_dados
pip install rich
```
*(Em sistemas Linux baseados em Debian/Ubuntu, caso o `tkinter` não esteja presente, instale com `sudo apt install python3-tk`).*

### 3. Executando o Projeto Final (Oficina) ou Demais Atividades
1. Abra a pasta `trabalho_grupo_python_dados` no **VS Code** (**File > Open Folder...**).
2. Para rodar o **Projeto Final da Oficina**, entre na pasta correspondente e execute o script:

```bash
cd atividade_oficina
python atividade_oficina.py
```

3. Para testar os projetos anteriores (`atividade_cinema` ou `atividade_hospital`), basta navegar até a respectiva pasta pelo terminal ou abrir o arquivo `.py` desejado no VS Code e clicar em **Run Python File (▷)** no canto superior direito.

---
*Projetos acadêmicos desenvolvidos em equipe — Unidade Curricular: Fundamentos de Dados e Lógica de Programação.*