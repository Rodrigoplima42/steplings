# Exercício 36: Ordenar pelo pivô
#
# O quicksort escolhe um item, o pivô, separa os menores e os maiores e ordena
# cada lado do mesmo jeito.
#
# Aqui, quando há valores repetidos, eles somem da resposta.
#
# Animação: ordenar([5, 2, 8, 5, 1])

import teste


def ordenar(lista):
    if len(lista) <= 1:
        return lista
    pivo = lista[len(lista) // 2]
    menores = [n for n in lista if n < pivo]
    iguais = [pivo]  # TODO: pode haver mais de um igual ao pivô
    maiores = [n for n in lista if n > pivo]
    return ordenar(menores) + iguais + ordenar(maiores)


teste.igual(ordenar([5, 2, 8, 1]), [1, 2, 5, 8])
teste.igual(ordenar([5, 2, 8, 5, 1]), [1, 2, 5, 5, 8])
teste.igual(ordenar([7, 7, 7]), [7, 7, 7])
teste.igual(ordenar([]), [])
