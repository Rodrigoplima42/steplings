# Exercício 8: Descubra o custo pela medida
#
# Dá para descobrir o custo de um programa sem ler o código: meça os passos com
# uma lista e depois com outra 10 vezes maior.
#
#   passos quase iguais         O(log n)
#   uns 10 vezes mais           O(n)
#   uns 100 vezes mais          O(n²)
#
# Falta à função reconhecer um dos casos.
#
# Animação: custo(120, 11900)

import teste


def custo(antes, depois):
    """Os passos com uma lista e com outra 10 vezes maior."""
    vezes = depois / antes
    if vezes < 5:
        return "O(log n)"
    # TODO: até 50 vezes mais, o custo é O(n)
    return "O(n²)"


teste.igual(custo(7, 10), "O(log n)")
teste.igual(custo(120, 11_900), "O(n²)")
teste.igual(custo(21, 201), "O(n)")
teste.igual(custo(50, 520), "O(n)")
