# Exercício 83: Contar ilhas
#
# No mapa, # é água e o espaço é terra. Terras vizinhas formam uma ilha só.
# Quantas ilhas há?
#
# A função passa por todas as casas. Ao achar uma terra nova, conta uma ilha e
# visita o resto dela. Falta visitar os vizinhos: hoje, cada pedaço de terra
# conta como uma ilha.
#
# Animação: contar(MAPA)

import teste

MAPA = [
    "########",
    "#  ##  #",
    "#  ##  #",
    "########",
    "### ## #",
    "###    #",
    "########",
]


def visitar(mapa, lugar, visitados):
    linha, coluna = lugar
    if mapa[linha][coluna] == "#" or lugar in visitados:
        return
    visitados.add(lugar)
    for l, c in [(linha - 1, coluna), (linha, coluna + 1), (linha + 1, coluna), (linha, coluna - 1)]:
        pass  # TODO: visite também o lugar (l, c)


def contar(mapa):
    visitados = set()
    ilhas = 0
    for linha in range(len(mapa)):
        for coluna in range(len(mapa[0])):
            if mapa[linha][coluna] != "#" and (linha, coluna) not in visitados:
                ilhas += 1
                visitar(mapa, (linha, coluna), visitados)
    return ilhas


teste.igual(contar(["###", "# #", "###"]), 1)
teste.igual(contar(["####", "#  #", "####"]), 1)
teste.igual(contar(MAPA), 3)
teste.igual(contar(["###", "###"]), 0)
