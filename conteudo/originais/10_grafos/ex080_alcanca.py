# Exercício 80: Até onde a fofoca chega
#
# A Ana conta uma fofoca aos amigos, que contam aos amigos deles, e assim por
# diante. Quem fica sabendo?
#
# Quem já sabe não precisa ouvir de novo. A função não anota quem já sabe, e a
# fofoca vai e volta entre dois amigos para sempre.
#
# Animação: espalhar({"Ana": ["Rui"], "Rui": ["Ana", "Bia"], "Bia": ["Rui"]}, "Ana")

import teste


def espalhar(amigos, primeira):
    sabem = {primeira}
    contar = [primeira]
    while contar:
        pessoa = contar.pop()
        for amigo in amigos[pessoa]:
            if amigo not in sabem:
                # TODO: anote em sabem que este amigo já sabe
                contar.append(amigo)
    return sorted(sabem)


rede = {
    "Ana": ["Rui", "Bia"],
    "Rui": ["Ana", "Leo"],
    "Bia": ["Ana"],
    "Leo": ["Rui"],
    "Zeca": ["Gil"],
    "Gil": ["Zeca"],
}
teste.igual(espalhar(rede, "Ana"), ["Ana", "Bia", "Leo", "Rui"])
teste.igual(espalhar(rede, "Gil"), ["Gil", "Zeca"])
