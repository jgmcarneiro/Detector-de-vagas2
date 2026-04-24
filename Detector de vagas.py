import random
import time

#
vagas = {
    "A1": 0, "A2": 0, "A3": 0,
    "B1": 0, "B2": 0, "B3": 0
}

def atualizar_vagas():

    for vaga in vagas:
        vagas[vaga] = random.choice([0, 1])

def mostrar_vagas():
    print("\n--- Status do Estacionamento ---")
    for vaga, status in vagas.items():
        estado = "Livre" if status == 0 else "Ocupada"
        print(f"{vaga}: {estado}")

def sugerir_vaga():

    livres = [vaga for vaga, status in vagas.items() if status == 0]

    if livres:
        return livres[0]
    else:
        return None


while True:
    atualizar_vagas()
    mostrar_vagas()

    sugestao = sugerir_vaga()

    if sugestao:
        print(f"\n Melhor vaga disponível: {sugestao}")
    else:
        print("\n Estacionamento lotado")

    time.sleep(2)