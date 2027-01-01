# Exercício 86: O caminho mais rápido
#
# Agora cada estrada tem um tempo. O caminho com menos estradas pode não ser o
# mais rápido.
#
# O algoritmo atende sempre o lugar mais perto do início que ainda não foi
# atendido. Para cada vizinho, vê se passar por ali é melhor do que o que já se
# sabia. O tempo novo está mal calculado.
#
# Animação: tempos({"A": {"B": 5, "C": 1}, "C": {"B": 2}, "B": {}}, "A")

from heapq import heappop, heappush

import teste


def tempos(estradas, inicio):
    melhor = {inicio: 0}
    fila = [(0, inicio)]
    while fila:
        tempo, lugar = heappop(fila)
        if tempo > melhor[lugar]:
            continue  # já se achou um caminho melhor para cá
        for vizinho, minutos in estradas[lugar].items():
            novo = minutos  # TODO: conte também o tempo para chegar até este lugar
            if novo < melhor.get(vizinho, float("inf")):
                melhor[vizinho] = novo
                heappush(fila, (novo, vizinho))
    return melhor


teste.igual(tempos({"A": {"B": 5}, "B": {}}, "A"), {"A": 0, "B": 5})
teste.igual(tempos({"A": {"B": 5, "C": 1}, "C": {"B": 2}, "B": {}}, "A"), {"A": 0, "B": 3, "C": 1})
mapa = {"A": {"B": 4, "C": 1}, "B": {"D": 1}, "C": {"B": 2, "D": 7}, "D": {}}
teste.igual(tempos(mapa, "A"), {"A": 0, "B": 3, "C": 1, "D": 4})
