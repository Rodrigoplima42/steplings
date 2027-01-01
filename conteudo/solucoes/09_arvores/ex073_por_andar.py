# Exercício 73: Andar por andar
#
# Agora queremos ler a árvore de cima para baixo, um andar por vez. A fila
# resolve: atenda um nó e ponha os filhos dele no fim.
#
# A função só põe o filho da esquerda.
#
# Animação: por_andar(No(8, No(3, No(1)), No(9)))

from collections import deque

import teste


class No:
    def __init__(self, valor, esquerda=None, direita=None):
        self.valor = valor
        self.esquerda = esquerda
        self.direita = direita


def por_andar(raiz):
    fila = deque([raiz])
    valores = []
    while fila:
        no = fila.popleft()
        valores.append(no.valor)
        if no.esquerda is not None:
            fila.append(no.esquerda)
        if no.direita is not None:
            fila.append(no.direita)
    return valores


teste.igual(por_andar(No(8, No(3), No(9))), [8, 3, 9])
teste.igual(por_andar(No(8, No(3, No(1), No(5)), No(9))), [8, 3, 9, 1, 5])
teste.igual(por_andar(No(8, None, No(9, None, No(10)))), [8, 9, 10])
