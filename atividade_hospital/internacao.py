def internacao(quartos, paciente, controle_internacoes):
   
    if not paciente.get("nome", "").strip():
        print("Erro: nome do paciente não pode ser vazio.")
        return False

    entrada = input("Digite o número do quarto (1 a 20): ").strip()
    if not entrada.isdigit():
        print("Número de quarto inválido! Digite um valor entre 1 e 20.")
        return False

    numero_quarto = int(entrada)
    if numero_quarto < 1 or numero_quarto > 20:
        print("Número de quarto inválido! Escolha entre 1 e 20.")
        return False

    quarto = quartos[numero_quarto - 1]

    if quarto["disponivel"]:
        quarto["disponivel"] = False
        quarto["paciente"] = {
            "nome": paciente["nome"].strip(),
            "telefone": paciente["telefone"],
            "data": paciente["data"],
        }
        controle_internacoes["pacientes_internados"] += 1
        controle_internacoes["total_internacoes"] += 1
        controle_internacoes["total_faturado"] += 500.00
        print("Quarto reservado com sucesso!")
        return True
    else:
        print("Quarto Ocupado!")
        return False