# Exercício 76: É mesmo uma árvore de busca?
#
# Não basta cada filho estar do lado certo do pai. Aqui, o 6 está à direita do
# 3, mas não poderia estar à esquerda do 5:
#
#         5
#       3   8
#         6
#
# Cada nó tem limites: ao descer para a esquerda, o máximo passa a ser o valor do
# nó. Ao descer para a direita, o mínimo passa a ser ele. Um dos dois está
# errado.
#
# Animação: de_busca(No(5, No(3, None, No(6)), No(8)))

import teste


class No:
    def __init__(self, valor, esquerda=None, direita=None):
        self.valor = valor
        self.esquerda = esquerda
        self.direita = direita


def de_busca(no, minimo=float("-inf"), maximo=float("inf")):
    if no is None:
        return True
    if not minimo < no.valor < maximo:
        return False
    esquerda_certa = de_busca(no.esquerda, minimo, maximo)  # TODO: qual é o máximo aqui?
    direita_certa = de_busca(no.direita, no.valor, maximo)
    return esquerda_certa and direita_certa


teste.igual(de_busca(No(5, No(3), No(8))), True)
teste.igual(de_busca(No(5, No(7), No(8))), False)
teste.igual(de_busca(No(5, No(3, None, No(6)), No(8))), False)
teste.igual(de_busca(No(5, No(3, None, No(4)), No(8))), True)
teste.igual(de_busca(None), True)
