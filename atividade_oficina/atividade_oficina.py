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

# usei apenas como teste, depois irei suprimir
if __name__ == "__main__":

    clientes_teste = {
        1: {
            "nome": "João da Silva",
            "telefone": "(24) 99999-1111",
            "cpf": "123.456.789-00",
        }
    }

    veiculos_teste = {
        "ABC1D23": {
            "codigo_veiculo": 1,
            "id_cliente": 1,
            "marca": "Fiat",
            "modelo": "Uno",
            "ano": 2020,
        }
    }

    servicos_teste = {
        1: {
            "placa": "ABC1D23",
            "descricao": "Troca de óleo",
            "valor": 180.00,
            "data_entrada": "11/12/2026",
            "data_conclusao": None,
            "status": "Em andamento",
        }
    }

    listar_veiculos(veiculos_teste, clientes_teste)
    consultar_servicos(veiculos_teste, servicos_teste, clientes_teste)

    # -> Kevin: Fim. Só to colocando porque não sei se voces tem gitlens nas suas ide's.