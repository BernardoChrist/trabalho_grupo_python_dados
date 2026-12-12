# cadastro
# movimento_hospitalar -> movimento_hospitalar

# internacao
# movimento_hospitalar -> movimento_hospitalar
# lista_quartos -> lista_quartos

# (Rodrigo)
# alta
# movimento_hospitalar -> movimento_hospitalar
# movimento_financeiro -> movimento_financeiro
# listagem_quartos -> listagem_quartos

# (Fabiano)
# faturamento
# movimento_financeiro -> Relatório

# (Kevin)
# listar quartos
# listagem_quartos -> Print Mapa


# movimento_hospitalar = {
#     atendimento_id: {
#       "nome": "",
#       "telefone": "",
#       "data": "2026-12-10",
#       "especialidade": "Pediatria",
#       "internacao": False,
#       "status": "Em Atendimento"
#     }
# }

# movimento_financeiro = {
#     {id: {"especialidade": "Pediatria",
#           "internação": False}
#     }
    
# }

# listagem_quartos = {
#     "Quarto_1": {"Ocupado": False, id:""},
#     "Quarto_2": {"Ocupado": True, id:""}
# }

import os
import subprocess
import time
from datetime import date
from rich import console
from rich.table import Table

console = console.Console()

def limpar_tela():
    """Limpa o terminal de forma compatível com Windows, Linux e macOS."""
    comando = "cls" if os.name == "nt" else "clear"
    subprocess.run(comando, shell=True)

# -> KEVIN: Inicio

def classificar_quartos(listagem_quartos: dict) -> tuple[list[tuple[str, object]], list[str]]:
    '''
    Separa os quartos em ocupados e desocupados a partir do dicionário compartilhado.
    Retorna uma tupla no formato: (lista_ocupados, lista_desocupados).
    '''
    ocupados = []
    desocupados = []

    for quarto, dados in listagem_quartos.items():
        if isinstance(dados, dict):
            esta_ocupado = bool(dados.get("Ocupado", False))
            paciente_id = dados.get("id")
        else:
            # adicionando um fallback por via das duvidas
            esta_ocupado = bool(dados)
            paciente_id = None

        if esta_ocupado:
            ocupados.append((quarto, paciente_id))
        else:
            desocupados.append(quarto)

    return ocupados, desocupados


def listar_quartos(listagem_quartos: dict, movimento_hospitalar: dict | None = None) -> None:
    '''
    Exibe o mapa visual dos 20 quartos (Livres e Ocupados), o paciente vinculado
    (quando disponível) e o resumo geral de vagas no padrão visual dos relatórios.
    '''
    ocupados, desocupados = classificar_quartos(listagem_quartos)
    total_quartos = len(listagem_quartos)
    largura = 161
    interna = largura - 2

    print("\n" + "=" * largura)
    print("|" + "MAPA DE QUARTOS - HOSPITAL XPTO".center(interna) + "|")
    print("=" * largura)
    print("|" + "LISTAGEM GERAL".center(interna) + "|")
    print("-" * largura)

    # -> Exibição
    print(
        "|"
        + "QUARTO".center(18)
        + " | "
        + "STATUS".center(18)
        + " | "
        + "ID PACIENTE".center(16)
        + " | "
        + "PACIENTE / DETALHES".center(98)
        + "|"
    )
    print("-" * largura)

    for quarto, dados in listagem_quartos.items():
        nome_quarto = quarto.replace("_", " ")

        if isinstance(dados, dict):
            esta_ocupado = bool(dados.get("Ocupado", False))
            paciente_id = dados.get("id")
        else:
            esta_ocupado = bool(dados)
            paciente_id = None

        if esta_ocupado:
            status_texto = "OCUPADO"
            id_texto = str(paciente_id) if paciente_id is not None else "-"
            detalhe_paciente = "Ocupado (sem ID vinculado)"

            if paciente_id is not None:
                detalhe_paciente = f"Atendimento #{paciente_id}"
                if movimento_hospitalar and paciente_id in movimento_hospitalar:
                    nome_paciente = movimento_hospitalar[paciente_id].get("nome", "")
                    especialidade = movimento_hospitalar[paciente_id].get("especialidade", "")
                    if nome_paciente and especialidade:
                        detalhe_paciente = f"{nome_paciente} ({especialidade})"
                    elif nome_paciente:
                        detalhe_paciente = nome_paciente
        else:
            status_texto = "LIVRE"
            id_texto = "-"
            detalhe_paciente = "Disponível para internação"

        print(
            "|"
            + nome_quarto.center(18)
            + " | "
            + status_texto.center(18)
            + " | "
            + id_texto.center(16)
            + " | "
            + detalhe_paciente.center(98)
            + "|"
        )

    print("=" * largura)

    # Resumo

    print("\n" + "=" * largura)
    print("|" + "RESUMO DE OCUPAÇÃO".center(interna) + "|")
    print("=" * largura)

    print("|" + f"{'Total de Quartos:'.rjust(32)} {str(total_quartos).rjust(15)} |".rjust(interna + 1))
    print("|" + f"{'Vagas Livres:'.rjust(32)} {str(len(desocupados)).rjust(15)} |".rjust(interna + 1))
    print("|" + f"{'Quartos Ocupados:'.rjust(32)} {str(len(ocupados)).rjust(15)} |".rjust(interna + 1))
    print("=" * largura)

