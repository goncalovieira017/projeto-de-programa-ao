from utils import read_json


def login():
    users= read_json('data/users.json')
    email=input("enter your email")
    for user in users:
        if user['email'] == email:
            return user, user['tipo']

while True:
    current_user, user_type = login()
    if current_user is None:
        continue
    if user_type == 'cliente':
        menu_cliente(current_user)
    else:
        menu_admin(current_user)








