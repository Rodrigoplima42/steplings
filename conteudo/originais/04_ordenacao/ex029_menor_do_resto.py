# Exercício 29: Achar o menor a partir daqui
#
# O próximo exercício vai ordenar uma lista escolhendo sempre o menor. Esta
# função faz a metade do trabalho: diz a posição do menor item, da posição
# inicio em diante.
#
# Ela compara tudo, mas nunca guarda o que achou.
#
# Animação: posicao_do_menor([2, 9, 5, 3, 7], 1)

import teste


def posicao_do_menor(lista, inicio):
    menor = inicio
    for i in range(inicio + 1, len(lista)):
        if lista[i] < lista[menor]:
            pass  # TODO: guarde em menor a posição do novo menor
    return menor


teste.igual(posicao_do_menor([2, 9, 5, 3, 7], 1), 3)
teste.igual(posicao_do_menor([2, 9, 5, 3, 7], 0), 0)
teste.igual(posicao_do_menor([4, 1], 0), 1)
teste.igual(posicao_do_menor([4, 1], 1), 1)
