# Exercício 70: Um sudoku pequeno
#
# No sudoku 4 × 4, os números de 1 a 4 não se repetem na linha, na coluna nem no
# quadrado de 2 × 2. O 0 é uma casa vazia.
#
# A função tenta cada número e volta atrás quando não dá. Mas o cabe não olha a
# coluna.
#
# Animação: resolver([[1, 0, 3, 4], [3, 4, 0, 2], [0, 1, 4, 3], [4, 3, 2, 0]])

import teste


def cabe(jogo, linha, coluna, n):
    if n in jogo[linha]:
        return False
    for l in range(4):
        pass  # TODO: se n já está nesta coluna, em jogo[l][coluna], devolva False
    canto_l = linha // 2 * 2
    canto_c = coluna // 2 * 2
    for l in range(canto_l, canto_l + 2):
        for c in range(canto_c, canto_c + 2):
            if jogo[l][c] == n:
                return False
    return True


def resolver(jogo):
    for linha in range(4):
        for coluna in range(4):
            if jogo[linha][coluna] == 0:
                for n in range(1, 5):
                    if cabe(jogo, linha, coluna, n):
                        jogo[linha][coluna] = n
                        if resolver(jogo):
                            return jogo
                        jogo[linha][coluna] = 0
                return None
    return jogo


facil = [[1, 0, 3, 4], [3, 4, 0, 2], [0, 1, 4, 3], [4, 3, 2, 0]]
teste.igual(cabe(facil, 0, 1, 2), True)
teste.igual(cabe([[0, 0, 0, 0], [0, 0, 0, 0], [2, 0, 0, 0], [0, 0, 0, 0]], 0, 0, 2), False)
teste.igual(resolver(facil), [[1, 2, 3, 4], [3, 4, 1, 2], [2, 1, 4, 3], [4, 3, 2, 1]])

vazio = [[1, 0, 0, 0], [0, 0, 3, 0], [0, 4, 0, 0], [0, 0, 0, 2]]
teste.igual(resolver(vazio), [[1, 3, 2, 4], [4, 2, 3, 1], [2, 4, 1, 3], [3, 1, 4, 2]])
