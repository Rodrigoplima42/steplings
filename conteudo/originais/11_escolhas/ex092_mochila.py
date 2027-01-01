# Exercício 92: A mochila
#
# Você tem uma mochila que aguenta um certo peso e objetos com peso e valor. Cada
# objeto vai inteiro ou fica. Qual o maior valor possível?
#
# Para cada objeto há duas opções: deixar, e o melhor continua o mesmo, ou levar,
# e ganhar o valor dele mais o melhor com o peso que sobra. A função sempre leva.
#
# Animação: mochila([(2, 3), (3, 4), (4, 8)], 5)

import teste


def mochila(objetos, limite):
    """Cada objeto é uma tupla: (peso, valor)."""
    melhor = [0] * (limite + 1)  # melhor[p]: o maior valor com peso até p
    for peso, valor in objetos:
        for p in range(limite, peso - 1, -1):
            levando = melhor[p - peso] + valor
            melhor[p] = levando  # TODO: fique com o maior entre deixar e levar
    return melhor[limite]


teste.igual(mochila([(2, 3)], 5), 3)
teste.igual(mochila([(4, 8), (2, 3), (3, 4)], 5), 8)
teste.igual(mochila([(2, 3), (3, 4), (4, 8)], 5), 8)
teste.igual(mochila([(2, 3), (3, 4), (4, 5)], 7), 9)
teste.igual(mochila([(9, 100)], 5), 0)
