# Exercício 24: Quantos iguais?
#
# A lista tem as idades em ordem. Quantas pessoas têm a idade pedida? O count
# olha a lista inteira a cada pergunta.
#
# Como está em ordem, os iguais ficam juntos. Basta saber onde eles começam e
# onde terminam:
#
#   bisect_left     a posição do primeiro
#   bisect_right    a posição logo depois do último
#
# Animação: quantos([18, 20, 20, 20, 35], 20)

from bisect import bisect_left, bisect_right

import teste


def quantos(idades, idade):
    # TODO: use bisect_right(idades, idade) e bisect_left(idades, idade)
    return idades.count(idade)


teste.igual(quantos([18, 20, 20, 20, 35], 20), 3)
teste.igual(quantos([18, 20, 20, 20, 35], 19), 0)
teste.igual(quantos([], 20), 0)

cidade = sorted(n % 100 for n in range(5000))
teste.igual(quantos(cidade, 42), 50)
teste.passos(quantos(cidade, 42), limite=60)
