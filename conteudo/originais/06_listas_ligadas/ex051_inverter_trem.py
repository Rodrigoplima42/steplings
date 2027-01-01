# Exercício 51: Virar o trem ao contrário
#
# Para inverter, cada nó passa a apontar para o anterior. Antes de virar a
# ligação de um nó, é preciso guardar quem era o próximo.
#
# As ligações já estão sendo viradas. Falta andar: depois de virar, o atual vira
# o anterior, e o seguinte vira o atual. A última parte está errada.
#
# Animação: inverter(No(1, No(2, No(3))))

import teste


class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo


def inverter(primeiro):
    anterior = None
    atual = primeiro
    while atual is not None:
        seguinte = atual.proximo
        atual.proximo = anterior
        anterior = atual
        atual = atual.proximo  # TODO: esta ligação já foi virada: quem foi guardado?
    return anterior


def valores(no):
    lista = []
    while no is not None:
        lista.append(no.valor)
        no = no.proximo
    return lista


teste.igual(valores(inverter(No(1, No(2, No(3))))), [3, 2, 1])
teste.igual(valores(inverter(No(1))), [1])
teste.igual(valores(inverter(None)), [])
