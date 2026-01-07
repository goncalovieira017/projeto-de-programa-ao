from utils import read_json, save_json
from validators import validar_matricula, validar_data


def gerir_frota():
    while True:
        veiculos = read_json("data/vehicles.json")
        print("\n--- GESTAO DE FROTA ---")
        print("Matricula  | Marca      | Modelo     | Classe | Estado")
        for v in veiculos:
            print(f"{v['matricula']:<10} | {v['marca']:<10} | {v['modelo']:<10} | {v['id_classe']:<6} | {v['estado']}")

        print("\n1. Adicionar")
        print("2. Editar estado")
        print("3. Remover")
        print("4. Voltar")
        op = input("Opção: ")

        if op == "1":
            mat = input("Matricula (AA-00-AA): ").upper()
            if not validar_matricula(mat):
                print("Matricula inválida.")
                continue

            # Verifica duplicado
            existe = False
            for v in veiculos:
                if v['matricula'] == mat: existe = True
            if existe:
                print("Já existe.")
                continue

            marca = input("Marca: ")
            modelo = input("Modelo: ")
            id_str = input("ID Classe: ")
            if not id_str.isdigit():
                print("ID deve ser numero.")
                continue

            veiculos.append(
                {"matricula": mat, "marca": marca, "modelo": modelo, "id_classe": int(id_str), "estado": "ativo"})
            save_json("data/vehicles.json", veiculos)

        elif op == "2":
            mat = input("Matricula: ")
            for v in veiculos:
                if v['matricula'] == mat:
                    estado = input("Novo estado (ativo/inativo): ")
                    v['estado'] = estado
                    save_json("data/vehicles.json", veiculos)

        elif op == "3":
            mat = input("Matricula a remover: ")
            # Cria lista nova sem aquele carro
            novo_v = []
            for v in veiculos:
                if v['matricula'] != mat:
                    novo_v.append(v)
            save_json("data/vehicles.json", novo_v)

        elif op == "4":
            break


def gerir_classes():
    while True:
        classes = read_json("data/classes.json")
        print("\n--- GESTAO DE CLASSES ---")
        for c in classes:
            print(f"ID: {c['id']} - {c['nome']} - {c['preco_diario']}€")
        print("1. Adicionar | 2. Voltar")
        op = input("Opção: ")

        if op == "1":
            id_str = input("ID: ")
            if not id_str.isdigit(): continue

            nome = input("Nome: ")
            desc = input("Descricao: ")
            preco = input("Preco: ")  # Assumindo que user mete numero certo

            classes.append({"id": int(id_str), "nome": nome, "descricao": desc, "preco_diario": float(preco)})
            save_json("data/classes.json", classes)
        elif op == "2":
            break


def definicoes_gerais():
    defs = read_json("data/definitions.json")
    print(f"\nMax Dias: {defs['max_dias_reserva']}")
    print(f"Descontos: {defs['descontos']}")
    if input("Editar? (S/N): ").upper() == 'S':
        dias = input("Max Dias: ")
        if dias.isdigit():
            defs['max_dias_reserva'] = int(dias)
            save_json("data/definitions.json", defs)
            print("Guardado.")


def extrato_diario():
    data = input("Data (YYYY-MM-DD): ")
    if not validar_data(data): return
    reservas = read_json("data/bookings.json")
    total = 0
    print(f"--- Extrato {data} ---")
    for r in reservas:
        if r['data_inicio'] == data:
            print(f"{r['matricula']} | {r['total']}€")
            total += r['total']
    print(f"Total: {total:.2f}€")
    input("Enter...")


def menu_admin(user):
    while True:
        print(f"\n--- ADMIN: {user['email']} ---")
        print("1. Frota")
        print("2. Classes")
        print("3. Definicoes")
        print("4. Extrato")
        print("5. Sair")
        op = input("Opção: ")
        if op == "1":
            gerir_frota()
        elif op == "2":
            gerir_classes()
        elif op == "3":
            definicoes_gerais()
        elif op == "4":
            extrato_diario()
        elif op == "5":
            break