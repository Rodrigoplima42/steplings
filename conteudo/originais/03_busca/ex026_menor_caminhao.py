# Exercício 26: O menor caminhão que serve
#
# As caixas saem na ordem em que chegaram, e o caminhão faz até um certo número
# de viagens. Qual é a menor carga que ele precisa aguentar?
#
# A função viagens já conta quantas viagens uma carga exige. A busca testa
# cargas até achar a menor que serve. Se a do meio serve, o que fazer?
#
# Animação: menor_carga([3, 2, 2, 4, 1, 4], 3)

import teste


def viagens(caixas, carga):
    """Quantas viagens faz um caminhão que aguenta essa carga."""
    total = 1
    no_caminhao = 0
    for caixa in caixas:
        if no_caminhao + caixa > carga:
            total += 1
            no_caminhao = 0
        no_caminhao += caixa
    return total


def menor_carga(caixas, maximo):
    inicio = max(caixas)  # precisa caber a maior caixa
    fim = sum(caixas)  # com isso, vai tudo em uma viagem
    while inicio < fim:
        meio = (inicio + fim) // 2
        if viagens(caixas, meio) <= maximo:
            inicio = meio + 1  # TODO: esta carga serve, mas pode haver uma menor
        else:
            inicio = meio + 1
    return inicio


teste.igual(viagens([3, 2, 2, 4, 1, 4], 6), 3)
teste.igual(menor_carga([3, 2, 2, 4, 1, 4], 3), 6)
teste.igual(menor_carga([1, 2, 3], 1), 6)
teste.igual(menor_carga([5, 5, 5], 3), 5)
