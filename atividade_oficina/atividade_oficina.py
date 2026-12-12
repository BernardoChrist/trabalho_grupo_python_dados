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

# --- FUNÇÕES QUE IMPORTAM E EXPORTAM O BANCO DE DADOS ---

def import_db():
    """Importa os dados dos arquivos JSON da pasta 'assets' para o sistema.

    Lê os arquivos do catálogo de serviços, clientes, ordens de serviço e veículos,
    convertendo automaticamente as chaves principais de texto para inteiros nos
    dicionários indexados por ID numérico.

    Returns:
        tuple[dict, dict, dict, dict]: Uma tupla contendo os quatro dicionários
        carregados na seguinte ordem:
            - catalogo_servicos (dict): Serviços padrão indexados por ID (int).
            - clientes (dict): Dados cadastrais dos clientes indexados por ID (int).
            - servicos (dict): Ordens de serviço indexadas por ID (int).
            - veiculos (dict): Veículos cadastrados indexados pela placa (str).

    Raises:
        FileNotFoundError: Se algum dos arquivos JSON não for encontrado na pasta 'assets'.
        json.JSONDecodeError: Se algum arquivo JSON estiver vazio ou com sintaxe inválida.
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
        dir_asset = f"{diretorio}/assets/{nome_arquivo}"
        print(dir_asset)
        
        with open(dir_asset, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            
            if nome_arquivo != "veiculos.json":
                dados = {int(chave): valor for chave, valor in dados.items()}
                
            banco_dados.append(dados)

    return banco_dados

def export_db(catalogo_servicos, clientes, servicos, veiculos):
    """Exporta e sobrescreve os dicionários do sistema em arquivos JSON na pasta 'assets'.

    Serializa os dados em memória de cada entidade da oficina mecânica e grava
    nos respectivos arquivos JSON, mantendo a codificação UTF-8 e indentação
    legível.

    Args:
        catalogo_servicos (dict): Dicionário contendo os serviços padrão do catálogo.
        clientes (dict): Dicionário com os dados cadastrais dos clientes.
        servicos (dict): Dicionário com o registro das ordens de serviço.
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
    diretorio = Path(__file__).resolve().parent

    for nome_arquivo, dados in arquivos:
        dir_asset = f"{diretorio}/assets/{nome_arquivo}"

        with open(dir_asset, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=2)


# ----- RODAR NA MAIN -----
import json
from pathlib import Path


catalogo_servicos, clientes, servicos, veiculos = import_db()