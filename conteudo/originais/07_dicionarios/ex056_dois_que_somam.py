# Exercício 56: O que falta para o alvo
#
# Em que posições estão os dois números que somam o alvo? A lista não está em
# ordem.
#
# Para cada número, calcule quanto falta para o alvo e veja se esse valor já
# passou. O dicionário diz em que posição, mas ninguém anota nada nele.
#
# Animação: dois_que_somam([8, 3, 11, 4], 7)

import teste


def dois_que_somam(numeros, alvo):
    onde = {}  # número -> posição
    for i in range(len(numeros)):
        falta = alvo - numeros[i]
        if falta in onde:
            return [onde[falta], i]
        # TODO: anote em onde a posição deste número
    return None


teste.igual(dois_que_somam([8, 3, 11, 4], 7), [1, 3])
teste.igual(dois_que_somam([5, 5], 10), [0, 1])
teste.igual(dois_que_somam([1, 2, 3], 100), None)
teste.passos(dois_que_somam(list(range(1000)), 5000), limite=8_000)
