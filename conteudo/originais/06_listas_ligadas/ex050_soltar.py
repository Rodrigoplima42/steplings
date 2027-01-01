# Exercício 50: Soltar um vagão
#
# Para tirar um valor da lista, o vagão anterior passa a apontar para o que vem
# depois do que sai. Ninguém mais aponta para ele, e ele deixa de fazer parte.
#
# A função acha o lugar certo, mas não muda a ligação.
#
# Animação: soltar(No(4, No(7, No(9))), 7)

import teste


class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo


def soltar(primeiro, valor):
    if primeiro is None:
        return None
    if primeiro.valor == valor:
        return primeiro.proximo
    anterior = primeiro
    while anterior.proximo is not None:
        if anterior.proximo.valor == valor:
            # TODO: o anterior deve pular o que sai e apontar para o seguinte
            return primeiro
        anterior = anterior.proximo
    return primeiro


def valores(no):
    lista = []
    while no is not None:
        lista.append(no.valor)
        no = no.proximo
    return lista


teste.igual(valores(soltar(No(4, No(7, No(9))), 7)), [4, 9])
teste.igual(valores(soltar(No(4, No(7, No(9))), 9)), [4, 7])
teste.igual(valores(soltar(No(4, No(7)), 4)), [7])
teste.igual(valores(soltar(No(4), 5)), [4])
