# Exercício 74: Só um lado interessa
#
# Em uma árvore de busca, os menores que o nó estão à esquerda, e os maiores, à
# direita. A função acha o valor, mas procura nos dois lados sempre.
#
# Compare o procurado com o valor do nó e siga por um lado só.
#
# Animação: existe(montar(1, 7), 6)

import teste


class No:
    def __init__(self, valor, esquerda=None, direita=None):
        self.valor = valor
        self.esquerda = esquerda
        self.direita = direita


def existe(no, procurado):
    if no is None:
        return False
    if no.valor == procurado:
        return True
    # TODO: se o procurado é menor, siga só pela esquerda; senão, só pela direita
    return existe(no.esquerda, procurado) or existe(no.direita, procurado)


def montar(menor, maior):
    """Uma árvore de busca equilibrada com os números de menor até maior."""
    if menor > maior:
        return None
    meio = (menor + maior) // 2
    return No(meio, montar(menor, meio - 1), montar(meio + 1, maior))


arvore = montar(1, 7)
teste.igual(existe(arvore, 6), True)
teste.igual(existe(arvore, 1), True)
teste.igual(existe(arvore, 9), False)

grande = montar(1, 1000)
teste.igual(existe(grande, 1001), False)
teste.passos(existe(grande, 1001), limite=100)
