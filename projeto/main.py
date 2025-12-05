from client import menu_cliente
from utils import read_json,save_json


def login():
    users= read_json('data/users.json')
    email=input("enter your email")
    for user in users:
        if user['email'] == email:
            return user, user['tipo']

    new_user = {
        "email":email,
        "tipo":"cliente"
    }


    users.append(new_user)
    save_json('data/users.json', users)
    print("conta criada com sucesso!")
    return new_user, "cliente"


def menu_admin(user):
    print("1. gestao de frota(viaturas")


while True:
    current_user, user_type = login()
    if current_user is None:
        continue
    if user_type == 'cliente':
        menu_cliente(current_user)
    else:
        menu_admin(current_user)








