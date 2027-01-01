# Exercício 3: Somar sem somar
#
# Quanto é 1 + 2 + 3 + ... + n? A função soma um por um: com n igual a um
# milhão, dá um milhão de voltas.
#
# Há uma conta que dá a resposta de uma vez. Junte as pontas de 1 a 6:
#
#   1 + 6 = 7     2 + 5 = 7     3 + 4 = 7
#
# São 3 pares de 7, ou seja, 6 * 7 dividido por 2.
#
# Animação: soma_ate(6)

import teste


def soma_ate(n):
    # TODO: troque o laço pela conta, usando n
    total = 0
    for numero in range(1, n + 1):
        total += numero
    return total


teste.igual(soma_ate(6), 21)
teste.igual(soma_ate(1), 1)
teste.igual(soma_ate(7), 28)
teste.igual(soma_ate(10_000), 50_005_000)
teste.passos(soma_ate(10_000), limite=20)
