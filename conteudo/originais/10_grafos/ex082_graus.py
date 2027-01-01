# Exercício 82: Amigo do amigo do amigo
#
# A quantas amizades de distância cada pessoa está da Ana? Os amigos dela estão
# a 1. Os amigos deles, a 2.
#
# A busca em largura já visita na ordem certa. Falta calcular a distância: cada
# pessoa está uma amizade mais longe do que quem a apresentou.
#
# Animação: distancias({"Ana": ["Rui"], "Rui": ["Ana", "Bia"], "Bia": ["Rui"]}, "Ana")

from collections import deque

import teste


def distancias(amigos, inicio):
    longe = {inicio: 0}
    fila = deque([inicio])
    while fila:
        pessoa = fila.popleft()
        for amigo in amigos[pessoa]:
            if amigo not in longe:
                longe[amigo] = 1  # TODO: é uma a mais que a distância da pessoa
                fila.append(amigo)
    return longe


rede = {
    "Ana": ["Rui", "Bia"],
    "Rui": ["Ana", "Leo"],
    "Bia": ["Ana", "Leo"],
    "Leo": ["Rui", "Bia", "Gil"],
    "Gil": ["Leo"],
}
teste.igual(distancias(rede, "Ana"), {"Ana": 0, "Rui": 1, "Bia": 1, "Leo": 2, "Gil": 3})
teste.igual(distancias({"Ana": []}, "Ana"), {"Ana": 0})
