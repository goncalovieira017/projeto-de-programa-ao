from utils import read_json


def calcular_preco(id_classe, dias):
    """
    Recebe a classe do carro e o numero de dias.
    Devolve o preço diario base e o total com descontos.
    """
    classes = read_json("data/classes.json")
    defs = read_json("data/definitions.json")

    # 1. Descobrir o preço base da classe do carro
    preco_base = 0
    for c in classes:
        if c["id"] == id_classe:
            preco_base = c["preco_diario"]
            break

    if preco_base == 0:
        return 0, 0

    # 2. Ver qual o desconto a aplicar (vem do definitions.json)
    descontos = defs["descontos"]
    percentagem = 0

    if dias <= 3:
        percentagem = descontos["ate_3_dias"]  # 0%
    elif 4 <= dias <= 7:
        percentagem = descontos["de_4_a_7_dias"]  # 10%
    else:
        percentagem = descontos["mais_de_7_dias"]  # 20%

    # 3. Fazer a conta final
    total_sem_desconto = dias * preco_base
    valor_do_desconto = total_sem_desconto * (percentagem / 100)
    total_final = total_sem_desconto - valor_do_desconto

    return preco_base, total_final