# Exercício 57: Mesmas letras, outra ordem
#
# "roma", "amor" e "mora" têm as mesmas letras. Queremos juntar as palavras
# assim em grupos.
#
# Para isso, palavras do mesmo grupo precisam ter a mesma chave no dicionário.
# Hoje cada palavra é a própria chave, e fica sozinha.
#
# Animação: agrupar(["roma", "sol", "amor"])

import teste


def agrupar(palavras):
    grupos = {}
    for palavra in palavras:
        chave = palavra  # TODO: use as letras em ordem: "".join(sorted(palavra))
        grupos.setdefault(chave, []).append(palavra)
    return list(grupos.values())


teste.igual(agrupar(["roma", "sol", "amor"]), [["roma", "amor"], ["sol"]])
teste.igual(agrupar(["mora", "los", "sol", "roma"]), [["mora", "roma"], ["los", "sol"]])
teste.igual(agrupar([]), [])
