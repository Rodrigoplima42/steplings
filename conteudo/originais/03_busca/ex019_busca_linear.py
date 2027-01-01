# Exercício 19: Um por um
#
# Em que posição está o nome? Se não estiver na lista, a resposta é -1.
#
# A função desiste logo no primeiro nome que não é o procurado.
#
# Animação: posicao(["Ana", "Rui", "Bia", "Leo"], "Bia")

import teste


def posicao(nomes, procurado):
    for i in range(len(nomes)):
        if nomes[i] == procurado:
            return i
        return -1  # TODO: só dá para dizer isso depois de olhar todos


teste.igual(posicao(["Ana", "Rui", "Bia", "Leo"], "Ana"), 0)
teste.igual(posicao(["Ana", "Rui", "Bia", "Leo"], "Bia"), 2)
teste.igual(posicao(["Ana", "Rui"], "Zeca"), -1)
teste.igual(posicao([], "Ana"), -1)
