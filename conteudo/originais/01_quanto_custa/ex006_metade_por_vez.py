# Exercício 6: Dobrando o papel ao contrário
#
# Um bolo de n folhas é dividido ao meio até sobrar 1 folha. Quantas divisões
# são? Com 8 folhas são 3:
#
#   8 -> 4 -> 2 -> 1
#
# A função tira 2 folhas em vez de dividir ao meio.
#
# Animação: divisoes(16)

import teste


def divisoes(folhas):
    vezes = 0
    while folhas > 1:
        folhas -= 2  # TODO: divida ao meio
        vezes += 1
    return vezes


teste.igual(divisoes(8), 3)
teste.igual(divisoes(1), 0)
teste.igual(divisoes(1024), 10)
teste.igual(divisoes(1_000_000), 19)
teste.passos(divisoes(1_000_000), limite=100)
