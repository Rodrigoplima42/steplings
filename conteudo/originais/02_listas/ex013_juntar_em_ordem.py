# Exercício 13: Juntar duas filas
#
# Duas listas já estão em ordem, e queremos uma só, também em ordem. Olhe o
# primeiro de cada uma, pegue o menor e repita.
#
# Quando uma das listas acaba, a outra ainda tem itens, e a função se esquece
# deles.
#
# Animação: juntar([1, 4, 9], [2, 3, 10, 12])

import teste


def juntar(a, b):
    junta = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            junta.append(a[i])
            i += 1
        else:
            junta.append(b[j])
            j += 1
    # TODO: junte também o que sobrou de a, a partir de i, e de b, a partir de j
    return junta


teste.igual(juntar([1, 4, 9], [2, 3, 10, 12]), [1, 2, 3, 4, 9, 10, 12])
teste.igual(juntar([5, 6], [1]), [1, 5, 6])
teste.igual(juntar([], [7, 8]), [7, 8])
teste.igual(juntar([], []), [])
