# Exercício 27: A lista girada
#
# Uma lista em ordem foi girada: os primeiros foram parar no fim.
#
#   [1, 2, 3, 4, 5]   ->   [4, 5, 1, 2, 3]
#
# Onde está o menor? Compare o item do meio com o do fim. Se o do meio é maior,
# a quebra está entre eles, e o menor fica à direita.
#
# Animação: menor([4, 5, 6, 7, 1, 2, 3])

import teste


def menor(lista):
    inicio = 0
    fim = len(lista) - 1
    while inicio < fim:
        meio = (inicio + fim) // 2
        if lista[meio] > lista[inicio]:  # TODO: compare com o item do fim
            inicio = meio + 1
        else:
            fim = meio
    return lista[inicio]


teste.igual(menor([4, 5, 6, 7, 1, 2, 3]), 1)
teste.igual(menor([1, 2, 3, 4, 5]), 1)
teste.igual(menor([5, 1, 2, 3, 4]), 1)
teste.igual(menor([2, 1]), 1)

grande = list(range(700, 1000)) + list(range(700))
teste.igual(menor(grande), 0)
teste.passos(menor(grande), limite=100)
