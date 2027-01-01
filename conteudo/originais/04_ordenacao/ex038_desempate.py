# Exercício 38: Ordenar por dois critérios
#
# No campeonato, vem primeiro quem tem mais pontos. No empate, vale a ordem
# alfabética do nome.
#
# Quando a chave é uma tupla, o Python compara o primeiro valor e só olha o
# segundo se houver empate. Aqui, quem tem mais pontos está ficando por último.
#
# Animação: classificar([("Rui", 7), ("Ana", 9), ("Bia", 7)])

import teste


def classificar(times):
    """Cada time é uma tupla: (nome, pontos)."""
    return sorted(times, key=lambda t: (t[1], t[0]))  # TODO: mais pontos primeiro


teste.igual(classificar([("Rui", 7), ("Ana", 9)]), [("Ana", 9), ("Rui", 7)])
teste.igual(
    classificar([("Rui", 7), ("Ana", 9), ("Bia", 7)]),
    [("Ana", 9), ("Bia", 7), ("Rui", 7)],
)
teste.igual(classificar([]), [])
