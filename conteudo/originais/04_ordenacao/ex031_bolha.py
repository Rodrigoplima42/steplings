# Exercício 31: As maiores sobem
#
# Na ordenação por bolha, cada um olha o vizinho da direita. Se estão fora de
# ordem, trocam de lugar. A cada passada, o maior chega ao fim, como uma bolha
# que sobe.
#
# Esta função põe os maiores na frente.
#
# Animação: ordenar([5, 1, 4, 2])

import teste


def ordenar(lista):
    for passada in range(len(lista)):
        for i in range(len(lista) - 1 - passada):
            if lista[i] < lista[i + 1]:  # TODO: quando eles estão fora de ordem?
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
    return lista


teste.igual(ordenar([5, 1, 4, 2]), [1, 2, 4, 5])
teste.igual(ordenar([1, 2, 3]), [1, 2, 3])
teste.igual(ordenar([2, 2, 1]), [1, 2, 2])
teste.igual(ordenar([]), [])