# -> Kevin: Final da minha parte

def exibir_menu():
    
    print("\n" + "=" * 32)
    print("      HOSPITAL XPTO      ")
    print("=" * 32)
    print("\n============= Menu =============")
    print("1 - Consulta Ambulatorial")
    print("2 - Internação")
    print("3 - Alta Hospitalar")
    print("4 - Listar Quartos")
    print("5 - Faturamento")
    print("6 - Sair do Programa")
    print("=" * 32)

def consulta_ambulatorial(movimento_hospitalar):
    if movimento_hospitalar:
        limpar_tela()
        tabela = Table(
            title_style="bold",
            title="PACIENTES COM ATENDIMENTO REGISTRADO",
            header_style="bold green",
            border_style="bright_black",
            show_lines=True,
        )

        tabela.add_column("NOME", justify="center")
        tabela.add_column("TELEFONE", justify="center")

        for atendimento_id, atendimento in movimento_hospitalar.items():
            tabela.add_row(atendimento["nome"].title(), atendimento["telefone"])

        console.print(tabela)
    else:
        print("\nNenhum atendimento registrado.")

    nome = input("Nome do paciente: ").strip()
    while not nome:
        print("O nome do paciente é obrigatório.")
        nome = input("Nome do paciente: ").strip()

    telefone = input("Telefone: ").strip()
    while not (telefone.isdigit() and len(telefone) == 11):
        print("Telefone inválido. Digite apenas 11 digitos numéricos.")
        telefone = input("Telefone: ").strip()

    especialidade = input("Especialidade da consulta: ").strip()

    while not especialidade:
        print("A especialidade da consulta é obrigatória.")
        especialidade = input("Especialidade da consulta: ").strip()

    atendimento_id = max(movimento_hospitalar, default=0) + 1

    movimento_hospitalar[atendimento_id] = {
        "nome": nome,
        "telefone": telefone,
        "data": date.today().isoformat(),
        "especialidade": especialidade,
        "internacao": False,
        "status": "Em Atendimento",
    }

    limpar_tela()

    tabela = Table(
        title="Atendimento registrado",
        title_style="bold",
        header_style="bold green",
        border_style="bright_black"
    )
    tabela.add_column("ID DO ATENDIMENTO", style="bold cyan")
    tabela.add_column("PACIENTE", justify="center")
    tabela.add_column("ESPECIALIDADE", justify="center")
    tabela.add_row(str(atendimento_id), nome.title(), especialidade.title())

    console.print(tabela)

    return atendimento_id

LARGURA_MENU = 161
LARGURA_INTERNA = LARGURA_MENU - 2


def exibir_cabecalho(titulo, subtitulo=None, preencher_topo=True):
    print("\n" + "=" * LARGURA_MENU)
    print("|" + titulo.center(LARGURA_INTERNA) + "|")
    if subtitulo:
        print("=" * LARGURA_MENU if preencher_topo else "-" * LARGURA_MENU)
        print("|" + subtitulo.center(LARGURA_INTERNA) + "|")
    print("=" * LARGURA_MENU)
    print()


def exibir_aviso(mensagem):
    print("\n" + "-" * LARGURA_MENU)
    print("|" + f" {mensagem}".ljust(LARGURA_INTERNA) + "|")
    print("-" * LARGURA_MENU + "\n")


