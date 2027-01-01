# Exercício 9: Trocar dois de lugar
#
# Trocar dois itens de lugar aparece em quase todo algoritmo de ordenação.
# Aqui, a primeira linha apaga um dos valores antes de ele ser guardado, e os
# dois lados ficam iguais.
#
# Animação: trocar(["café", "chá", "suco"], 0, 2)

import teste


def trocar(lista, a, b):
    # TODO: depois da primeira linha, o valor que estava em a se perdeu
    lista[a] = lista[b]
    lista[b] = lista[a]
    return lista


teste.igual(trocar(["café", "chá", "suco"], 0, 2), ["suco", "chá", "café"])
teste.igual(trocar([1, 2], 1, 0), [2, 1])
teste.igual(trocar([1, 2], 0, 0), [1, 2])
