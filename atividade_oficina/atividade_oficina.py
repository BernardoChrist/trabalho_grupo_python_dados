# #Arquivo Python para iniciar o desenvolvimento da Atividade da Oficina

# 1. Dicionário de Clientes (clientes) Chave principal: código único do cliente (int, sequencial).

# clientes = {
#     1: {
#         "nome": "João da Silva",
#         "telefone": "(24) 99999-1111",
#         "cpf": "123.456.789-00"
#     }
# }


# 2. Dicionário de Veículos (veiculos) Chave principal: placa padronizada em maiúsculas (str), vinculada ao cliente por id_cliente.

# veiculos = {
#     "ABC1D23": {
#         "codigo_veiculo": 1,
#         "id_cliente": 1,
#         "marca": "Fiat",
#         "modelo": "Uno",
#         "ano": 2020
#     }
# }


# 3. Catálogo Fixo de Serviços (catalogo_servicos) Tabela pré-cadastrada com os serviços e valores da oficina.

# catalogo_servicos = {
#     1: {"descricao": "Troca de óleo", "valor": 180.00},
#     2: {"descricao": "Alinhamento", "valor": 100.00},
#     3: {"descricao": "Balanceamento", "valor": 80.00},
#     4: {"descricao": "Revisão completa", "valor": 450.00},
#     5: {"descricao": "Troca de pastilhas de freio", "valor": 250.00},
#     6: {"descricao": "Diagnóstico eletrônico", "valor": 120.00}
# }


# 4. Dicionário de Ordens de Serviço (servicos) Chave principal: código único do serviço (int, sequencial), vinculada ao veículo pela placa.

# servicos = {
#     1: {
#         "placa": "ABC1D23",
#         "descricao": "Troca de óleo",
#         "valor": 180.00,
#         "data_entrada": "11/12/2026",
#         "data_conclusao": None,
#         "status": "Em andamento"
#     }
# }

# IMPORTS

import json
from pathlib import Path
from datetime import date
import time
import os
import subprocess


#-> Kevin: Inicio

def listar_veiculos(veiculos: dict, clientes: dict | None = None) -> None:
    """Exibe todos os veículos cadastrados ou informa caso a base esteja vazia."""
    if not veiculos:
        print("\nNão existem veículos cadastrados!")
        return

    print("\n" + "=" * 48)
    print("VEÍCULOS CADASTRADOS".center(48))
    print("=" * 48)

    for placa, dados in veiculos.items():
        id_cliente = dados.get("id_cliente")
        info_cliente = f"ID {id_cliente}"

        if clientes and id_cliente in clientes:
            nome_cliente = clientes[id_cliente].get("nome", "Não informado")
            info_cliente = f"{nome_cliente} (ID: {id_cliente})"

        print(f"Código do Veículo : {dados.get('codigo_veiculo', 'N/A')}")
        print(f"Placa             : {placa}")
        print(f"Veículo           : {dados.get('marca', '')} {dados.get('modelo', '')} ({dados.get('ano', 'N/A')})")
        print(f"Proprietário      : {info_cliente}")
        print("-" * 48)


def consultar_servicos(veiculos: dict, servicos: dict, clientes: dict | None = None) -> None:
    """Solicita a placa, exibe os dados do veículo e lista seu histórico de serviços."""
    if not veiculos:
        print("\nNão existem veículos cadastrados!")
        return

    placa = input("\nInforme a placa do veículo: ").strip().upper().replace("-", "")

    if not placa:
        print("Placa inválida! Informe uma placa para consultar.")
        return

    if placa not in veiculos:
        print(f"Veículo com placa '{placa}' não encontrado no sistema.")
        return

    veiculo = veiculos[placa]
    id_cliente = veiculo.get("id_cliente")
    info_cliente = f"ID {id_cliente}"

    if clientes and id_cliente in clientes:
        nome_cliente = clientes[id_cliente].get("nome", "Não informado")
        info_cliente = f"{nome_cliente} (ID: {id_cliente})"

    print("\n" + "=" * 48)
    print("DADOS DO VEÍCULO".center(48))
    print("=" * 48)
    print(f"Código do Veículo : {veiculo.get('codigo_veiculo', 'N/A')}")
    print(f"Placa             : {placa}")
    print(f"Marca / Modelo    : {veiculo.get('marca', '')} {veiculo.get('modelo', '')}")
    print(f"Ano               : {veiculo.get('ano', 'N/A')}")
    print(f"Proprietário      : {info_cliente}")
    print("=" * 48)

    servicos_veiculo = [
        (cod_servico, dados)
        for cod_servico, dados in servicos.items()
        if dados.get("placa", "").strip().upper().replace("-", "") == placa
    ]

    print("HISTÓRICO DE SERVIÇOS".center(48))
    print("-" * 48)

    if not servicos_veiculo:
        print("Nenhum serviço registrado para este veículo.")
        print("=" * 48)
        return

    for cod_servico, dados in servicos_veiculo:
        valor_brl = f"R$ {dados.get('valor', 0.0):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        print(f"Código do Serviço : {cod_servico}")
        print(f"Descrição         : {dados.get('descricao', 'N/A')}")
        print(f"Data de Entrada   : {dados.get('data_entrada', 'N/A')}")
        print(f"Valor             : {valor_brl}")
        print(f"Situação          : {dados.get('status', 'N/A')}")
        if dados.get("data_conclusao"):
            print(f"Data de Conclusão : {dados['data_conclusao']}")
        print("-" * 48)