def menu_internacao():
    exibir_cabecalho("INTERNACAO", "MENU", preencher_topo=True)
    print("-" * LARGURA_MENU)
    print("|" + " 1 - INTERNAR NOVO PACIENTE".ljust(LARGURA_INTERNA) + "|")
    print("|" + " 2 - INTERNAR PACIENTE CADASTRADO".ljust(LARGURA_INTERNA) + "|")
    print("|" + " 3 - RETORNAR AO MENU PRINCIPAL".ljust(LARGURA_INTERNA) + "|")
    print("=" * LARGURA_MENU)
    print()


def formatar_valor_tabela(valor):
    if isinstance(valor, bool):
        return "Sim" if valor else "Não"
    if isinstance(valor, float):
        return f"R$ {valor:6,.2f}"
    return str(valor)


def imprimir_tabela_pacientes(pacientes_disponiveis):
    colunas = [
        ("ID", 6),
        ("NOME", 22),
        ("TELEFONE", 18),
        ("DATA", 14),
        ("ESPECIALIDADE", 18),
        ("INTERNACAO", 14),
        ("STATUS", 18),
    ]

    exibir_cabecalho("PACIENTES DISPONIVEIS PARA INTERNACAO")

    linha_cabecalho = "|" + "ID".center(colunas[0][1])
    for titulo, largura in colunas[1:]:
        linha_cabecalho += " | " + titulo.center(largura)
    print(linha_cabecalho)
    print("-" * LARGURA_MENU)

    chaves = ["nome", "telefone", "data", "especialidade", "internacao", "status"]
    for id_paciente_item, dados in pacientes_disponiveis:
        linha_dados = "|" + str(id_paciente_item).center(colunas[0][1])
        for chave, (_, largura) in zip(chaves, colunas[1:]):
            valor_formatado = formatar_valor_tabela(dados.get(chave, ""))
            linha_dados += " | " + valor_formatado.center(largura)
        print(linha_dados)

    print("=" * LARGURA_MENU)
    print()


def cadastrar_paciente_internacao(movimento_hospitalar):
    exibir_cabecalho("CADASTRO PARA INTERNACAO")
    nome = input("Nome do paciente: ").strip()
    if not nome:
        exibir_aviso("Erro: o nome do paciente não pode ser vazio.")
        return None

    telefone = input("Telefone do paciente: ").strip()
    data = input("Data da internação: ").strip()

    novo_id = max(movimento_hospitalar.keys(), default=0) + 1
    movimento_hospitalar[novo_id] = {
        "nome": nome,
        "telefone": telefone,
        "data": data,
        "especialidade": "",
        "internacao": False,
        "status": "Em Atendimento",
    }
    return novo_id


def selecionar_paciente_cadastrado(movimento_hospitalar):
    if not movimento_hospitalar:
        exibir_aviso("Nenhum paciente cadastrado no sistema.")
        return None

    disponiveis = [
        (id_item, dados)
        for id_item, dados in movimento_hospitalar.items()
        if not dados.get("internacao", False)
    ]
    ids_disponiveis = {id_item for id_item, _ in disponiveis}

    if not ids_disponiveis:
        exibir_aviso("Todos os pacientes cadastrados já estão internados.")
        return None

    imprimir_tabela_pacientes(disponiveis)

    try:
        escolha = int(input("Digite o ID do paciente: "))
    except ValueError:
        exibir_aviso("ID de paciente inválido! Digite um número inteiro.")
        return None

    if escolha not in ids_disponiveis:
        exibir_aviso("ID de paciente inválido ou já internado!")
        return None

    return escolha


def escolher_quarto_disponivel(listagem_quartos):
    tem_quarto_livre = any(not q["Ocupado"] for q in listagem_quartos.values())
    if not tem_quarto_livre:
        exibir_aviso("Não há quartos disponíveis no momento!")
        return None

    exibir_cabecalho("ESCOLHA DE QUARTO")
    while True:
        try:
            numero_quarto = int(input("Qual quarto o paciente quer? (1 a 20): "))
        except ValueError:
            exibir_aviso("Entrada inválida! Digite um número entre 1 e 20.")
            continue

        if numero_quarto < 1 or numero_quarto > 20:
            exibir_aviso("Número de quarto inválido! Digite um número entre 1 e 20.")
            continue

        chave_quarto = f"Quarto_{numero_quarto}"
        if not listagem_quartos[chave_quarto]["Ocupado"]:
            return numero_quarto

        exibir_aviso("Quarto Ocupado! Escolha outro quarto.")


