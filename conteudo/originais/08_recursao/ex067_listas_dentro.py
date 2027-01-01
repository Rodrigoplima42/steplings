# Exercício 67: Listas dentro de listas
#
# Some todos os números, por mais fundo que estejam:
#
#   [1, [2, 3], [4, [5]]]  dá 15
#
# Se o item é um número, some. Se é uma lista, quem sabe somar uma lista? A
# própria função.
#
# Animação: soma_tudo([1, [2, 3], [4, [5]]])

import teste


def soma_tudo(lista):
    total = 0
    for item in lista:
        if isinstance(item, list):
            total += sum(item)  # TODO: aqui dentro pode haver outras listas
        else:
            total += item
    return total


teste.igual(soma_tudo([1, 2, 3]), 6)
teste.igual(soma_tudo([1, [2, 3]]), 6)
teste.igual(soma_tudo([1, [2, 3], [4, [5]]]), 15)
teste.igual(soma_tudo([[[[7]]]]), 7)
teste.igual(soma_tudo([]), 0)
