# Exercício 79: Quem é amigo de quem
#
# Um grafo é um conjunto de pontos e de ligações entre eles, como pessoas e
# amizades. O jeito mais prático de guardá-lo é um dicionário que diz, para cada
# um, a lista de vizinhos.
#
# A amizade vale para os dois lados, mas a função só anota um.
#
# Animação: montar([("Ana", "Rui"), ("Rui", "Bia")])

import teste


def montar(amizades):
    amigos = {}
    for a, b in amizades:
        amigos.setdefault(a, []).append(b)
        # TODO: se b é amigo de a, então a também é amigo de b
    return amigos


teste.igual(montar([("Ana", "Rui")]), {"Ana": ["Rui"], "Rui": ["Ana"]})
teste.igual(
    montar([("Ana", "Rui"), ("Rui", "Bia")]),
    {"Ana": ["Rui"], "Rui": ["Ana", "Bia"], "Bia": ["Rui"]},
)
teste.igual(montar([]), {})
