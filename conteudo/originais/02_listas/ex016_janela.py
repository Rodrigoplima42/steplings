# Exercício 16: A janela que desliza
#
# Qual foi a maior venda em k dias seguidos? A função soma os k dias de novo
# para cada começo possível.
#
# De uma janela para a seguinte, quase tudo se repete: entra um dia novo e sai
# o mais antigo.
#
#   [5  2  8] 1  4     15
#    5 [2  8  1] 4     15 + 1 - 5 = 11
#
# Na linha marcada, faça a conta da direita.
#
# Animação: maior_venda([5, 2, 8, 1, 4, 9], 3)

import teste


def maior_venda(vendas, k):
    soma = sum(vendas[:k])
    maior = soma
    for i in range(k, len(vendas)):
        soma = sum(vendas[i - k + 1 : i + 1])  # TODO: some o que entra e tire o que sai
        maior = max(maior, soma)
    return maior


teste.igual(maior_venda([5, 2, 8, 1, 4, 9], 3), 15)
teste.igual(maior_venda([1, 2, 3, 4], 2), 7)
teste.igual(maior_venda([7], 1), 7)

ano = [n % 50 for n in range(1000)]
teste.igual(maior_venda(ano, 100), 2450)
teste.passos(maior_venda(ano, 100), limite=6_000)
