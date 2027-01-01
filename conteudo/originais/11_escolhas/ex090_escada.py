# Exercício 90: De quantos jeitos?
#
# Você sobe uma escada de 1 em 1 ou de 2 em 2 degraus. De quantos jeitos dá para
# chegar ao degrau n?
#
# O último passo veio do degrau n - 1 ou do n - 2. Então os jeitos de chegar ao n
# são os jeitos do n - 1 mais os do n - 2.
#
# Animação: jeitos(6)

import teste


def jeitos(n):
    tabela = [1, 1]  # um jeito de ficar no chão, um de subir 1 degrau
    for degrau in range(2, n + 1):
        tabela.append(tabela[degrau - 1])  # TODO: falta quem vem de 2 degraus antes
    return tabela[n]


teste.igual(jeitos(1), 1)
teste.igual(jeitos(2), 2)
teste.igual(jeitos(3), 3)
teste.igual(jeitos(10), 89)
teste.passos(jeitos(500), limite=2_000)
