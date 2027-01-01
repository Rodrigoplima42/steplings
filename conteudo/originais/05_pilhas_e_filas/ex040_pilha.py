# Exercício 40: A pilha de pratos
#
# Em uma pilha de pratos, só dá para mexer no de cima. O método topo deve mostrar
# o prato de cima, sem tirá-lo.
#
# O append põe no fim da lista, então o de cima é o último. O topo está olhando
# o de baixo.
#
# Animação: usar_pilha(["azul", "verde", "rosa"])

import teste


class Pilha:
    def __init__(self):
        self.itens = []

    def por(self, item):
        self.itens.append(item)

    def tirar(self):
        return self.itens.pop()

    def topo(self):
        return self.itens[0]  # TODO: o de cima é o último que entrou


def usar_pilha(pratos):
    pilha = Pilha()
    for prato in pratos:
        pilha.por(prato)
    pilha.tirar()
    return pilha.topo()


teste.igual(usar_pilha(["azul", "verde"]), "azul")
teste.igual(usar_pilha(["azul", "verde", "rosa"]), "verde")
