# Exercício 22: O primeiro dos iguais
#
# Em uma lista em ordem com valores repetidos, queremos a primeira posição em
# que o procurado aparece.
#
# A busca binária acha um deles, mas não necessariamente o primeiro. Quando
# achar, guarde a posição e continue procurando à esquerda.
#
# Animação: primeira([1, 4, 4, 4, 9], 4)

import teste


def primeira(lista, procurado):
    inicio = 0
    fim = len(lista) - 1
    achada = -1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] < procurado:
            inicio = meio + 1
        elif lista[meio] > procurado:
            fim = meio - 1
        else:
            achada = meio
            break  # TODO: em vez de parar, continue só com o que está à esquerda
    return achada


teste.igual(primeira([1, 4, 4, 4, 9], 4), 1)
teste.igual(primeira([4, 4, 4], 4), 0)
teste.igual(primeira([1, 2, 3], 3), 2)
teste.igual(primeira([1, 2, 3], 7), -1)
teste.igual(primeira([5] * 1000, 5), 0)
teste.passos(primeira([5] * 1000, 5), limite=120)
