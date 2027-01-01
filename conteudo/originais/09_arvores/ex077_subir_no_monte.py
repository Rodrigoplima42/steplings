# Exercício 77: O menor sobe
#
# Um heap é uma árvore em que cada pai é menor que os filhos. O menor de todos
# está sempre no alto. E ela cabe em uma lista comum:
#
#   posição do pai de i: (i - 1) // 2
#
# Um item novo entra no fim e sobe, trocando com o pai enquanto for menor que
# ele. A conta do pai está errada.
#
# Animação: por([1, 4, 3, 9], 2)

import teste


def por(monte, item):
    monte.append(item)
    i = len(monte) - 1
    while i > 0:
        pai = i - 1  # TODO: use a conta do enunciado
        if monte[pai] <= monte[i]:
            break
        monte[pai], monte[i] = monte[i], monte[pai]
        i = pai
    return monte


teste.igual(por([1, 4, 3, 9], 2), [1, 2, 3, 9, 4])
teste.igual(por([5], 3), [3, 5])
teste.igual(por([], 7), [7])

teste.igual(por(list(range(1, 1001)), 0)[0], 0)
teste.passos(por(list(range(1, 1001)), 0), limite=200)
