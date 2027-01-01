# Exercício 48: O trem de vagões
#
# Uma lista ligada é como um trem: cada vagão, o nó, guarda um valor e sabe
# qual é o próximo. O último aponta para None.
#
# Para contar os vagões, comece no primeiro e vá passando para o próximo. A
# função não sai do primeiro.
#
# Animação: contar(No(5, No(8, No(2))))

import teste


class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo


def contar(no):
    total = 0
    while no is not None:
        total += 1
        # TODO: passe para o próximo nó, senão o laço não termina
    return total


teste.igual(contar(No(5, No(8, No(2)))), 3)
teste.igual(contar(No(5)), 1)
teste.igual(contar(None), 0)
