# Exercício 12: Dois que somam o alvo
#
# A lista está em ordem. Existem dois números que somam o alvo?
#
# Comece com o menor e o maior. Se a soma é pequena demais, só dá para
# aumentar andando com a esquerda. Se é grande demais, só dá para diminuir
# andando com a direita.
#
# A função anda com a ponta errada.
#
# Animação: tem_par([1, 3, 4, 8, 11], 12)

import teste


def tem_par(numeros, alvo):
    esquerda = 0
    direita = len(numeros) - 1
    while esquerda < direita:
        soma = numeros[esquerda] + numeros[direita]
        if soma == alvo:
            return True
        if soma > alvo:  # TODO: a comparação está ao contrário
            esquerda += 1
        else:
            direita -= 1
    return False


teste.igual(tem_par([1, 3, 4, 8, 11], 12), True)
teste.igual(tem_par([1, 3, 4, 8, 11], 7), True)
teste.igual(tem_par([1, 3, 4, 8, 11], 10), False)
teste.igual(tem_par([5], 10), False)

mil = list(range(0, 2000, 2))
teste.igual(tem_par(mil, 1999), False)
teste.passos(tem_par(mil, 1999), limite=12_000)
