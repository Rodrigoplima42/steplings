# Exercício 53: O trem anda em círculo?
#
# Se o último vagão aponta para um do meio, o trem dá voltas para sempre. Como
# descobrir, sem ficar preso?
#
# De novo a tartaruga e a lebre. Se há um círculo, a lebre dá a volta e alcança
# a tartaruga. Se não há, ela chega ao fim. Falta perceber o encontro.
#
# Animação: da_volta(trem(5, 2))

import teste


class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo


def da_volta(primeiro):
    tartaruga = primeiro
    lebre = primeiro
    while lebre is not None and lebre.proximo is not None:
        tartaruga = tartaruga.proximo
        lebre = lebre.proximo.proximo
        # TODO: se as duas estão no mesmo nó, há um círculo: devolva True
    return False


def trem(quantos, volta_para=None):
    """Um trem com os vagões 1, 2, 3..., em que o último pode voltar para outro."""
    vagoes = [No(n + 1) for n in range(quantos)]
    for i in range(quantos - 1):
        vagoes[i].proximo = vagoes[i + 1]
    if volta_para:
        vagoes[-1].proximo = vagoes[volta_para - 1]
    return vagoes[0]


teste.igual(da_volta(trem(5)), False)
teste.igual(da_volta(trem(1)), False)
teste.igual(da_volta(trem(5, 2)), True)
teste.igual(da_volta(trem(1, 1)), True)
