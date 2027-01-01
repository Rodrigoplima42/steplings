# Exercício 39: Ordene uma vez só
#
# Cada jogador quer saber em que lugar ficou. A função ordena todos os pontos de
# novo para cada um.
#
# A ordem é a mesma para todos. Faça o trabalho caro uma vez só.
#
# Animação: lugares([50, 90, 70])

import teste


def lugares(pontos):
    """O lugar de cada jogador, sem empates: [50, 90, 70] vira [3, 1, 2]."""
    lugar = {}
    resposta = []
    for p in pontos:
        em_ordem = sorted(pontos, reverse=True)  # TODO: tire daqui de dentro
        for i in range(len(em_ordem)):
            lugar[em_ordem[i]] = i + 1
        resposta.append(lugar[p])
    return resposta


teste.igual(lugares([50, 90, 70]), [3, 1, 2])
teste.igual(lugares([10]), [1])

torneio = list(range(200))
teste.igual(lugares(torneio)[0], 200)
teste.passos(lugares(torneio), limite=5_000)
