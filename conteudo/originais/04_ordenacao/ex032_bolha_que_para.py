# Exercício 32: Já acabou?
#
# Se uma passada inteira não trocou ninguém, a lista está em ordem e dá para
# parar. A função anota se houve troca, mas não usa a anotação.
#
# Animação: ordenar([2, 1, 3, 4, 5])

import teste


def ordenar(lista):
    for passada in range(len(lista)):
        trocou = False
        for i in range(len(lista) - 1 - passada):
            if lista[i] > lista[i + 1]:
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
                trocou = True
        # TODO: se ninguém trocou de lugar nesta passada, devolva a lista
    return lista


teste.igual(ordenar([2, 1, 3, 4, 5]), [1, 2, 3, 4, 5])
teste.igual(ordenar([3, 2, 1]), [1, 2, 3])
teste.igual(ordenar(list(range(200))), list(range(200)))
teste.passos(ordenar(list(range(200))), limite=1_000)
