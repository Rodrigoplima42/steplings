# Exercício 89: A sala mais aproveitada
#
# Uma sala recebeu vários pedidos de reunião, com início e fim. Quantas cabem sem
# se sobrepor?
#
# O guloso certo é escolher sempre a que termina primeiro, porque ela deixa mais
# tempo livre. A função está ordenando pelo início.
#
# Animação: quantas_cabem([(8, 18), (9, 10), (11, 12)])

import teste


def quantas_cabem(reunioes):
    """Cada reunião é uma tupla: (início, fim)."""
    em_ordem = sorted(reunioes, key=lambda r: r[0])  # TODO: ordene pelo fim
    total = 0
    livre_desde = 0
    for inicio, fim in em_ordem:
        if inicio >= livre_desde:
            total += 1
            livre_desde = fim
    return total


teste.igual(quantas_cabem([(8, 9), (9, 10)]), 2)
teste.igual(quantas_cabem([(8, 18), (9, 10), (11, 12)]), 2)
teste.igual(quantas_cabem([(8, 11), (10, 12), (11, 14), (13, 15), (14, 16)]), 3)
teste.igual(quantas_cabem([]), 0)
