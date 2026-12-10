# Criar um algoritmo para reserva de assentos em um cinema.
# No nosso exemplo a sala de cinema deverá possuir dez filas com doze assentos totalizando cento e vinte assentos.  

# Obs: O programa deverá funcionar até que for digitado um valor de assento negativo. Depois da finalização do programa, deverá ser exibido a quantidade e o percentual de assentos que foram reservados e não reservados.  
# - Cada assento reservado tem o custo de R$ 25,00.  
# - Exibir o total geral arrecado ao encerrar o programa.
# - No começo do programa todos os assentos deverão ser inicializados com zeros(0).
# - O zero(0) indicará que o assento não foi ocupado.
# - Para reservar um assento digite a linha e a coluna do assento, caso não exista deverá ser criticado.
# - O um(1) indicará que o assento foi ocupado.
# - Após a digitação da linha e coluna, listar todos os assentos para exibir que a leitura dos dados foi preenchida corretamente.
# - Caso o assento já exista deverá ser criticado.  

# O trabalho deverá ser adicionado ao repositório do GitHub.

def mapeamento_cadeiras(fila=10, assentos=12):
    """
    Cria uma matriz representando as fileiras e os assentos de uma sala de cinema.

    Parâmetros:
        fila (int): quantidade de fileiras da sala. Padrão: 10.
        assentos (int): quantidade de assentos por fileira. Padrão: 12.

    Retorno:
        list: matriz com as fileiras e os assentos, inicializados com o valor 0.
    """

    # Inicializa a lista que armazenará o mapeamento da sala
    sala_cinema = []

    # Percorre a quantidade de fileiras
    for fileira in range(fila):

        # Inicializa uma lista para armazenar os assentos da fileira
        fileira = []

        # Percorre a quantidade de assentos
        for assento in range(assentos):

            # Adiciona o valor 0 para representar um assento livre
            fileira.append(0)

        # Adiciona a fileira à matriz da sala de cinema
        sala_cinema.append(fileira)

    # Retorna a matriz com o mapeamento dos assentos
    return sala_cinema

def exibir_sala(sala_cinema):
    """
    Exibe a disposição dos assentos de uma sala de cinema.

    Parâmetros:
        sala_cinema (list): matriz contendo as fileiras e os assentos da sala.
    """

    # Exibe a linha superior do painel
    print(40 * "=")

    # Exibe o título centralizado
    print("OCUPAÇÃO".center(40))

    # Percorre e exibe cada fileira de assentos
    for fileira in sala_cinema:
        print(8 * " ", *fileira)

    # Exibe a linha inferior do painel
    print(40 * "=")
    
def reserva_poltrona(sala_cinema, fileira, poltrona):
    """
    Verifica a existência e a disponibilidade de um assento e realiza a reserva.

    Parâmetros:
        sala_cinema (list): matriz contendo as fileiras e os assentos da sala.
        fileira (int): número da fileira escolhida.
        poltrona (int): número da poltrona escolhida.

    Retorno:
        list: matriz atualizada com a reserva do assento.
    """

    # Mantém a execução dentro da estrutura de tratamento de exceções
    while True:
        try:

            # Verifica se o assento está disponível
            if sala_cinema[fileira - 1][poltrona - 1] == 0:

                # Altera o status do assento para ocupado
                sala_cinema[fileira - 1][poltrona - 1] = 1

                # Exibe a confirmação da reserva
                print(40 * "=")
                print("ASSENTO RESERVADO!".center(40))

            else:

                # Informa que o assento já está ocupado
                print(40 * "=")
                print("ASSENTO OCUPADO!".center(40))
                print("ESCOLHA NOVAMENTE!".center(40))

        # Trata índices inexistentes na matriz
        except IndexError:
            print(40 * "=")
            print("POLTRONA INEXISTENTE!".center(40))
            print("ESCOLHA NOVAMENTE!".center(40))

        # Retorna a matriz da sala de cinema
        return sala_cinema
    
def finalizar(sala_cinema):
    """
    Calcula a ocupação da sala de cinema e apresenta o fechamento das reservas.

    Parâmetros:
        sala_cinema (list): matriz contendo as fileiras e os assentos da sala.

    Retorno:
        None: apenas exibe as estatísticas e o valor arrecadado.
    """

    # Inicializa a contagem de assentos totais
    total_assentos = 0

    # Percorre todas as fileiras e contabiliza os assentos
    for fileira in sala_cinema:
        for i in fileira:
            total_assentos += 1

    # Inicializa a contagem de assentos ocupados
    ocupacao = 0

    # Percorre os assentos e contabiliza os que estão reservados
    for fileira in sala_cinema:
        for i in fileira:
            if i == 1:
                ocupacao += 1

    # Exibe o título do fechamento
    print(40 * "=")
    print("FECHAMENTO".center(40))

    # Exibe o mapeamento atualizado da sala
    exibir_sala(sala_cinema)

    # Exibe a quantidade total de assentos
    print(f'DISPONÍVEL            - {total_assentos} Assentos')

    # Exibe a quantidade e o percentual de assentos reservados
    print(f"RESERVADO     {(ocupacao/total_assentos * 100):5.2f} % - {ocupacao:3} Assento(s)")

    # Exibe a quantidade e o percentual de assentos não reservados
    print(f"NÃO RESERVADO {((total_assentos - ocupacao)/total_assentos * 100):5.2f} % - {total_assentos - ocupacao} Assento(s)")

    # Exibe o separador do fechamento
    print(40 * "-")

    # Calcula e exibe o valor total arrecadado considerando R$ 25,00 por reserva
    print(f"VALOR ARRECADADO R$ {ocupacao * 25:7.2f}".center(40))

    # Exibe a linha final do painel
    print(40 * "=")

def sistema_reserva():
    """
    Inicializa a sala de cinema e gerencia o processo de reservas.

    O sistema solicita ao usuário a fileira e a poltrona desejadas.
    A digitação de um número negativo encerra as reservas e apresenta
    o fechamento da sala.

    Retorno:
        None: executa o fluxo de reservas e exibe as informações na tela.
    """

    # Cria a matriz que representa a sala de cinema
    sala_cinema = mapeamento_cadeiras()

    # Inicia o processo de reservas
    while True:

        # Solicita a fileira desejada
        fileira = int(input("Informe a fileira desejada (1-10): "))

        # Verifica se o usuário deseja encerrar as reservas
        if fileira < 0:

            # Apresenta o fechamento da sala
            finalizar(sala_cinema)
            break

        # Solicita a poltrona desejada
        poltrona = int(input("Informe a poltrona desejada (1-12): "))

        # Verifica se o usuário deseja encerrar as reservas
        if poltrona < 0:

            # Apresenta o fechamento da sala
            finalizar(sala_cinema)
            break

        # Realiza a reserva do assento escolhido
        sala_cinema = reserva_poltrona(sala_cinema, fileira, poltrona)

        # Exibe a situação atualizada da sala
        exibir_sala(sala_cinema)
        
sistema_reserva()