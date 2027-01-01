# Exercício 47: Uma fila com duas pilhas
#
# Dá para fazer uma fila usando só pilhas. Quem chega vai para a pilha entrada.
# Para atender, vire a entrada em cima da saída: a ordem se inverte, e o primeiro
# a chegar fica no topo.
#
# Só se pode virar quando a saída está vazia. Do contrário, os novos passam na
# frente dos antigos.
#
# Animação: simular(["+Ana", "+Rui", "-", "+Bia", "-", "-"])

import teste


class Fila:
    def __init__(self):
        self.entrada = []
        self.saida = []

    def chegar(self, quem):
        self.entrada.append(quem)

    def atender(self):
        if self.entrada:  # TODO: vire só quando a saída estiver vazia
            while self.entrada:
                self.saida.append(self.entrada.pop())
        return self.saida.pop()


def simular(acoes):
    """+Nome é uma chegada, e - é um atendimento."""
    fila = Fila()
    atendidos = []
    for acao in acoes:
        if acao == "-":
            atendidos.append(fila.atender())
        else:
            fila.chegar(acao[1:])
    return atendidos


teste.igual(simular(["+Ana", "+Rui", "-", "-"]), ["Ana", "Rui"])
teste.igual(simular(["+Ana", "+Rui", "-", "+Bia", "-", "-"]), ["Ana", "Rui", "Bia"])
