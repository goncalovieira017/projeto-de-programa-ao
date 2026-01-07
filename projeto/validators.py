def validar_data(data_str):
    """
    Verifica se a data é valida (YYYY-MM-DD) sem usar try/except.
    """
    # 1. Verifica o tamanho (tem de ter 10 letras: 2025-01-01)
    if len(data_str) != 10:
        return False

    # 2. Verifica se os traços (-) estao no sitio certo
    if data_str[4] != '-' or data_str[7] != '-':
        return False

    # 3. Parte a data em 3 bocados
    partes = data_str.split('-')
    if len(partes) != 3:
        return False

    ano = partes[0]
    mes = partes[1]
    dia = partes[2]

    # 4. Verifica se sao todos numeros
    if not (ano.isdigit() and mes.isdigit() and dia.isdigit()):
        return False

    # 5. Verifica se os numeros fazem sentido
    m = int(mes)
    d = int(dia)

    if m < 1 or m > 12:
        return False
    if d < 1 or d > 31:
        return False

    return True


def validar_matricula(matricula):
    """
    Verifica formato XX-XX-XX
    """
    # 1. Verifica tamanho (8 caracteres)
    if len(matricula) != 8:
        return False

    # 2. Verifica traços
    if matricula[2] != '-' or matricula[5] != '-':
        return False

    # 3. Verifica se as partes sao letras ou numeros
    partes = matricula.split('-')  # Fica com lista [XX, XX, XX]

    if len(partes) != 3:
        return False

    p1 = partes[0]
    p2 = partes[1]
    p3 = partes[2]

    # Cada parte tem de ter 2 caracteres
    if len(p1) != 2 or len(p2) != 2 or len(p3) != 2:
        return False

    # Verifica se sao letras ou numeros (isalnum)
    if not (p1.isalnum() and p2.isalnum() and p3.isalnum()):
        return False

    return True