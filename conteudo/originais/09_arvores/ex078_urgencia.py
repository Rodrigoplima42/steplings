# Exercício 78: O pronto-socorro
#
# No pronto-socorro, o caso mais grave é atendido primeiro. O número menor é o
# mais urgente. A função procura o mínimo na fila inteira a cada atendimento.
#
# A fila já foi arrumada como um heap pelo heapify. O heappop(fila) tira o menor
# de um jeito muito mais rápido.
#
# Animação: atender([(3, "Ana"), (1, "Rui"), (2, "Bia")])

from heapq import heapify, heappop

import teste


def atender(chegada):
    """Cada paciente é uma tupla: (urgência, nome)."""
    fila = list(chegada)
    heapify(fila)
    ordem = []
    while fila:
        # TODO: troque as duas linhas por uma, com heappop
        paciente = min(fila)
        fila.remove(paciente)
        ordem.append(paciente[1])
    return ordem


teste.igual(atender([(3, "Ana"), (1, "Rui"), (2, "Bia")]), ["Rui", "Bia", "Ana"])
teste.igual(atender([(2, "Leo"), (2, "Ana")]), ["Ana", "Leo"])
teste.igual(atender([]), [])

cheio = [(n * 7 % 400, "alguém") for n in range(400)]
teste.igual(len(atender(cheio)), 400)
teste.passos(atender(cheio), limite=10_000)
