# Exercício 75: Pendurar no lugar certo
#
# Para inserir, desça pela árvore como em uma busca. Quando chegar a um lugar
# vazio, é ali que o novo nó entra.
#
# O lado esquerdo já funciona. Falta o que fazer quando o valor é maior.
#
# Animação: em_ordem(plantar([5, 2, 8]))

import teste


class No:
    def __init__(self, valor, esquerda=None, direita=None):
        self.valor = valor
        self.esquerda = esquerda
        self.direita = direita


def inserir(no, valor):
    """Devolve a árvore com o valor dentro."""
    if no is None:
        return No(valor)
    if valor < no.valor:
        no.esquerda = inserir(no.esquerda, valor)
    elif valor > no.valor:
        no.direita = inserir(no.direita, valor)
    return no


def plantar(valores):
    raiz = None
    for valor in valores:
        raiz = inserir(raiz, valor)
    return raiz


def em_ordem(no):
    if no is None:
        return []
    return em_ordem(no.esquerda) + [no.valor] + em_ordem(no.direita)


teste.igual(em_ordem(plantar([5, 2, 1])), [1, 2, 5])
teste.igual(em_ordem(plantar([5, 2, 8, 6, 9])), [2, 5, 6, 8, 9])
teste.igual(em_ordem(plantar([3, 3, 3])), [3])
