from utils import read_json, save_json
from client import menu_cliente
from admin import menu_admin


def login():
    print("\n--- RENT-A-CAR ---")
    email = input("Email: ").strip()

    users = read_json('data/users.json')

    # Procura utilizador
    for u in users:
        if u['email'] == email:
            if u['tipo'] == 'admin':
                senha = input("Senha: ")
                if senha == u['senha']:
                    return u
                else:
                    print("Senha errada.")
                    return None
            else:
                return u

    # Cria novo cliente se nao existir
    print("Conta nova criada.")
    novo = {"email": email, "tipo": "cliente"}
    users.append(novo)
    save_json('data/users.json', users)
    return novo


def main():
    while True:
        user = login()
        if user:
            if user['tipo'] == 'cliente':
                menu_cliente(user)
            elif user['tipo'] == 'admin':
                menu_admin(user)

        sair = input("Sair do programa? (S/N): ").upper()
        if sair == 'S':
            break


if __name__ == "__main__":
    main()








