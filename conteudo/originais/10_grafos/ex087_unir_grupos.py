# Exercício 87: Juntar grupos
#
# Quantos grupos de amigos sobram depois de várias apresentações? Cada pessoa
# aponta para um chefe. Quem aponta para si mesmo é o chefe do grupo.
#
# Quando duas pessoas se conhecem, os grupos se unem: o chefe de um passa a
# apontar para o chefe do outro. A função muda só a pessoa, e o grupo dela fica
# para trás.
#
# Animação: grupos(4, [(0, 1), (2, 3), (1, 3)])

import teste


def achar_chefe(chefe, pessoa):
    while chefe[pessoa] != pessoa:
        pessoa = chefe[pessoa]
    return pessoa


def grupos(pessoas, encontros):
    chefe = list(range(pessoas))  # no começo, cada um é o seu próprio chefe
    total = pessoas
    for a, b in encontros:
        chefe_a = achar_chefe(chefe, a)
        chefe_b = achar_chefe(chefe, b)
        if chefe_a != chefe_b:
            chefe[a] = chefe_b  # TODO: quem deve mudar é o chefe do grupo de a
            total -= 1
    return total


teste.igual(grupos(4, [(0, 1), (2, 3)]), 2)
teste.igual(grupos(4, []), 4)
teste.igual(grupos(4, [(0, 1), (2, 3), (1, 3)]), 1)
teste.igual(grupos(4, [(0, 1), (0, 2), (1, 2)]), 2)
