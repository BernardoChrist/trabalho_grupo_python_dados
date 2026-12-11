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

# listar quartos
# listagem_quartos -> Print Mapa

# movimento_hospitalar = {
#     id: {"nome": "Fulano",
#          "telefone": "(55) 555-2323",
#          "data": "2026-12-10",
#          "especialidade": "Pediatria",
#          "internacao": False,
#          "status": "Alta"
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

def exibir_menu():
    
    print("\n" + "=" * 25)
    print("      HOSPITAL XPTO      ")
    print("=" * 25)
    print("\n=== Menu ===")
    print("1 - Consulta Ambulatorial")
    print("2 - Internação")
    print("3 - Alta Hospitalar")
    print("4 - Listar Quartos")
    print("5 - Faturamento")
    print("6 - Sair do Programa")


def main():
    #as estruturas compartilhadas entre as branches do grupo serão as debaixo
    #listagem_quartos: False = vazio e True = ocupado
    movimento_hospitalar = {}
    movimento_financeiro = {}
    listagem_quartos = {f"Quarto_{i}": False for i in range(1, 21)}

    while True:

        exibir_menu()

        try:
            opcao_usuario = int(input("\nEscolha uma opção do Menu: "))
        except ValueError:
            print("\nEntrada inválida! Digite apenas o número da opção (1 a 6).")
            continue

        match opcao_usuario:
            case 1:
                #consulta_ambulatorial()
                print("Consulta Ambulatorial")

            case 2:
                #internacao()
                print("Internação")

            case 3:
                #alta_hospitalar()
                print("Alta Hospitalar")

            case 4:
                #listar_quartos()
                print("Listar Quartos")

            case 5:
                faturamento(movimento_hospitalar)

            case 6:
                print("\nEncerrando o sistema do Hospital XPTO. Até logo!")
                break

            case _:
                print("\nOpção inválida! Escolha um número entre 1 e 6.")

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
    for chave in next(iter(movimento_hospitalar.values())).keys():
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
    movimento_finaneiro, fechamento = calculos_faturamento(movimento_hospitalar)
    
    while True:
        menu_faturamento()
        try:
            opcao_usuario = int(input("\nEscolha uma opção do Menu: "))
            match opcao_usuario:
                case 1:
                    imprimir_relatorio(movimento_finaneiro, fechamento, status="Liberado")
                case 2:
                    imprimir_relatorio(movimento_finaneiro, fechamento, status="Em Atendimento")
                case 3:
                    imprimir_relatorio(movimento_finaneiro, fechamento)
                case 4:
                    main()
                case _:
                    print("\nEntrada inválida! Digite apenas o número da opção (1 ou 2).")
        except ValueError:
            print("\nEntrada inválida! Digite apenas o número da opção (1 ou 2).")
            continue



if __name__ == "__main__":
    main()