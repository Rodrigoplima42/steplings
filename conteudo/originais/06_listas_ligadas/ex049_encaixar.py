# Exercício 49: Encaixar um vagão
#
# Para pôr um vagão novo depois do atual, são duas ligações: o novo aponta para
# quem vinha depois, e o atual aponta para o novo.
#
# A ordem importa. Aqui, quando a segunda linha vai procurar quem vinha depois,
# a ligação já se perdeu.
#
# Animação: encaixar(No(1, No(3)), 2)

import teste


class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo


def encaixar(atual, valor):
    """Põe o valor logo depois do atual."""
    novo = No(valor)
    # TODO: guarde primeiro quem vinha depois do atual
    atual.proximo = novo
    novo.proximo = atual.proximo
    return atual


def valores(no, limite=10):
    lista = []
    while no is not None and len(lista) < limite:
        lista.append(no.valor)
        no = no.proximo
    return lista


teste.igual(valores(encaixar(No(1, No(3)), 2)), [1, 2, 3])
teste.igual(valores(encaixar(No(7), 8)), [7, 8])
