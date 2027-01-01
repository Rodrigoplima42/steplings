# Exercício 10: Duas pontas que se encontram
#
# Para inverter uma lista sem criar outra, troque o primeiro com o último, o
# segundo com o penúltimo, e assim por diante até o meio.
#
# A função passa do meio e destroca tudo.
#
# Animação: inverter([1, 2, 3, 4, 5])

import teste


def inverter(lista):
    esquerda = 0
    direita = len(lista) - 1
    while esquerda < len(lista):  # TODO: pare quando as pontas se encontrarem
        lista[esquerda], lista[direita] = lista[direita], lista[esquerda]
        esquerda += 1
        direita -= 1
    return lista


teste.igual(inverter([1, 2, 3, 4, 5]), [5, 4, 3, 2, 1])
teste.igual(inverter(["a", "b"]), ["b", "a"])
teste.igual(inverter([]), [])
