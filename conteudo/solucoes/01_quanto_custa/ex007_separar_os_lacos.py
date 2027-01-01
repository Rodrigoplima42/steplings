# Exercício 7: Um depois do outro
#
# Qual é a maior diferença entre dois números da lista? A função compara todos
# com todos: um laço dentro do outro.
#
# Só que a maior diferença é sempre entre o maior e o menor. Para achar os
# dois, basta passar pela lista.
#
# Animação: maior_diferenca([7, 2, 9, 4])

import teste


def maior_diferenca(numeros):
    return max(numeros) - min(numeros)


teste.igual(maior_diferenca([7, 2, 9, 4]), 7)
teste.igual(maior_diferenca([5]), 0)
teste.igual(maior_diferenca([-5, 5]), 10)
teste.igual(maior_diferenca(list(range(300))), 299)
teste.passos(maior_diferenca(list(range(300))), limite=2_000)
