# Exercício 98: Mini GPS 4: o caminho mais rápido
#
# Agora o Dijkstra devolve também por onde ir. Como o ratinho, ele anota de onde
# veio cada lugar. No fim, volta do destino até a partida.
#
# Só que, voltando, o caminho sai de trás para a frente.
#
# Animação: rota(CIDADE, "Casa", "Praia")

from heapq import heappop, heappush

import teste

CIDADE = {
    "Casa": {"Praça": 4, "Escola": 2},
    "Escola": {"Casa": 2, "Praça": 1, "Praia": 9},
    "Praça": {"Casa": 4, "Escola": 1, "Praia": 3},
    "Praia": {"Escola": 9, "Praça": 3},
    "Ilha": {},
}


def rota(ruas, partida, destino):
    """O tempo e os lugares do caminho mais rápido, ou None se não houver."""
    melhor = {partida: 0}
    veio_de = {partida: None}
    fila = [(0, partida)]
    while fila:
        tempo, lugar = heappop(fila)
        if lugar == destino:
            return tempo, voltar(veio_de, destino)
        if tempo > melhor[lugar]:
            continue
        for vizinho, minutos in ruas[lugar].items():
            novo = tempo + minutos
            if novo < melhor.get(vizinho, float("inf")):
                melhor[vizinho] = novo
                veio_de[vizinho] = lugar
                heappush(fila, (novo, vizinho))
    return None


def voltar(veio_de, destino):
    caminho = []
    lugar = destino
    while lugar is not None:
        caminho.append(lugar)
        lugar = veio_de[lugar]
    return caminho  # TODO: ele está do destino para a partida: inverta


teste.igual(rota(CIDADE, "Casa", "Escola"), (2, ["Casa", "Escola"]))
teste.igual(rota(CIDADE, "Casa", "Praia"), (6, ["Casa", "Escola", "Praça", "Praia"]))
teste.igual(rota(CIDADE, "Casa", "Casa"), (0, ["Casa"]))
teste.igual(rota(CIDADE, "Casa", "Ilha"), None)
