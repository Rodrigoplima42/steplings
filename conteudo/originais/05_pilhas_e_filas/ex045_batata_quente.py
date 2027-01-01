# Exercício 45: Batata quente
#
# As crianças estão em roda. A batata passa de mão em mão e, depois de n passadas,
# quem está com ela sai. A última que sobra vence.
#
# Passar a batata é tirar a criança do começo da fila e pô-la no fim. A função
# tira, mas não põe de volta.
#
# Animação: vencedor(["Ana", "Rui", "Bia", "Leo"], 2)

from collections import deque

import teste


def vencedor(criancas, passadas):
    roda = deque(criancas)
    while len(roda) > 1:
        for _ in range(passadas):
            crianca = roda.popleft()
            # TODO: ela passou a batata e volta para o fim da roda
        roda.popleft()  # quem ficou com a batata sai
    return roda[0]


teste.igual(vencedor(["Ana", "Rui", "Bia", "Leo"], 2), "Ana")
teste.igual(vencedor(["Ana", "Rui"], 1), "Ana")
teste.igual(vencedor(["Ana"], 5), "Ana")
teste.igual(vencedor(["Ana", "Rui", "Bia"], 3), "Rui")
