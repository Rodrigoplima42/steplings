# Exercício 18: Somas prontas
#
# O gerente pergunta toda hora: "quanto vendemos do dia 2 ao dia 5?". Em vez de
# somar a cada pergunta, a função guarda quanto já tinha sido vendido antes de
# cada dia:
#
#   vendas       3   1   4   2
#   acumulado  0   3   4   8   10
#
# Do dia 1 ao dia 2 (os valores 1 e 4): 8 - 3 = 5.
#
# A conta feita aqui se esquece do último dia.
#
# Animação: responder([3, 1, 4, 2], [(1, 2), (0, 3)])

import teste


def responder(vendas, perguntas):
    acumulado = [0]
    for venda in vendas:
        acumulado.append(acumulado[-1] + venda)
    respostas = []
    for primeiro, ultimo in perguntas:
        total = acumulado[ultimo] - acumulado[primeiro]  # TODO: o último dia também conta
        respostas.append(total)
    return respostas


teste.igual(responder([3, 1, 4, 2], [(1, 2)]), [5])
teste.igual(responder([3, 1, 4, 2], [(0, 3), (2, 2)]), [10, 4])

vendas = [1] * 1000
perguntas = [(0, 999)] * 200
teste.igual(responder(vendas, perguntas)[0], 1000)
teste.passos(responder(vendas, perguntas), limite=5_000)