def internacao(movimento_hospitalar, listagem_quartos):
    menu_internacao()

    try:
        opcao = int(input("Escolha uma opção (1 a 3): "))
    except ValueError:
        exibir_aviso("Opção inválida! Digite um número de 1 a 3.")
        return

    if opcao == 1:
        id_paciente = cadastrar_paciente_internacao(movimento_hospitalar)
        if id_paciente is None:
            return
    elif opcao == 2:
        id_paciente = selecionar_paciente_cadastrado(movimento_hospitalar)
        if id_paciente is None:
            return
    elif opcao == 3:
        exibir_aviso("Retornando ao menu principal...")
        return
    else:
        exibir_aviso("Opção inválida! Retornando ao menu principal...")
        return

    numero_quarto = escolher_quarto_disponivel(listagem_quartos)
    if numero_quarto is None:
        return

    chave_quarto = f"Quarto_{numero_quarto}"
    listagem_quartos[chave_quarto]["Ocupado"] = True
    listagem_quartos[chave_quarto]["id"] = id_paciente

    paciente = movimento_hospitalar[id_paciente]
    paciente["internacao"] = True
    paciente["status"] = "Em Atendimento"
    if not paciente.get("data"):
        paciente["data"] = input("Data da internação: ").strip()

    exibir_aviso("Quarto reservado com sucesso!")

# FATURAMENTO
def menu_faturamento():
    print("\n" + "=" * 161)
    print("|" + "FATURAMENTO".center(159) + "|")
    print("=" * 161)
    print("|" + "MENU".center(159) + "|")
    print("-" * 161)
    print("|" + " 1 - RELATÓRIO: ATENDIMENTOS FATURADOS".ljust(159) + "|")
    print("|" + " 2 - RELATÓRIO: ATENDIMENTOS EM ABERTO (A FATURAR)".ljust(159) + "|")
    print("|" + " 3 - RELATÓRIO: CONSOLIDADO".ljust(159) + "|")
    print("|" + " 4 - RETORNAR AO MENU PRINCIPAL".ljust(159) + "|")
    print("=" * 161)
    print()
    
def calculos_faturamento(movimento_hospitalar):
    
    movimento_financeiro = movimento_hospitalar
    
    consulta_geral = 120.00
    consulta_pediatrica = 150.00
    internacao = 500.00

    for paciente in movimento_financeiro:
        movimento = movimento_hospitalar[paciente]
        especialidade = movimento["especialidade"].strip().lower()

        if especialidade == "pediatria":
            valor_consulta = consulta_pediatrica
        elif especialidade == "":
            valor_consulta = 0.0
        else:
            valor_consulta = consulta_geral

        valor_internacao = internacao if movimento["internacao"] else 0.0

        movimento.update(
            {"Valor_consulta": valor_consulta, "Valos_internacao": valor_internacao}
        )
        
        fechamento = {
        "consultas_faturadas": 0,
        "consultas_a_faturar": 0,
        "internacoes_faturadas": 0,
        "internacoes_a_faturar": 0,
        "total_consultas_faturado": 0.0,
        "total_consultas_a_faturar": 0.0,
        "total_internacoes_faturado": 0.0,
        "total_internacoes_a_faturar": 0.0,
        "total_internacoes_a_faturar": 0.0,
        "atendimentos_total": 0.0,
        "faturamento_total": 0.0,
    }
    
    for movimento in movimento_hospitalar.values():
        faturado = movimento["status"].strip().lower() == "liberado"

        if movimento["Valor_consulta"] > 0:
            if faturado:
                fechamento["consultas_faturadas"] += 1
                fechamento["total_consultas_faturado"] += movimento["Valor_consulta"]
            else:
                fechamento["consultas_a_faturar"] += 1
                fechamento["total_consultas_a_faturar"] += movimento["Valor_consulta"]

        if movimento["internacao"]:
            if faturado:
                fechamento["internacoes_faturadas"] += 1
                fechamento["total_internacoes_faturado"] += movimento["Valos_internacao"]
            else:
                fechamento["internacoes_a_faturar"] += 1
                fechamento["total_internacoes_a_faturar"] += movimento["Valos_internacao"]
        
        fechamento["atendimentos_totais"] = (fechamento["consultas_faturadas"] + fechamento["consultas_a_faturar"]
        + fechamento["internacoes_faturadas"] + fechamento["internacoes_a_faturar"])
        
        fechamento["faturamento_total"] = (
        fechamento["total_consultas_faturado"] + fechamento["total_consultas_a_faturar"]
        + fechamento["total_internacoes_faturado"] + fechamento["total_internacoes_a_faturar"])

    return(movimento_financeiro, fechamento)

