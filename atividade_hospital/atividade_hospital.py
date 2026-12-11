#Aqui ficará o código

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

    while True:

        exibir_menu()

        try:
            opcao_usuario = int(input("\nEscolha uma opção do Menu: "))
        except ValueError:
            print("\nEntrada inválida! Digite apenas o número da opção (1 a 6).")
            continue

        match opcao_usuario:
            case 1:
                #vamos utilizar a função criada para esse fim
                print("Consulta Ambulatorial")

            case 2:
                #vamos utilizar a função criada para esse fim
                print("Internação")

            case 3:
                #vamos utilizar a função criada para esse fim
                print("Alta Hospitalar")

            case 4:
                #vamos utilizar a função criada para esse fim
                print("Listar Quartos")

            case 5:
                #vamos utilizar a função criada para esse fim
                print("Faturamento")

            case 6:
                print("\nEncerrando o sistema do Hospital XPTO. Até logo!")
                break

            case _:
                print("\nOpção inválida! Escolha um número entre 1 e 6.")

if __name__ == "__main__":
    main()