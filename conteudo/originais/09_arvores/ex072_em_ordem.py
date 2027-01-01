# Exercício 72: Esquerda, eu, direita
#
# Nesta árvore, os menores ficam à esquerda de cada nó, e os maiores, à direita.
# Para ler os valores em ordem: primeiro tudo o que está à esquerda, depois o
# próprio nó, depois tudo o que está à direita.
#
# A função se põe na frente de todo mundo.
#
# Animação: em_ordem(No(8, No(3, No(1), No(5)), No(9)))

import teste


class No:
    def __init__(self, valor, esquerda=None, direita=None):
        self.valor = valor
        self.esquerda = esquerda
        self.direita = direita


def em_ordem(no):
    if no is None:
        return []
    # TODO: o valor do nó vem entre os dois lados
    return [no.valor] + em_ordem(no.esquerda) + em_ordem(no.direita)


teste.igual(em_ordem(No(8, No(3), No(9))), [3, 8, 9])
teste.igual(em_ordem(No(8, No(3, No(1), No(5)), No(9))), [1, 3, 5, 8, 9])
teste.igual(em_ordem(None), [])