def imprimir_relatorio(movimento_financeiro, fechamento, status=None):
    if status == "Em Atendimento":
        print("\n" + "=" * 161)
        print("|" + "RELATÓRIO: ATENDIMENTOS EM ABERTO (A FATURAR)".center(159) + "|")
        print("=" * 161)  
    elif status == "Liberado":
        print("\n" + "=" * 161)
        print("|" + "RELATÓRIO: ATENDIMENTOS FATURADOS".center(159) + "|")
        print("=" * 161)
    else:
        print("\n" + "=" * 161)
        print("|" + "RELATÓRIO: CONSOLIDADO".center(159) + "|")
        print("=" * 161)
        
    print("|" + f"{'ID'}".center(6), end=" | ")
    for chave in next(iter(movimento_financeiro.values())).keys():
        titulo = chave.replace("_", " ").upper()
        print(f"{titulo}".center(16), end=" | ")
    print("\n")
    
    for id, atendimento in movimento_financeiro.items():
        if status is None or atendimento["status"] == status:
            print("|" + str(id).center(6), end=" | ")
            for chave, valor in atendimento.items():
                if isinstance(valor, bool):
                    item = "Sim" if valor else "Não"
                elif isinstance(valor, float):
                    item = f"R$ {valor:6,.2f}"
                else:
                    item = str(valor)
                print(item.center(16), end=" | ")
            print("\n")
    print("=" * 161)
    
    print("\n" + "=" * 161)
    print("|" + "RESUMO DE FECHAMENTO".center(159) + "|")
    print("=" * 161)  
    
    if status == "Em Atendimento":
        print("|" + f"{'Consultas a Faturar:'.rjust(32)}"
            f" {str(fechamento['consultas_a_faturar']).rjust(15)} |".rjust(160))
        print("|" + f"{'Internações a Faturar:'.rjust(32)}"
            f" {str(fechamento['internacoes_a_faturar']).rjust(15)} |".rjust(160))

        print("|" + ("-" * 48 + "|").rjust(160))

        print("|" + f"{'Total Consultas a Faturar:'.rjust(32)}"
            f" {f'R$ {fechamento["total_consultas_a_faturar"]:,.2f} |'.rjust(15)}".rjust(160))
        print("|" + f"{'Total Internações a Faturar:'.rjust(32)}"
            f" {f'R$ {fechamento["total_internacoes_a_faturar"]:,.2f} |'.rjust(15)}".rjust(160))

        print("=" * 161)
    elif status == "Liberado":
        print("|" + f"{'Consultas Faturadas:'.rjust(32)}"
            f" {str(fechamento['consultas_faturadas']).rjust(15)} |".rjust(160))
        print(f"|" + f"{'Internações Faturadas:'.rjust(32)}"
            f" {str(fechamento['internacoes_faturadas']).rjust(15)} |".rjust(160))

        print("|" + ("-" * 48 + "|").rjust(160))

        print("|" + f"{'Valor Total Consultas Faturado:'.rjust(32)}"
            f" {f'R$ {fechamento["total_consultas_faturado"]:,.2f} |'.rjust(15)}".rjust(160))
        print("|" + f"{'Valor Total Internações Faturado:'.rjust(32)}"
            f" {f'R$ {fechamento["total_internacoes_faturado"]:,.2f} |'.rjust(15)}".rjust(160))

        print("=" * 161)
    else:
        print(f"{'Atendimentos Totais:'.rjust(32)}"
            f" {str(fechamento['atendimentos_totais']).rjust(15)}".rjust(160))
        print("|" + ("-" * 48 + "|").rjust(160))
        print(f"{'Faturamento Total:'.rjust(32)}"
            f" {f'R$ {fechamento["faturamento_total"]:,.2f}'.rjust(15)}".rjust(160))
        
        print("=" * 161)

