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