# -> Kevin: Fim. Só to colocando porque não sei se voces tem gitlens nas suas ide's.

# --- FABIANO ---
# FUNÇÃO QUE IMPORTA JSON EXTERNO PARA POPULAR OS DICIONÁRIOS

def import_db():
    """Importa os dados dos arquivos JSON da pasta 'assets' para o sistema.

    Lê os arquivos do catálogo de serviços, clientes, ordens de serviço e veículos,
    convertendo automaticamente as chaves principais de texto para inteiros nos
    dicionários indexados por ID numérico.

    Returns:
        list[dict, dict, dict, dict]: Uma lista contendo os quatro dicionários
        carregados na seguinte ordem:
            - catalogo_servicos (dict): Serviços padrão indexados por ID (int).
            - clientes (dict): Dados cadastrais dos clientes indexados por ID (int).
            - servicos (dict): Ordens de serviço indexadas por ID (int).
            - veiculos (dict): Veículos cadastrados indexados pela placa (str).

    """
    
    arquivos = (
        "catalogo_servicos.json", 
        "clientes.json", 
        "servicos.json", 
        "veiculos.json"
    )
    
    diretorio = Path(__file__).resolve().parent
    banco_dados = []

    for nome_arquivo in arquivos:
        dir_asset = diretorio / "assets" / nome_arquivo
        
        with open(dir_asset, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            
            if nome_arquivo != "veiculos.json":
                dados = {int(chave): valor for chave, valor in dados.items()}
                
            banco_dados.append(dados)
    print("Banco de Dados Importado com Sucesso!")         

    return banco_dados

# FUNÇÃO QUE EXPORTA OS DICIONÁRIOS PARA UM JSON EXTERNO

def export_db(catalogo_servicos, clientes, servicos, veiculos):
    """Exporta e sobrescreve os dicionários do sistema em arquivos JSON na pasta 'assets'.

    Serializa os dados em memória de cada entidade da oficina mecânica e grava
    nos respectivos arquivos JSON, mantendo a codificação UTF-8 e indentação
    legível. Caso o diretório 'assets' não exista, ele é criado automaticamente
    antes da gravação.

    Args:
        catalogo_servicos (dict): Dicionário contendo os serviços padrão do catálogo.
        clientes (dict): Dicionário com os dados cadastrais dos clientes.
        servicos (dict): Dicionário com o registro das ordens de serviços.
        veiculos (dict): Dicionário com os veículos cadastrados, indexados por placa.

    Returns:
        None
    """

    arquivos = (
        ("catalogo_servicos.json", catalogo_servicos),
        ("clientes.json", clientes),
        ("servicos.json", servicos),
        ("veiculos.json", veiculos),
    )
    if "__file__" in globals():
        diretorio = Path(__file__).resolve().parent
    else:
        diretorio = Path.cwd()

    pasta_assets = diretorio / "assets"
    
    pasta_assets.mkdir(parents=True, exist_ok=True)

    for nome_arquivo, dados in arquivos:
        caminho_arquivo = pasta_assets / nome_arquivo
        with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=2)
    
    print("Banco de Dados Atualizado com Sucesso!")    
    time.sleep(3)
    return     

# --- FUNÇÃO QUE FINALIZA ORDENS DE SERVIÇOS