def faturamento(movimento_hospitalar):
    try:
        movimento_finaneiro, fechamento = calculos_faturamento(movimento_hospitalar)
    except UnboundLocalError:
        print("\nNão existem atendimentos cadastrados para gerar relatórios.")
        print("Retornando ao Menu Principal.")
        time.sleep(3)
        return
    
    while True:
        menu_faturamento()
        try:
            opcao_usuario = int(input("\nEscolha uma opção do Menu: "))
            match opcao_usuario:
                case 1:
                    imprimir_relatorio(movimento_finaneiro, fechamento, status="Liberado")
                    input("\nPressione Enter para voltar ao menu...")
                    limpar_tela()
                case 2:
                    imprimir_relatorio(movimento_finaneiro, fechamento, status="Em Atendimento")
                    input("\nPressione Enter para voltar ao menu...")
                    limpar_tela()
                case 3:
                    imprimir_relatorio(movimento_finaneiro, fechamento)
                    input("\nPressione Enter para voltar ao menu...")
                    limpar_tela()
                case 4:
                    return
                case _:
                    print("\nEntrada inválida! Digite apenas o número da opção (1 a 4).")
        except ValueError:
            print("\nEntrada inválida! Digite apenas o número da opção (1 a 4).")
            continue

# Função para registrar alta hospitalar, liberar quarto e permitir novos registros
def alta_hospitalar(movimento_hospitalar, listagem_quartos):
    
    # Verifica se existem atendimentos cadastrados
    if not movimento_hospitalar:
        print("\nNão existe atendimento cadastrado.")
        print("Retornando ao Menu Principal.")
        time.sleep(3)
        return movimento_hospitalar, listagem_quartos
    
    while True:
        # Lê e valida o ID digitado até encontrar um paciente cadastrado
        while True:
            try:
                id_paciente = int(input("\nDigite ID do paciente: "))
                if id_paciente not in movimento_hospitalar:
                    raise KeyError
                break
            except ValueError:
                print("ID inválido! Digite um ID válido.")
            except KeyError:
                print("ID não cadastrado!")

        paciente = movimento_hospitalar[id_paciente]

        # Trata o status e exibe os dados apenas quando uma nova alta é registrada
        if paciente["status"] == "Liberado":
            print("Paciente já teve alta!")
        elif paciente["status"] == "Em Atendimento":
            paciente["status"] = "Liberado"

            if paciente["internacao"]:
                for quarto, dados in listagem_quartos.items():
                    if dados["id"] == id_paciente:
                        dados["Ocupado"] = False
                        dados["id"] = ""

            print("Alta registrada!")

            print(f"\n--- Dados do paciente {id_paciente} ---")
            for campo, informacao in paciente.items():
                if campo == "internacao":
                    informacao_exibida = "Sim" if informacao else "Não"
                else:
                    informacao_exibida = informacao
                print(f"{campo}: {informacao_exibida}")
        else:
            print(f"Status atual não permite alta direta: {paciente['status']}")

        # Pergunta se deseja realizar outro registro de alta
        while True:
            continuar = input("\nDeseja registrar outra alta? (s/n): ").strip().lower()
            if continuar in ("s", "n"):
                break
            print("Digite 's' para sim ou 'n' para não.")

        if continuar == "n":
            return movimento_hospitalar, listagem_quartos

def main():
    #as estruturas compartilhadas entre as branches do grupo serão as debaixo
    #listagem_quartos: False = vazio e True = ocupado
    movimento_hospitalar = {}
    listagem_quartos = {
        f"Quarto_{i}": {"Ocupado": False, "id": None} for i in range(1, 21)
    }

    while True:
        limpar_tela()
        exibir_menu()

        try:
            opcao_usuario = int(input("Escolha uma opção: "))
        except ValueError:
            print("\n[!] Entrada inválida! Digite apenas um número entre 1 e 6.")
            time.sleep(2)
            continue
        except (KeyboardInterrupt, EOFError):
            print("\n\nInterrupção detectada. Encerrando o sistema do Hospital XPTO...")
            time.sleep(1.5)
            break

        match opcao_usuario:
            case 1:
                consulta_ambulatorial(movimento_hospitalar)
                input("\nPressione Enter para voltar ao menu...")

            case 2:
                internacao(movimento_hospitalar, listagem_quartos)
                input("\nPressione Enter para voltar ao menu...")

            case 3:
                movimento_hospitalar, listagem_quartos = alta_hospitalar(movimento_hospitalar, listagem_quartos)
            case 4:
                listar_quartos(listagem_quartos, movimento_hospitalar)
                input("\nPressione ENTER para voltar ao menu...")

            case 5:
                faturamento(movimento_hospitalar)

            case 6:
                print("\nEncerrando o sistema do Hospital XPTO. Até logo!")
                break

            case _:
                print("\n[!] Opção inválida! Escolha um número entre 1 e 6.")
                time.sleep(1.5)

if __name__ == "__main__":
    main()
    