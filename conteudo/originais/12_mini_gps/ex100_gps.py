# Exercício 100: Mini GPS 6: tudo junto
#
# A última peça une as outras: corrige os nomes digitados, tira as ruas fechadas,
# acha a rota e escreve as instruções.
#
# A partida já é corrigida. Falta fazer o mesmo com o destino. Depois disso, o
# GPS está pronto. Parabéns!
#
# Animação: rota(CIDADE, "Casa", "Praia")

from heapq import heappop, heappush

import teste

CIDADE = {
    "Casa": {"Praça": 4, "Escola": 2},
    "Escola": {"Casa": 2, "Praça": 1, "Praia": 9},
    "Praça": {"Casa": 4, "Escola": 1, "Praia": 3},
    "Praia": {"Escola": 9, "Praça": 3},
}


def gps(ruas, partida, destino, fechadas=()):
    partida = quis_dizer(ruas, partida)
    # TODO: corrija também o nome do destino
    achada = rota(abertas(ruas, fechadas), partida, destino)
    if achada is None:
        return f"Não há caminho de {partida} até {destino}."
    minutos, lugares = achada
    return f"{' > '.join(lugares)} ({minutos} min)"


def quis_dizer(lugares, digitado):
    return min(lugares, key=lambda lugar: distancia(lugar, digitado))


def distancia(a, b):
    anterior = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        atual = [i]
        for j in range(1, len(b) + 1):
            trocar = anterior[j - 1] + (a[i - 1] != b[j - 1])
            atual.append(min(anterior[j] + 1, atual[j - 1] + 1, trocar))
        anterior = atual
    return anterior[len(b)]


def abertas(ruas, fechadas):
    sobra = {}
    for lugar in ruas:
        sobra[lugar] = {}
        for vizinho, minutos in ruas[lugar].items():
            if (lugar, vizinho) not in fechadas and (vizinho, lugar) not in fechadas:
                sobra[lugar][vizinho] = minutos
    return sobra


def rota(ruas, partida, destino):
    fila = [(0, partida, [partida])]
    prontos = set()
    while fila:
        tempo, lugar, caminho = heappop(fila)
        if lugar == destino:
            return tempo, caminho
        if lugar in prontos:
            continue
        prontos.add(lugar)
        for vizinho, minutos in ruas[lugar].items():
            heappush(fila, (tempo + minutos, vizinho, caminho + [vizinho]))
    return None


teste.igual(gps(CIDADE, "Casa", "Praia"), "Casa > Escola > Praça > Praia (6 min)")
teste.igual(gps(CIDADE, "Caza", "Prassa"), "Casa > Escola > Praça (3 min)")
obras = [("Escola", "Praça")]
teste.igual(gps(CIDADE, "Casa", "Praiaa", obras), "Casa > Praça > Praia (7 min)")
obras = [("Praia", "Escola"), ("Praia", "Praça")]
teste.igual(gps(CIDADE, "Casa", "Praia", obras), "Não há caminho de Casa até Praia.")