def finalizar_servico(servicos):
    """Localiza e finaliza uma ordem de serviço em andamento.

    Solicita ao usuário o código de identificação do serviço, valida sua
    existência no dicionário e altera seu status para 'Finalizado', registrando
    a data atual como data de conclusão. Impede a finalização de serviços que
    já estejam concluídos.

    Args:
        servicos (dict): Dicionário contendo os registros das ordens de serviço,
            indexados pelo seu código identificador (int).

    Raises:
        ValueError: Capturada internamente caso o usuário digite um valor não
            numérico ao informar o código do serviço, exibindo mensagem de erro
            e solicitando uma nova entrada.

    """
    while True:
        try:
            id_servico = int(input("Qual Serviço que Finalizar?\n"))
            if id_servico not in servicos:
                print("Erro!")
                print("-" * 30)
                print(f"O serviço {id_servico} não foi encontrado!\n")
                continue
        except ValueError:
            print("Erro!")
            print("-" * 30)
            print("Digito Inválido!\n Informe um código de Serviço Válido!\n")
            continue
        
        if servicos[id_servico]["status"] != "Finalizado":
            servicos[id_servico].update({
                "data_conclusao": date.today().strftime("%d/%m/%Y"),
                "status": "Finalizado"
            })
            print("Operação Realizada")
            print("-" * 30)
            print(f"O Serviço {id_servico} foi Finalizado!\n")
            time.sleep(3)
            return
        else:
            print("Erro!")
            print("-" * 30)
            print(f"O serviço {id_servico} não está em andamento!")
            print(f"Foi finalizado em {servicos[id_servico]['data_conclusao']}!\n")
            time.sleep(3)
            return
          
# FUNÇÕES DO FATURAMENTO

def formatar_moeda(valor):
    """Formata um valor numérico para o padrão monetário brasileiro (BRL).

    Converte um número inteiro ou decimal em uma string prefixada por 'R$',
    utilizando pontos como separadores de milhar e vírgula para as casas
    decimais.

    Args:
        valor (int | float): O valor numérico a ser formatado.

    Returns:
        str: String contendo o valor formatado como moeda (ex: 'R$ 1.250,00').
    """

    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def relatorio_faturamento(servicos):
    """Gera e exibe no console o relatório financeiro e operacional dos serviços.

    Percorre o dicionário de serviços para contabilizar a quantidade total de
    registros, o volume de atendimentos por status ('Em andamento' e 'Finalizado')
    e os respectivos montantes financeiros, exibindo a receita disponível em
    formato tabular.

    Args:
        servicos (dict): Dicionário contendo os registros das ordens de serviço,
            onde cada entrada possui ao menos as chaves 'status' (str) e
            'valor' (int | float).

    Returns:
        None
    """

    total_servicos = len(servicos)
    servicos_andamento = 0
    servicos_finalizados = 0
    valor_andamento = 0
    valor_finalizados = 0

    for id_servico in servicos:

        if servicos[id_servico]["status"] == "Em andamento":
            servicos_andamento += 1
            valor_andamento += servicos[id_servico]["valor"]

        elif servicos[id_servico]["status"] == "Finalizado":
            servicos_finalizados += 1
            valor_finalizados += servicos[id_servico]["valor"]
    
    print("\n" + "=" * 45)
    print(f"{'RELATÓRIO DE FATURAMENTO':^{45}}")
    print("=" * 45)

    print(f"{total_servicos:>5} {'Serviços Registrados':<40}")
    print(f"{servicos_andamento:>5} {'Serviços em Andamento':<40}")
    print(f"{servicos_finalizados:>5} {'Serviços Finalizados':<40}")

    print("-" * 45)

    print(f"{'Valor em andamento:':>30}{formatar_moeda(valor_andamento):>15}")
    print(f"{'Valor finalizado:':>30}{formatar_moeda(valor_finalizados):>15}")

    print("-" * 45)

    print(f"{'RECEITA DISPONÍVEL:':>30}{formatar_moeda(valor_finalizados):>15}")

    print("=" * 45)
    return

# Matheus

def cadastrar_cliente(clientes):
    """Cadastra um novo cliente no dicionário de clientes após validar os dados.

    Solicita nome completo, telefone e CPF do cliente. Valida se os campos
    obrigatórios foram preenchidos, verifica se o CPF possui 11 dígitos
    numéricos e impede o cadastro de CPFs duplicados. 
    Gera um novo ID sequencial em string para o registro.

    Args:
        clientes (dict[str, dict[str, str]]): Dicionário que armazena os
            clientes cadastrados, mapeando o ID (str) para os dados do
            cliente ('nome', 'telefone' e 'cpf').

    Returns:
        None: A função modifica o dicionário `clientes` diretamente e exibe
        mensagens de status no console.
    """
    
    while True:
        nome = input("Nome completo: ")
        if nome is None:
            return

        nome = nome.strip()
        if not nome:
            print("ERRO!\nO nome do cliente não pode ficar vazio!")
            continue
        break

    while True:
        telefone = input("Telefone (ex: (24) 99999-1111): ")
        if telefone is None:
            return

        telefone = telefone.strip()
        if not telefone:
            print("ERRO!\nO telefone é obrigatório!")
            continue
        break

    while True:
        entrada_cpf = input("CPF (somente números): ")
        if entrada_cpf is None:
            return

        cpf_limpo = entrada_cpf.strip().replace(".", "").replace("-", "")

        if not cpf_limpo.isdigit() or len(cpf_limpo) != 11:
            print("ERRO!\nO CPF deve conter exatamente 11 dígitos numéricos!")
            continue

        if any(dados["cpf"] == cpf_limpo for dados in clientes.values()):
            print("ERRO!\nJá existe um cliente cadastrado com este CPF!")
            continue

        break

    id_cliente = max(clientes.keys(), default=0) + 1
    clientes[id_cliente] = {
        "nome": nome,
        "telefone": telefone,
        "cpf": cpf_limpo,
    }

    print("SUCESSO!")
    print(f"Cliente cadastrado com sucesso!\nID do cliente: {id_cliente}")

