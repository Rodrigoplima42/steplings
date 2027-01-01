# Exercício 64: Metade do caminho
#
# Para calcular 3 elevado a 8, calcule 3 elevado a 4 e multiplique o resultado
# por ele mesmo.
#
# A função usa essa ideia, mas calcula a mesma metade duas vezes. Calcule uma vez
# e guarde.
#
# Animação: potencia(3, 8)

import teste


def potencia(base, n):
    if n == 0:
        return 1
    # TODO: chame a função uma vez só e guarde o resultado em metade
    quadrado = potencia(base, n // 2) * potencia(base, n // 2)
    if n % 2 == 1:
        return quadrado * base
    return quadrado


teste.igual(potencia(3, 8), 6561)
teste.igual(potencia(2, 10), 1024)
teste.igual(potencia(5, 1), 5)
teste.igual(potencia(7, 0), 1)
teste.igual(potencia(1, 1000), 1)
teste.passos(potencia(1, 1000), limite=100)
