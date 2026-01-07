from datetime import datetime
from utils import read_json, save_json
from validators import validar_data
from availability import verificar_disponibilidade
from pricing import calcular_preco


def nova_reserva(user):
    print("\n--- EFETUAR RESERVA ---")

    # 1. Carregar viaturas e mostrar apenas as ativas
    veiculos = read_json("data/vehicles.json")
    disponiveis = []

    print(f"{'Matricula':<10} | {'Marca':<10} | {'Modelo':<10}")
    print("-" * 35)

    for v in veiculos:
        if v['estado'] == 'ativo':
            disponiveis.append(v)
            print(f"{v['matricula']:<10} | {v['marca']:<10} | {v['modelo']:<10}")

    if not disponiveis:
        print("Não há viaturas disponíveis de momento.")
        return

    # 2. Pedir Matricula (com repetição até acertar)
    viatura_escolhida = None
    while True:
        mat = input("\nViatura (Matricula): ").strip()

        # Procura a matricula na lista de disponiveis
        for v in disponiveis:
            if v['matricula'] == mat:
                viatura_escolhida = v
                break

        if viatura_escolhida:
            break  # Encontrou, sai do loop
        else:
            print("Erro: Matrícula não encontrada ou inativa. Tente novamente.")

    # 3. Pedir Data Inicio (com repetição e aviso)
    d_inicio = ""
    while True:
        d_inicio = input("Data Inicio (YYYY-MM-DD): ").strip()
        if validar_data(d_inicio):
            break  # Está valida, sai do loop
        else:
            print("Erro: Formato inválido.")
            print("Exemplo correto: 2025-02-01 (Ano-Mês-Dia)")

    # 4. Pedir Data Fim (com repetição e aviso)
    d_fim = ""
    while True:
        d_fim = input("Data Fim (YYYY-MM-DD): ").strip()
        if validar_data(d_fim):
            break
        else:
            print("Erro: Formato inválido.")
            print("Exemplo correto: 2025-02-05")

    # 5. Verifica se Data Fim é depois da Data Inicio
    if d_inicio > d_fim:
        print("\nErro: A data de fim tem de ser depois da data de início.")
        return

    # 6. Calcular numero de dias
    dt_ini = datetime.strptime(d_inicio, "%Y-%m-%d")
    dt_fim = datetime.strptime(d_fim, "%Y-%m-%d")
    dias = (dt_fim - dt_ini).days + 1  # +1 para contar o dia de hoje

    # [cite_start]Verificar maximo de dias (definitions.json) [cite: 50]
    defs = read_json("data/definitions.json")
    max_dias = defs["max_dias_reserva"]

    if dias > max_dias:
        print(f"\nErro: O limite máximo são {max_dias} dias. Tentou reservar {dias}.")
        return

    # 7. Verificar disponibilidade (bookings.json)
    if verificar_disponibilidade(viatura_escolhida['matricula'], d_inicio, d_fim) == False:
        print("\nErro: Essa viatura já está ocupada nessas datas.")
        return

    # 8. Calcular Preço (classes.json e definitions.json)
    preco_dia, total = calcular_preco(viatura_escolhida['id_classe'], dias)

    # 9. Mostrar Resumo (Igual à Figura 7 do enunciado)
    print("\nCALCULO:")
    print(f"Viatura: {viatura_escolhida['marca']} {viatura_escolhida['modelo']}")
    print(f"Preco Diario: {preco_dia:.2f} EUR")
    print(f"Total Dias: {dias}")
    print(f"TOTAL: {total:.2f} EUR")

    # 10. Confirmar e Gravar
    conf = input("\n[S] Confirmar Reserva? ").upper()
    if conf == "S":
        reservas = read_json("data/bookings.json")
        nova_reserva = {
            "email": user["email"],
            "matricula": viatura_escolhida['matricula'],
            "data_inicio": d_inicio,
            "data_fim": d_fim,
            "dias": dias,
            "preco_diario": preco_dia,
            "total": total
        }
        reservas.append(nova_reserva)
        save_json("data/bookings.json", reservas)
        print("Reserva confirmada com sucesso!")
    else:
        print("Operação cancelada.")


def consultar_historico(user):
    print(f"\n--- HISTÓRICO DE: {user['email']} ---")
    reservas = read_json("data/bookings.json")

    # Filtrar apenas as reservas deste cliente
    minhas_reservas = []
    for r in reservas:
        if r['email'] == user['email']:
            minhas_reservas.append(r)

    # [cite_start]Ordenar por data (Opcional, mas pedido no enunciado) [cite: 141]
    # Usa lambda para ordenar pela chave 'data_inicio'
    minhas_reservas.sort(key=lambda x: x['data_inicio'])

    if not minhas_reservas:
        print("Ainda não tem reservas.")
    else:
        print(f"{'Data':<12} | {'Matricula':<10} | {'Total':<10}")
        print("-" * 35)
        for r in minhas_reservas:
            print(f"{r['data_inicio']:<12} | {r['matricula']:<10} | {r['total']:.2f}€")

    input("\nPressione Enter para voltar...")


def menu_cliente(user):
    while True:
        print(f"\n--- MENU CLIENTE ({user['email']}) ---")
        print("1. Efetuar nova reserva")
        print("2. Consultar historico de reservas")
        print("3. Logout (Sair)")

        op = input("Opção: ")

        if op == "1":
            nova_reserva(user)
        elif op == "2":
            consultar_historico(user)
        elif op == "3":
            break
        else:
            print("Opção inválida.")