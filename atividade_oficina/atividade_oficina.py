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
#         "motorizacao": "Flex",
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

# Dicionário de clientes criado para testes da função cadastro_veículos
clientes = {
    1: {
        "nome": "João da Silva",
        "telefone": "(24) 99999-1111",
        "cpf": "12345678900"
    },
    2: {
        "nome": "Maria Oliveira",
        "telefone": "(21) 98888-2222",
        "cpf": "98765432111"
    },
    3: {
        "nome": "Carlos Eduardo Souza",
        "telefone": "(11) 97777-3333",
        "cpf": "45678912322"
    }
}

veiculos = {
    "ABC1D23": {
        "codigo_veiculo": 1,
        "id_cliente": 1,
        "marca": "Fiat",
        "modelo": "Uno",
        "motorizacao": "Flex",
        "ano": "2015"
    }
}
import tkinter as tk
from tkinter import messagebox, simpledialog


def input_popup(titulo, mensagem, tipo=str):
    # Garante que a primeira linha tenha pelo menos 65 caracteres para manter a largura
    linhas = mensagem.split("\n")
    linhas[0] = linhas[0].ljust(65)
    mensagem_formatada = "\n".join(linhas)

    janela = tk.Tk()
    janela.withdraw()

    # Calcula a altura base (90px) + ~20px para cada linha extra
    qtd_linhas = len(linhas)
    altura = 90 + ((qtd_linhas - 1) * 20)

    def definir_tamanho():
        for filho in janela.winfo_children():
            filho.geometry(f"285x{altura}")

    # 15ms dá tempo suficiente para o Tkinter criar o diálogo antes de redimensionar
    janela.after(15, definir_tamanho)

    resposta = simpledialog.askstring(title=titulo, prompt=mensagem_formatada)
    janela.destroy()

    if resposta is not None:
        return tipo(resposta)
    return None


def msg_popup(titulo, mensagem):
    mensagem = mensagem.ljust(65)
    # Cria e esconde a janela principal em branco do tkinter
    janela = tk.Tk()
    janela.withdraw()

    # Abre o pop-up exibindo apenas a mensagem e o botão OK
    messagebox.showinfo(title=titulo, message=mensagem)

    # Fecha a janela oculta da memória
    janela.destroy()


def confirmar_acao(mensagem):
    """Lê uma resposta de confirmação (s/n) via popup e retorna True para sim e False para não."""
    while True:
        resposta = input_popup(
            "Confirmação",
            f"{mensagem}\nDigite 's' para sim ou 'n' para não:",
            str,
        )
        if resposta is None:
            return False

        resposta = resposta.strip().lower()
        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "nao", "não"):
            return False

        msg_popup("Resposta inválida", "Digite 's' para sim ou 'n' para não.")


