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
#     id: {
#       "paciente_id": selecionar_paciente(pacientes),
#       "data": "2026-12-10",
#       "especialidade": "Pediatria",
#       "internacao": False,
#       "status": "Alta"
#     }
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

import os
import subprocess
import time

def limpar_tela():
    """Limpa o terminal de forma compatível com Windows, Linux e macOS."""
    comando = "cls" if os.name == "nt" else "clear"
    subprocess.run(comando, shell=True)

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

# Função para cadastrar um paciente
def cadastrar_paciente(pacientes):
    nome = input("Nome do paciente: ").strip()
    while not nome:
        print("O nome do paciente é obrigatório.")
        nome = input("Nome do paciente: ").strip()

    telefone = input("Telefone: ").strip()

    paciente_id = max(pacientes, default=0) + 1
    pacientes[paciente_id] = {
        "nome": nome,
        "telefone": telefone,
    }
    return paciente_id

# Função para selecionar um paciente
def selecionar_paciente(pacientes):
    if not pacientes:
        print("Nenhum paciente cadastrado. Vamos fazer o primeiro cadastro.")
        return cadastrar_paciente(pacientes)

    print("\nPacientes cadastrados")
    for paciente_id, paciente in pacientes.items():
        print(f"{paciente_id} - {paciente['nome']} | {paciente['telefone']}")

    while True:
        entrada = input("Digite o ID do paciente ou pressione Enter para cadastrar: ").strip()

        if not entrada:
            return cadastrar_paciente(pacientes)

        try:
            paciente_id = int(entrada)
        except ValueError:
            print("Digite um ID numérico.")
            continue

        if paciente_id in pacientes:
            return paciente_id

        print("Paciente não encontrado. Tente novamente.")

def main():
    #as estruturas compartilhadas entre as branches do grupo serão as debaixo
    #listagem_quartos: False = vazio e True = ocupado
    movimento_hospitalar = {}
    listagem_quartos = {
        f"Quarto_{i}": {"Ocupado": False, "id": None} for i in range(1, 21)
    }

    pacientes = {}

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
                print("\n[!] Opção inválida! Escolha um número entre 1 e 6.")
                time.sleep(1.5)

if __name__ == "__main__":
    main()

##