# Início - Rodrigo Jandre
def atribuir_variaveis():
    """Inicializa os dicionários vazios e o catálogo fixo de serviços da oficina."""

    # Dicionários iniciais vazios para armazenar os registros do sistema em memória
    clientes = {}
    veiculos = {}
    servicos = {}

    # Tabela fixa com os serviços oferecidos pela oficina e seus respectivos valores
    catalogo_servicos = {
        "Troca de óleo": 180.00,
        "Alinhamento": 100.00,
        "Balanceamento": 80.00,
        "Revisão completa": 450.00,
        "Pastilhas de freio": 250.00,
        "Diagnóstico eletrônico": 120.00,
    }
    return catalogo_servicos, clientes, servicos, veiculos

def mostrar_menu():
    """Exibe as opções disponíveis no menu principal"""
    print("\n========Menu=========\n")
    print("1-Cadastro de Cliente")
    print("2-Cadastro de Veículo")
    print("3-Registrar Serviço")
    print("4-Listar Veículos")
    print("5-Consultar Serviços")
    print("6-Finalizar Serviço")
    print("7-Faturamento")
    print("0-Sair do sistema\n")
    print("=====================\n")

def limpar_tela():
    """Limpa o terminal de forma compatível com Windows, Linux e macOS."""
    comando = "cls" if os.name == "nt" else "clear"
    subprocess.run(comando, shell=True)

def main():
    """Executa o loop principal do menu, carrega os dados e direciona as opções."""
    # Carrega/desempacota os dicionários do sistema no escopo da função main
    try:
        catalogo_servicos, clientes, servicos, veiculos = import_db()
    except FileNotFoundError:
        catalogo_servicos, clientes, servicos, veiculos = atribuir_variaveis()

    limpar_tela()

    # Mantém o menu ativo continuamente até que o usuário escolha sair ou interrompa
    while True:
        # Exibe as opções disponíveis no menu principal
        mostrar_menu()

        # Lê a opção do usuário e trata entradas inválidas ou interrupção pelo teclado
        try:
            opcoes = int(input("Escolha uma opção: "))
        except ValueError:
            print("\n=== Entrada inválida! === \nDigite apenas uma opção entre 0 e 7.")
            continue
        except KeyboardInterrupt:
            print("\n= Operação cancelada pelo usuário. =")
            break

        # Direciona a execução para a função correspondente à opção numérica escolhida
        match opcoes:
            case 1:
                cadastrar_cliente(clientes)
                input("\nPressione Enter para voltar ao menu...")
                limpar_tela()
            case 2:
                #cadastrar_veiculo()
                print("\n= Cadastrar Veículo =")
            case 3:
                #registrar_servico()
                print("\n= Registrar Serviço =")
            case 4:
                listar_veiculos(veiculos, clientes)
                input("\nPressione Enter para voltar ao menu...")
                limpar_tela()
            case 5:
                consultar_servicos(veiculos, servicos, clientes)
                input("\nPressione Enter para voltar ao menu...")
                limpar_tela()
            case 6:
                finalizar_servico(servicos)
                input("\nPressione Enter para voltar ao menu...")
                limpar_tela()
            case 7:
                relatorio_faturamento(servicos)
                input("\nPressione Enter para voltar ao menu...")
                limpar_tela()
            case 0:
                export_db(catalogo_servicos, clientes, servicos, veiculos)
                print("\n= Sistema encerrado.=")
                break
            case _:
                print("\n== Opção inválida! == \nDigite uma opção entre 0 e 7.")


# Fim - Rodrigo Jandre

# usei apenas como teste, depois irei suprimir
if __name__ == "__main__":
    main()