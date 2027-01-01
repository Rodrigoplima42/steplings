# Exercício 94: Quantos erros de digitação?
#
# Quantas mudanças separam "caza" de "casa"? Uma. Cada mudança pode ser trocar,
# apagar ou pôr uma letra.
#
# Se as letras são iguais, não custa nada: vale a diagonal. Se são diferentes, é
# 1 a mais que a menor das três vizinhas. A função esquece uma delas.
#
# Animação: distancia("caza", "asa")

import teste


def distancia(a, b):
    tabela = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        tabela[i][0] = i
    for j in range(len(b) + 1):
        tabela[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            apagar = tabela[i - 1][j]
            por = tabela[i][j - 1]
            trocar = tabela[i - 1][j - 1]
            if a[i - 1] == b[j - 1]:
                tabela[i][j] = trocar
            else:
                tabela[i][j] = 1 + min(apagar, por)  # TODO: falta uma opção
    return tabela[len(a)][len(b)]


teste.igual(distancia("casa", "casa"), 0)
teste.igual(distancia("caza", "casa"), 1)
teste.igual(distancia("caza", "asa"), 2)
teste.igual(distancia("", "abc"), 3)
teste.igual(distancia("praca", "prata"), 1)
