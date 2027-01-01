# Exercício 61: Guardar por cima
#
# Se a chave já existe, guardar de novo deve trocar o valor. Esta tabela sempre
# acrescenta mais um par, e a leitura acha o antigo primeiro.
#
# O laço já encontra o par com a mesma chave. Falta trocá-lo.
#
# Animação: usar([("ana", 5), ("rui", 7), ("ana", 10)], "ana")

import teste


class Tabela:
    def __init__(self):
        self.gavetas = [[] for _ in range(8)]

    def _gaveta(self, chave):
        return self.gavetas[sum(ord(letra) for letra in chave) % 8]

    def guardar(self, chave, valor):
        gaveta = self._gaveta(chave)
        for i in range(len(gaveta)):
            if gaveta[i][0] == chave:
                pass  # TODO: troque o par desta posição pelo novo e termine
        gaveta.append((chave, valor))

    def ler(self, chave):
        for guardada, valor in self._gaveta(chave):
            if guardada == chave:
                return valor
        return None


def usar(pares, chave):
    tabela = Tabela()
    for c, v in pares:
        tabela.guardar(c, v)
    return tabela.ler(chave)


teste.igual(usar([("ana", 5), ("rui", 7)], "rui"), 7)
teste.igual(usar([("ana", 5), ("rui", 7), ("ana", 10)], "ana"), 10)
teste.igual(usar([("roma", 1), ("amor", 2), ("roma", 3)], "amor"), 2)
