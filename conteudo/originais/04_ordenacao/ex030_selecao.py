# Exercício 30: Ordenar escolhendo o menor
#
# Ache o menor da lista e ponha-o na primeira posição. Depois ache o menor do
# que sobrou e ponha-o na segunda. E assim até o fim.
#
# A função já acha o menor. Falta colocá-lo no lugar.
#
# Animação: ordenar([5, 2, 9, 1])

import teste


def ordenar(lista):
    for i in range(len(lista)):
        menor = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[menor]:
                menor = j
        # TODO: troque de lugar os itens das posições i e menor
    return lista


teste.igual(ordenar([5, 2, 9, 1]), [1, 2, 5, 9])
teste.igual(ordenar([3, 3, 1]), [1, 3, 3])
teste.igual(ordenar(["uva", "caju", "manga"]), ["caju", "manga", "uva"])
teste.igual(ordenar([]), [])
