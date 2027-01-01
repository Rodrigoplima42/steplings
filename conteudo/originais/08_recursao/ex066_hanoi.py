# Exercício 66: A torre de Hanói
#
# Leve os discos do pino A para o C, um por vez, sem nunca pôr um maior sobre um
# menor. Com n discos, a ideia é:
#
#   1. leve os n - 1 de cima para o pino do meio
#   2. leve o maior para o destino
#   3. leve os n - 1 do meio para o destino
#
# Na última chamada, os pinos estão trocados.
#
# Animação: mover(2, "A", "B", "C")

import teste


def mover(discos, origem, meio, destino):
    if discos == 0:
        return []
    antes = mover(discos - 1, origem, destino, meio)
    depois = mover(discos - 1, origem, meio, destino)  # TODO: eles saem do meio
    return antes + [origem + destino] + depois


teste.igual(mover(1, "A", "B", "C"), ["AC"])
teste.igual(mover(2, "A", "B", "C"), ["AB", "AC", "BC"])
teste.igual(mover(3, "A", "B", "C"), ["AC", "AB", "CB", "AC", "BA", "BC", "AC"])
teste.igual(len(mover(6, "A", "B", "C")), 63)