def cadastro_veiculos(veiculos, clientes):
    msg_popup("Cadastro de Veículos", "Vamos cadastrar um veículo na nossa oficina.")

    # Validar se o dicionário de clientes está vazio, caso vazio, retornar para a função main
    if not clientes:
        msg_popup(
            "Sem clientes cadastrados",
            "Infelizmente não será possivel fazer o cadastro.\nNão possui cliente cadastrado para vincularmos ao veículo.\n\nCadastre um cliente e retorne para cadastrar um veículo.",
        )
        return

    try:
        while True:
            # 1. Validação do CPF e busca do cliente
            while True:
                entrada_cpf = input_popup(
                    "Proprietário do Veículo",
                    "Digite o CPF do proprietário do veículo que será cadastrado:",
                    str,
                )
                if entrada_cpf is None:
                    if confirmar_acao("Deseja cancelar o cadastro de veículo?"):
                        return
                    continue

                cpf_cliente_informado = (
                    entrada_cpf.strip()
                    .replace(".", "")
                    .replace("-", "")
                )

                if not cpf_cliente_informado.isdigit():
                    msg_popup("CPF inválido", "Não é permitido letras e simbolos, tente novamente.")
                    continue

                if len(cpf_cliente_informado) != 11:
                    msg_popup("CPF inválido", "O CPF informado não possui os 11 números, tente novamente.")
                    continue

                id_cliente_encontrado = None
                try:
                    for id_cliente, dados_cliente in clientes.items():
                        if dados_cliente["cpf"] == cpf_cliente_informado:
                            id_cliente_encontrado = id_cliente
                            break
                except KeyError:
                    msg_popup("Erro nos dados", "Chave 'cpf' não encontrada em clientes.")
                    return

                if id_cliente_encontrado is None:
                    msg_popup("Cliente não encontrado", "Cliente não encontrado com esse CPF.")
                    if not confirmar_acao("Deseja tentar outro CPF? (s/n):"):
                        return
                    continue

                try:
                    nome_cliente = clientes[id_cliente_encontrado]["nome"]
                except KeyError:
                    msg_popup("Erro nos dados", "Chave 'nome' não encontrada no cliente.")
                    return

                msg_popup("Cliente encontrado", f"Cliente encontrado: {nome_cliente} (ID {id_cliente_encontrado})")
                break

            # 2. Validação da placa do veículo
            while True:
                entrada_placa = input_popup(
                    "Placa do Veículo",
                    "Informe a placa do veículo para prossegirmos com o cadastro:",
                    str,
                )
                if entrada_placa is None:
                    if confirmar_acao("Deseja cancelar o cadastro de veículo?"):
                        return
                    continue

                placa_informada = (
                    entrada_placa.strip()
                    .replace(".", "")
                    .replace("-", "")
                    .upper()
                )

                if len(placa_informada) != 7:
                    msg_popup("Placa inválida", "A placa informada não possui os 7 digitos, tente novamente.")
                    continue

                if placa_informada in veiculos:
                    msg_popup("Placa duplicada", f"O veículo com a placa {placa_informada} já foi cadastrado. Tente outra placa")
                    continue

                break

            # 3. Campos do veículo
            msg_popup(
                "Dados do Veículo",
                f"Cadastro do veículo para a placa {placa_informada}.\nPreencha com os seguintes dados:",
            )

            while True:
                entrada_marca = input_popup("Marca do Veículo", "Marca do veículo:", str)
                if entrada_marca is None:
                    if confirmar_acao("Deseja cancelar o cadastro de veículo?"):
                        return
                    continue

                marca_informada = entrada_marca.strip().title()
                if not marca_informada:
                    msg_popup("Campo obrigatório", "A marca não pode ficar vazia.")
                    continue
                if len(marca_informada) < 2:
                    msg_popup("Valor inválido", "A marca deve ter pelo menos 2 caracteres.")
                    continue
                break

            while True:
                entrada_modelo = input_popup("Modelo do Veículo", "Modelo do veículo:", str)
                if entrada_modelo is None:
                    if confirmar_acao("Deseja cancelar o cadastro de veículo?"):
                        return
                    continue

                modelo_informado = entrada_modelo.strip().title()
                if not modelo_informado:
                    msg_popup("Campo obrigatório", "O modelo não pode ficar vazio.")
                    continue
                if len(modelo_informado) < 2:
                    msg_popup("Valor inválido", "O modelo deve ter pelo menos 2 caracteres.")
                    continue
                break

            while True:
                entrada_motorizacao = input_popup(
                    "Motorização do Veículo",
                    "Motorização do veículo (Flex, Gasolina, Álcool, GNV, 1.0...):",
                    str,
                )
                if entrada_motorizacao is None:
                    if confirmar_acao("Deseja cancelar o cadastro de veículo?"):
                        return
                    continue

                motorizacao_informada = entrada_motorizacao.strip().title()
                if not motorizacao_informada:
                    msg_popup("Campo obrigatório", "A motorização não pode ficar vazia.")
                    continue
                if len(motorizacao_informada) < 2:
                    msg_popup("Valor inválido", "A motorização deve ter pelo menos 2 caracteres.")
                    continue
                break

            while True:
                entrada_ano = input_popup("Ano do Veículo", "Ano do veículo:", str)
                if entrada_ano is None:
                    if confirmar_acao("Deseja cancelar o cadastro de veículo?"):
                        return
                    continue

                ano_veiculo_informado = entrada_ano.strip()
                if not ano_veiculo_informado:
                    msg_popup("Campo obrigatório", "O ano não pode ficar vazio.")
                    continue
                if len(ano_veiculo_informado) != 4:
                    msg_popup("Ano inválido", "Informe o ano com 4 dígitos (ex.: 2020).")
                    continue

                try:
                    ano_num = int(ano_veiculo_informado)
                except ValueError:
                    msg_popup("Ano inválido", "Digite apenas números válidos no ano do veículo.")
                    continue

                if ano_num < 1900 or ano_num > 2027:
                    msg_popup("Ano inválido", "Ano fora da faixa válida (1900 a 2027).")
                    continue
                break

            # 4. Geração do código sequencial e salvamento em veiculos
            try:
                if veiculos:
                    proximo_codigo = max(dados["codigo_veiculo"] for dados in veiculos.values()) + 1
                else:
                    proximo_codigo = 1
            except KeyError:
                msg_popup("Erro nos dados", "Chave 'codigo_veiculo' não encontrada em veículos.")
                return

            veiculos[placa_informada] = {
                "codigo_veiculo": proximo_codigo,
                "id_cliente": id_cliente_encontrado,
                "marca": marca_informada,
                "modelo": modelo_informado,
                "motorizacao": motorizacao_informada,
                "ano": ano_veiculo_informado,
            }

            msg_popup("Sucesso", f"Veículo {placa_informada} cadastrado com sucesso (Código {proximo_codigo})!")

            if not confirmar_acao("Deseja cadastrar outro veículo? (s/n):"):
                return

    except KeyboardInterrupt:
        msg_popup("Interrompido", "Cadastro de veículo interrompido pelo usuário. Retornando ao menu...")
        return


cadastro_veiculos(veiculos, clientes)