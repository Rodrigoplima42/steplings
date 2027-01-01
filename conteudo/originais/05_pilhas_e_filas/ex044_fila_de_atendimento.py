# Exercício 44: Quem chegou primeiro
#
# No banco, quem chega primeiro é atendido primeiro. A função usa uma lista e
# tira do começo com pop(0), o que empurra todo mundo uma casa.
#
# O deque é uma lista feita para mexer nas duas pontas. Troque a lista por ele e
# o pop(0) pelo método certo.
#
# Animação: atender(["Ana", "Rui", "Bia"])

from collections import deque

import teste


def atender(chegada):
    fila = list(chegada)  # TODO: use deque aqui e popleft() lá embaixo
    atendidos = []
    while fila:
        atendidos.append(fila.pop(0))
    return atendidos


teste.igual(atender(["Ana", "Rui", "Bia"]), ["Ana", "Rui", "Bia"])
teste.igual(atender([]), [])
teste.igual(len(atender(range(500))), 500)
teste.passos(atender(range(500)), limite=5_000)
