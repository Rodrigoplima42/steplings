# Exercício 71: A altura da árvore
#
# Em uma árvore, cada nó tem até dois filhos: um à esquerda e um à direita. A
# altura é a quantidade de andares.
#
#         8
#       3   9
#      1             altura 3
#
# A altura de um nó é 1 mais a do filho mais alto. A função só olha o lado
# esquerdo.
#
# Animação: altura(No(8, No(3), No(9, None, No(10))))

import teste


class No:
    def __init__(self, valor, esquerda=None, direita=None):
        self.valor = valor
        self.esquerda = esquerda
        self.direita = direita


def altura(no):
    if no is None:
        return 0
    return 1 + altura(no.esquerda)  # TODO: e se o lado direito for mais alto?


teste.igual(altura(None), 0)
teste.igual(altura(No(8)), 1)
teste.igual(altura(No(8, No(3, No(1)), No(9))), 3)
teste.igual(altura(No(8, No(3), No(9, None, No(10)))), 3)
