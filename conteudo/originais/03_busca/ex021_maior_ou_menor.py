# Exercício 21: Maior ou menor?
#
# Alguém pensou em um número de 1 a 1000. A cada chute, a pessoa diz se o
# número é maior ou menor. A função chuta em ordem: 1, 2, 3...
#
# Troque o chute pelo número do meio do que ainda é possível.
#
# Animação: chutes(9, 16)

import teste


def chutes(segredo, maximo):
    """Em quantos chutes a função acerta o segredo."""
    menor = 1
    maior = maximo
    tentativas = 0
    while True:
        chute = menor  # TODO: chute o meio, entre o menor e o maior
        tentativas += 1
        if chute == segredo:
            return tentativas
        if chute < segredo:
            menor = chute + 1
        else:
            maior = chute - 1


teste.igual(chutes(500, 1000), 1)
teste.igual(chutes(250, 1000), 2)
teste.igual(chutes(1000, 1000), 10)
teste.passos(chutes(1000, 1000), limite=100)
