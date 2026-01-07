from utils import read_json
from datetime import datetime


def verificar_disponibilidade(matricula, data_inicio_str, data_fim_str):

    reservas = read_json("data/bookings.json")


    inicio_nova = datetime.strptime(data_inicio_str, "%Y-%m-%d")
    fim_nova = datetime.strptime(data_fim_str, "%Y-%m-%d")

    for r in reservas:

        if r["matricula"] == matricula:
            inicio_reserva = datetime.strptime(r["data_inicio"], "%Y-%m-%d")
            fim_reserva = datetime.strptime(r["data_fim"], "%Y-%m-%d")


            if not (fim_nova < inicio_reserva or inicio_nova > fim_reserva):
                return False

    return True