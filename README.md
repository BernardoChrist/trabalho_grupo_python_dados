# 🎬 Sistema de Reserva de Assentos de Cinema

Bem-vindo ao repositório do **Sistema de Reserva de Assentos de Cinema**! Este projeto foi desenvolvido como parte de um trabalho prático em grupo para aplicar conceitos fundamentais de programação e estrutura de dados utilizando a linguagem **Python**.

🔗 **Repositório Oficial:** [trabalho_grupo_python_dados](https://github.com/BernardoChrist/trabalho_grupo_python_dados)

---

## 📋 Sobre o Desafio

O objetivo deste trabalho foi criar um algoritmo capaz de gerenciar a reserva de poltronas de uma sala de cinema, obedecendo às seguintes regras de negócio:

* **Capacidade da Sala:** 10 fileiras com 12 assentos cada, totalizando **120 lugares**.
* **Estado Inicial:** Todos os assentos começam livres, sendo representados pelo número `0`.
* **Reserva e Validação:**
  * O usuário escolhe um lugar informando a **fileira (linha)** e a **poltrona (coluna)**.
  * Quando reservado com sucesso, o status do assento muda para `1`.
  * Caso o usuário escolha um assento que já esteja ocupado (`1`) ou informe uma posição que não existe na sala, o sistema exibe uma mensagem de crítica/alerta e solicita uma nova escolha.
  * A cada tentativa de reserva, o mapa atualizado da sala é exibido na tela.
* **Encerramento e Fechamento Financeiro:**
  * O sistema opera continuamente até que um **valor negativo** seja digitado (seja na fileira ou na poltrona).
  * Cada ingresso/assento reservado possui o valor fixo de **R$ 25,00**.
  * Ao encerrar, o programa exibe um relatório final contendo a quantidade e o percentual de assentos reservados e livres, além do **valor total arrecadado**.

---

## 🧠 Construção do Pensamento Lógico

Para manter o código limpo, organizado e de fácil manutenção, o problema foi dividido em pequenas etapas (modularização), onde cada função tem uma responsabilidade única:

1. **Mapeamento da Sala (`mapeamento_cadeiras`):** 
   Pensamos na sala de cinema como uma grade bidimensional (matriz). Utilizamos laços de repetição aninhados para gerar uma lista contendo 10 sublistas, cada uma preenchida com doze números `0`.
2. **Visualização (`exibir_sala`):** 
   Para que o usuário tenha uma experiência visual clara no terminal, criamos uma função dedicada a formatar e alinhar a matriz, desenhando um painel de ocupação fácil de ler.
3. **Validação e Reserva (`reserva_poltrona`):**
   * **Ajuste de Índice:** Como humanos contam a partir do `1` (fileira 1 a 10) e o Python conta índices a partir do `0` (0 a 9), subtraímos `1` dos valores digitados (`fileira - 1` e `poltrona - 1`).
   * **Prevenção de Falhas:** Se o usuário digitar uma poltrona maior que a capacidade (ex: fileira 15), o Python geraria um erro fatal (`IndexError`). Usamos o bloco `try/except` para capturar esse erro de forma elegante e avisar que a poltrona é inexistente, verificando também se o valor no índice é `0` (livre) ou `1` (ocupado).
4. **Relatório de Fechamento (`finalizar`):** 
   Ao final do expediente, a função percorre toda a matriz contabilizando quantos `1` existem. Com esse número em mãos, aplicamos matemática básica para descobrir os assentos livres, calcular as porcentagens de ocupação e multiplicar o total de vendas por R$ 25,00.
5. **Fluxo Principal (`sistema_reserva`):** 
   É o "maestro" do código. Ele gera a sala inicial e mantém um loop infinito (`while True`) pedindo entradas ao usuário, verificando a condição de parada (número negativo) e acionando as demais funções na ordem correta.

---

## 🐍 Conhecimentos de Python Utilizados

Durante o desenvolvimento deste algoritmo, aplicamos os seguintes recursos da linguagem:

* **Modularização com Funções (`def`) e Parâmetros Padrão:** Organização lógica do código e documentação interna com *Docstrings* (`""" ... """`).
* **Listas Aninhadas (Matrizes):** Manipulação de listas dentro de listas para representar linhas e colunas.
* **Estruturas de Repetição (`for` e `while`):** Uso do `for` com `range()` para construir e percorrer matrizes, e `while True` com `break` para controlar o menu contínuo.
* **Estruturas Condicionais (`if / else`):** Tomada de decisão para validar reservas e encerrar o fluxo.
* **Tratamento de Exceções (`try / except IndexError`):** Garantia de que o programa não trave caso o usuário digite coordenadas fora do limite da matriz.
* **Manipulação e Formatação de Strings:** Uso de *f-strings* para cálculos e formatação de casas decimais (`:5.2f`), método `.center()` para alinhamento estético no console e operador de desempacotamento (`*fileira`) na função `print()` para exibir os assentos limpos, sem colchetes ou vírgulas.

---

## 💻 Guia de Como Executar o Programa no VS Code

Siga o passo a passo abaixo para testar e utilizar o sistema na sua máquina usando o **Visual Studio Code**:

### 1. Pré-requisitos
* Ter o **[Python](https://www.python.org/downloads/)** instalado no computador (versão 3.x).
* Ter o **[Visual Studio Code (VS Code)](https://code.visualstudio.com/)** instalado.
* *(Recomendado)* Instalar a extensão oficial do **Python** (da Microsoft) dentro do VS Code.

### 2. Baixando o Projeto
Você pode clonar este repositório pelo terminal do VS Code ou baixar o arquivo ZIP:

```bash
git clone https://github.com/BernardoChrist/trabalho_grupo_python_dados.git
```

Caso tenha baixado o ZIP, extraia a pasta em um local de sua preferência.

### 3. Abrindo e Executando no VS Code
1. Abra o **VS Code**.
2. Vá em **File > Open Folder...** (Arquivo > Abrir Pasta...) e selecione a pasta do projeto (`trabalho_grupo_python_dados`).
3. Na barra lateral esquerda (Explorador), clique no arquivo **`Atividade_Cinema.py`**.
4. Para rodar o programa, clique no botão de **Play (▷)** no canto superior direito da tela (*Run Python File*), ou abra o terminal integrado (`Ctrl + '` ou `Ctrl + J`) e digite:

```bash
python Atividade_Cinema.py
```
*(Nota: Em alguns sistemas Linux/Mac, pode ser necessário usar `python3 Atividade_Cinema.py`).*

### 4. Como Usar o Sistema no Terminal
1. No terminal interativo que se abrirá na parte inferior do VS Code, o programa pedirá:
   `Informe a fileira desejada (1-10):` -> Digite um número de **1 a 10** e pressione `Enter`.
2. Em seguida, pedirá:
   `Informe a poltrona desejada (1-12):` -> Digite um número de **1 a 12** e pressione `Enter`.
3. O painel de ocupação aparecerá na tela mostrando o seu assento marcado com `1`!
4. **Para encerrar o programa** e visualizar o relatório financeiro e estatístico, basta digitar qualquer **número negativo** (por exemplo, `-1`) quando o sistema perguntar a fileira ou a poltrona e pressionar `Enter`.

---
*Trabalho acadêmico desenvolvido em grupo para prática de Python e Estrutura de Dados.*
