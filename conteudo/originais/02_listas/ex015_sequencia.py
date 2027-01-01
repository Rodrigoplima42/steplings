# Exercício 15: A maior sequência de sol
#
# Qual foi a maior sequência de dias seguidos de sol? A função conta os dias,
# mas não recomeça a conta quando chove.
#
# Animação: maior_sequencia("SSCSSSC")

import teste


def maior_sequencia(dias):
    """S é sol, e C é chuva."""
    seguidos = 0
    maior = 0
    for dia in dias:
        if dia == "S":
            seguidos += 1
            maior = max(maior, seguidos)
        # TODO: se choveu, os dias seguidos voltam a 0
    return maior


teste.igual(maior_sequencia("SSCSSSC"), 3)
teste.igual(maior_sequencia("SSSS"), 4)
teste.igual(maior_sequencia("CCC"), 0)
teste.igual(maior_sequencia("SCSCS"), 1)
