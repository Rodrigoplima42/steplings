# Exercício 96: Mini GPS 2: sugerir lugares
#
# Quando a pessoa digita "Pra", o GPS sugere "Praia" e "Praça". Os nomes estão em
# ordem, então os que começam igual ficam juntos.
#
# O bisect_left acha onde eles começam. Dali em diante, é só pegar enquanto o
# começo for o mesmo. A função pega todos até o fim da lista.
#
# Animação: sugerir(["Banco", "Casa", "Praia", "Praça", "Rio"], "Pra")

from bisect import bisect_left

import teste


def sugerir(lugares, comeco):
    """Os lugares, que estão em ordem, que começam com o texto digitado."""
    achados = []
    i = bisect_left(lugares, comeco)
    while i < len(lugares):  # TODO: e enquanto o lugar começar com o texto
        achados.append(lugares[i])
        i += 1
    return achados


lugares = sorted(["Casa", "Praia", "Praça", "Banco", "Rio"])
teste.igual(sugerir(lugares, "Pra"), ["Praia", "Praça"])
teste.igual(sugerir(lugares, "Rio"), ["Rio"])
teste.igual(sugerir(lugares, "X"), [])

muitos = sorted(f"Rua {n}" for n in range(3000))
teste.igual(sugerir(muitos, "Rua 299"), ["Rua 299"] + [f"Rua 299{n}" for n in range(10)])
teste.passos(sugerir(muitos, "Rua 299"), limite=100)
