# Exercício 59: A primeira que não se repete
#
# Qual é a primeira letra que aparece uma vez só? Em "abacate" é o "b".
#
# São duas passadas. A primeira conta as letras. A segunda procura, na ordem do
# texto, uma com a conta certa. A comparação está trocada.
#
# Animação: primeira_unica("abacate")

from collections import Counter

import teste


def primeira_unica(texto):
    contas = Counter(texto)
    for letra in texto:
        if contas[letra] > 1:  # TODO: queremos a que aparece uma vez só
            return letra
    return None


teste.igual(primeira_unica("abacate"), "b")
teste.igual(primeira_unica("aabb"), None)
teste.igual(primeira_unica("z"), "z")
teste.passos(primeira_unica("ab" * 500 + "c"), limite=6_000)
