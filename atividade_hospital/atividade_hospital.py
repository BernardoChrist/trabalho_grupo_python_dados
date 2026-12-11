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
#     "Quarto_1": False,
#     "Quarto_2": "True"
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
                #faturamento()
                print("Faturamento")

            case 6:
                print("\nEncerrando o sistema do Hospital XPTO. Até logo!")
                break

            case _:
                print("\nOpção inválida! Escolha um número entre 1 e 6.")

if __name__ == "__main__":
    main()

##