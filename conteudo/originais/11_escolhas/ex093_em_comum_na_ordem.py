# Exercício 93: O que dois textos têm em comum
#
# Qual é a maior sequência de letras que aparece nos dois textos, na mesma ordem,
# mesmo com outras no meio? Em "banana" e "bacana" é "baana", com 5 letras.
#
# A tabela compara cada letra de um com cada letra do outro. Se são iguais, é 1 a
# mais que a casa da diagonal, que é a resposta sem as duas letras.
#
# Animação: em_comum("gato", "rato")

import teste


def em_comum(a, b):
    tabela = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                tabela[i][j] = 1  # TODO: some com o que já havia na diagonal
            else:
                tabela[i][j] = max(tabela[i - 1][j], tabela[i][j - 1])
    return tabela[len(a)][len(b)]


teste.igual(em_comum("gato", "rato"), 3)
teste.igual(em_comum("banana", "bacana"), 5)
teste.igual(em_comum("sol", "lua"), 1)
teste.igual(em_comum("abc", ""), 0)
