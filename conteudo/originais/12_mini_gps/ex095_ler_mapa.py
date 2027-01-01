# Exercício 95: Mini GPS 1: ler o mapa
#
# Começa aqui o projeto: um GPS que acha o caminho mais rápido na cidade.
#
# O mapa é um texto, com uma rua por linha:
#
#   Casa - Praça: 4
#
# A função transforma isso no dicionário de vizinhos que o Dijkstra usa. As ruas
# são de mão dupla, mas falta anotar a volta.
#
# Animação: ler(CIDADE)

import teste

CIDADE = """
Casa - Praça: 4
Casa - Escola: 2
Escola - Praça: 1
"""


def ler(texto):
    ruas = {}
    for linha in texto.strip().split("\n"):
        pontas, minutos = linha.split(": ")
        a, b = pontas.split(" - ")
        ruas.setdefault(a, {})[b] = int(minutos)
        # TODO: anote também a volta, de b para a
    return ruas


teste.igual(ler("Casa - Praça: 4"), {"Casa": {"Praça": 4}, "Praça": {"Casa": 4}})
teste.igual(
    ler(CIDADE),
    {
        "Casa": {"Praça": 4, "Escola": 2},
        "Praça": {"Casa": 4, "Escola": 1},
        "Escola": {"Casa": 2, "Praça": 1},
    },
)
