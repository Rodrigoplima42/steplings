# Exercício 69: Deu em nada? Volte
#
# O ratinho anda pelo labirinto anotando o caminho. Quando chega a um beco sem
# saída, volta e tenta outra direção.
#
# Ao voltar, o lugar sem saída precisa sair do caminho. A função se esquece
# disso, e a resposta vem com os becos junto.
#
# Animação: sair(MAPA, (1, 1), [])

import teste

MAPA = [
    "#######",
    "#   # #",
    "# # # #",
    "# #   #",
    "# ### #",
    "#   #S#",
    "#######",
]


def sair(mapa, lugar, caminho):
    """Devolve True e deixa o caminho até o queijo (S) em caminho."""
    linha, coluna = lugar
    if mapa[linha][coluna] == "#" or lugar in caminho:
        return False
    caminho.append(lugar)
    if mapa[linha][coluna] == "S":
        return True
    for l, c in [(linha + 1, coluna), (linha, coluna + 1), (linha - 1, coluna), (linha, coluna - 1)]:
        if sair(mapa, (l, c), caminho):
            return True
    # TODO: daqui não dá para chegar: tire este lugar do caminho
    return False


andou = []
teste.igual(sair(MAPA, (1, 1), andou), True)
teste.igual(len(andou), 9)
teste.igual(andou[-1], (5, 5))

preso = []
teste.igual(sair(["####", "#  #", "####"], (1, 1), preso), False)
teste.igual(preso, [])
