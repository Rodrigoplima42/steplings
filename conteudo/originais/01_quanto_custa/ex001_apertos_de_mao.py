# Exercício 1: Apertos de mão
#
# Em uma festa, cada pessoa aperta a mão de todas as outras, uma vez só.
# Com 4 pessoas (0, 1, 2 e 3), são 6 apertos:
#
#   0-1  0-2  0-3  1-2  1-3  2-3
#
# O programa abaixo conta também o 1-0, o 2-0... e até a pessoa que aperta
# a própria mão. Conserte o laço de dentro: assim, a conta fica certa e o
# programa trabalha menos.
#
# O teste.passos confere quantas linhas a função executou.
#
# Animação: apertos(4)

import teste


def apertos(pessoas):
    total = 0
    for a in range(pessoas):
        # TODO: b só precisa passar por quem vem depois de a
        for b in range(pessoas):
            total += 1
    return total


teste.igual(apertos(4), 6)
teste.igual(apertos(1), 0)
teste.igual(apertos(100), 4950)
teste.passos(apertos(100), limite=15_000)
