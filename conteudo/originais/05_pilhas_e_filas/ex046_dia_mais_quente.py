# Exercício 46: Quando vai esquentar?
#
# Para cada dia, quantos dias faltam para um mais quente? Se não vier nenhum, a
# resposta é 0.
#
# A pilha guarda os dias que ainda esperam. Um dia quente responde a todos os
# mais frios que estão no topo. A função responde a um só e segue em frente.
#
# Animação: espera([22, 21, 20, 25, 19])

import teste


def espera(temperaturas):
    faltam = [0] * len(temperaturas)
    esperando = []  # as posições dos dias sem resposta
    for hoje in range(len(temperaturas)):
        # TODO: pode haver vários dias mais frios esperando, e não só um
        if esperando and temperaturas[esperando[-1]] < temperaturas[hoje]:
            dia = esperando.pop()
            faltam[dia] = hoje - dia
        esperando.append(hoje)
    return faltam


teste.igual(espera([20, 25]), [1, 0])
teste.igual(espera([22, 21, 20, 25, 19]), [3, 2, 1, 0, 0])
teste.igual(espera([30, 20, 10]), [0, 0, 0])
teste.igual(espera([]), [])
teste.passos(espera(list(range(500, 0, -1)) + [900]), limite=6_000)
