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

import os
import subprocess
import time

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
    (quando disponível) e o resumo geral de vagas.
    '''
    ocupados, desocupados = classificar_quartos(listagem_quartos)
    total_quartos = len(listagem_quartos)

    print("\n" + "=" * 54)
    print("            MAPA DE QUARTOS - HOSPITAL XPTO           ")
    print("=" * 54)

    for quarto, dados in listagem_quartos.items():
        nome_quarto = quarto.replace("_", " ")

        if isinstance(dados, dict):
            esta_ocupado = bool(dados.get("Ocupado", False))
            paciente_id = dados.get("id")
        else:
            esta_ocupado = bool(dados)
            paciente_id = None

        if esta_ocupado:
            info_paciente = ""
            if paciente_id is not None:
                info_paciente = f" | ID: {paciente_id}"
                if movimento_hospitalar and paciente_id in movimento_hospitalar:
                    nome_paciente = movimento_hospitalar[paciente_id].get("nome", "")
                    if nome_paciente:
                        info_paciente += f" ({nome_paciente})"
            print(f"  {nome_quarto:<10} -> [ OCUPADO ]{info_paciente}")
        else:
            print(f"  {nome_quarto:<10} -> [  LIVRE  ]")

    print("-" * 54)
    print(f"Total: {total_quartos} | Vagas livres: {len(desocupados)} | Ocupados: {len(ocupados)}")

    vagas_texto = ", ".join(q.replace("_", " ") for q in desocupados) if desocupados else "Nenhuma"
    ocupados_texto = ", ".join(q.replace("_", " ") for q, _ in ocupados) if ocupados else "Nenhum"

    print(f"Quartos livres  : {vagas_texto}")
    print(f"Quartos ocupados: {ocupados_texto}")
    print("=" * 54)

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
                #consulta_ambulatorial()
                print("Consulta Ambulatorial")

            case 2:
                #internacao()
                print("Internação")

            case 3:
                #alta_hospitalar()
                print("Alta Hospitalar")

            case 4:
                listar_quartos(listagem_quartos, movimento_hospitalar)
                input("\nPressione ENTER para voltar ao menu...")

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
