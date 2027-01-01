# Exercício 33: Arrumando as cartas
#
# É como arrumar cartas na mão: pegue uma carta e vá empurrando para a
# direita as que são maiores que ela. Quando não houver mais nenhuma, o
# buraco que sobrou é o lugar dela.
#
#   [2, 5, 9, 4]   a carta é o 4
#   [2, 5, 9, 9]   o 9 foi para a direita
#   [2, 5, 5, 9]   o 5 também
#   [2, 4, 5, 9]   o 2 é menor: o 4 entra aqui
#
# Animação: ordenar([5, 2, 9, 4, 1])

import teste


def ordenar(cartas):
    for i in range(1, len(cartas)):
        carta = cartas[i]
        buraco = i
        # TODO: enquanto a carta à esquerda do buraco for maior que a carta,
        # copie a da esquerda para o buraco e ande com ele para a esquerda
        cartas[buraco] = carta
    return cartas


teste.igual(ordenar([2, 5, 9, 4]), [2, 4, 5, 9])
teste.igual(ordenar([5, 2, 9, 4, 1]), [1, 2, 4, 5, 9])
teste.igual(ordenar([3, 1, 3, 1]), [1, 1, 3, 3])
teste.igual(ordenar([]), [])

# Se as cartas já estão em ordem, quase não há o que fazer.
teste.passos(ordenar(list(range(200))), limite=1_500)
