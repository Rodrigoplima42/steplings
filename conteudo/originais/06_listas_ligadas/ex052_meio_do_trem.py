# Exercício 52: A tartaruga e a lebre
#
# Onde fica o meio de uma lista ligada? Não dá para ir direto a uma posição, nem
# saber o tamanho sem percorrer tudo.
#
# O truque: dois ponteiros saem juntos. A lebre anda dois nós por vez, e a
# tartaruga, um. Quando a lebre chega ao fim, a tartaruga está no meio.
#
# Aqui as duas andam na mesma velocidade.
#
# Animação: meio(No(1, No(2, No(3, No(4, No(5))))))

import teste


class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo


def meio(primeiro):
    tartaruga = primeiro
    lebre = primeiro
    while lebre.proximo is not None and lebre.proximo.proximo is not None:
        tartaruga = tartaruga.proximo
        lebre = lebre.proximo  # TODO: a lebre anda dois nós por vez
    return tartaruga.valor


teste.igual(meio(No(1, No(2, No(3, No(4, No(5)))))), 3)
teste.igual(meio(No(1, No(2, No(3)))), 2)
teste.igual(meio(No(1)), 1)
teste.igual(meio(No(1, No(2, No(3, No(4))))), 2)
