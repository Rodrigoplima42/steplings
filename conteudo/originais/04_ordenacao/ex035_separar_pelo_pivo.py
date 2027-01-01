# Exercício 35: Menores para a esquerda
#
# Escolha um valor, o pivô, e deixe os menores que ele à esquerda. A função
# devolve quantos são. É como separar provas em "abaixo de 6" e "o resto".
#
# Quem já está separado fica antes da posição fronteira. Falta trazer cada
# menor para lá.
#
# Animação: separar([8, 3, 9, 1, 5], 5)

import teste


def separar(lista, pivo):
    fronteira = 0
    for i in range(len(lista)):
        if lista[i] < pivo:
            # TODO: troque de lugar os itens das posições i e fronteira
            fronteira += 1
    return fronteira


provas = [8, 3, 9, 1, 5]
teste.igual(separar(provas, 5), 2)
teste.igual(sorted(provas[:2]), [1, 3])
teste.igual(sorted(provas[2:]), [5, 8, 9])
teste.igual(separar([1, 2], 9), 2)
teste.igual(separar([], 5), 0)
