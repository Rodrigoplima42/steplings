# Exercício 62: Uma função que se chama
#
# O fatorial de 4 é 4 × 3 × 2 × 1. Ou seja: 4 vezes o fatorial de 3.
#
# Dá para escrever exatamente assim: a função chama a si mesma com um número
# menor. Mas ela precisa saber parar. O fatorial de 0 é 1.
#
# Animação: fatorial(4)

import teste


def fatorial(n):
    # TODO: quando n for 0, devolva 1 sem chamar a função de novo
    return n * fatorial(n - 1)


teste.igual(fatorial(4), 24)
teste.igual(fatorial(1), 1)
teste.igual(fatorial(0), 1)
teste.igual(fatorial(10), 3_628_800)
