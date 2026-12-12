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
