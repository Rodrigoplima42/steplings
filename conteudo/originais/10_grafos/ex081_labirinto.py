# Exercício 81: O ratinho e o queijo
#
# O ratinho começa no alto, à esquerda, e quer o queijo (S). Para achar o
# menor caminho, ele olha todos os lugares a 1 passo, depois todos a 2, e
# assim por diante. Isso é a busca em largura.
#
# Quem garante essa ordem é a fila: o primeiro lugar a entrar é o primeiro a
# sair. Do jeito que está, o ratinho vai fundo em um corredor só.
#
# Aperte v para ver o ratinho procurando.
#
# Animação: menor_caminho(MAPA, (1, 1))

from collections import deque

import teste

MAPA = [
    "###########",
    "#    #    #",
    "# ## # ## #",
    "# #     # #",
    "# # ### # #",
    "#     #   #",
    "# ### # # #",
    "#   #   #S#",
    "###########",
]


def menor_caminho(mapa, inicio):
    """Quantos passos o ratinho dá até o queijo, ou -1 se não há caminho."""
    fila = deque([inicio])
    veio_de = {inicio: None}  # de que lugar o ratinho chegou a cada um
    while fila:
        lugar = fila.pop()  # TODO: deveria sair o primeiro que entrou
        linha, coluna = lugar
        if mapa[linha][coluna] == "S":
            return contar_volta(veio_de, lugar)
        for l, c in [(linha - 1, coluna), (linha, coluna + 1), (linha + 1, coluna), (linha, coluna - 1)]:
            if mapa[l][c] != "#" and (l, c) not in veio_de:
                veio_de[(l, c)] = lugar
                fila.append((l, c))
    return -1


def contar_volta(veio_de, lugar):
    """Volta do queijo até o início, um lugar de cada vez, contando os passos."""
    passos = 0
    while veio_de[lugar] is not None:
        lugar = veio_de[lugar]
        passos += 1
    return passos


teste.igual(menor_caminho(["####", "# S#", "####"], (1, 1)), 1)
teste.igual(menor_caminho(MAPA, (1, 1)), 14)
teste.igual(menor_caminho(["#####", "# #S#", "#####"], (1, 1)), -1)
