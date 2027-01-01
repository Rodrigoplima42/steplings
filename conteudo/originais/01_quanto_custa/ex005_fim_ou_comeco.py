# Exercício 5: Pôr no fim é barato
#
# A função devolve a lista de trás para a frente. Para isso, põe cada item no
# começo da lista nova. O problema: para abrir espaço no começo, o Python
# empurra todos os outros uma casa para a direita.
#
# Percorra a lista do fim para o começo e ponha cada item no fim da nova.
#
# Animação: inverter([1, 2, 3, 4])

import teste


def inverter(lista):
    nova = []
    for item in lista:
        nova.insert(0, item)  # TODO: troque por append e acerte o for
    return nova


teste.igual(inverter([1, 2, 3, 4]), [4, 3, 2, 1])
teste.igual(inverter([]), [])
teste.igual(inverter(list(range(500)))[0], 499)
teste.passos(inverter(list(range(500))), limite=3_000)
