# Exercício 28: Está em ordem?
#
# Uma lista está em ordem quando nenhum item é maior que o seguinte. A função
# compara cada um com o vizinho da direita, mas o último não tem vizinho.
#
# Animação: em_ordem([1, 3, 3, 8])

import teste


def em_ordem(lista):
    for i in range(len(lista)):  # TODO: pare no penúltimo
        if lista[i] > lista[i + 1]:
            return False
    return True


teste.igual(em_ordem([1, 3, 3, 8]), True)
teste.igual(em_ordem([1, 9, 3]), False)
teste.igual(em_ordem([7]), True)
teste.igual(em_ordem([]), True)
