# Exercício 55: Contar com um dicionário
#
# Quantas vezes cada letra aparece? O dicionário guarda uma conta por letra.
#
# Na primeira vez que uma letra aparece, ela ainda não está lá, e somar dá erro.
# O get resolve: contas.get(letra, 0) devolve 0 quando não há nada.
#
# Animação: contar("banana")

import teste


def contar(palavra):
    contas = {}
    for letra in palavra:
        contas[letra] = contas[letra] + 1  # TODO: na primeira vez, comece do 0
    return contas


teste.igual(contar("banana"), {"b": 1, "a": 3, "n": 2})
teste.igual(contar(""), {})
teste.igual(contar("aaa"), {"a": 3})
