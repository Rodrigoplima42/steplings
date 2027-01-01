# Exercício 97: Mini GPS 3: você quis dizer?
#
# A pessoa digitou "Escloa". O GPS deve entender "Escola", que é o lugar com o
# nome mais parecido.
#
# A função distancia é a do exercício anterior ao projeto: quantas mudanças
# separam dois textos. O min precisa dela para saber o que é "o menor".
#
# Animação: quis_dizer(["Rio", "Sol"], "So")

import teste


def distancia(a, b):
    anterior = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        atual = [i]
        for j in range(1, len(b) + 1):
            trocar = anterior[j - 1] + (a[i - 1] != b[j - 1])
            atual.append(min(anterior[j] + 1, atual[j - 1] + 1, trocar))
        anterior = atual
    return anterior[len(b)]


def quis_dizer(lugares, digitado):
    return min(lugares)  # TODO: use key=, com a distância entre o lugar e o digitado


lugares = ["Casa", "Rio", "Escola", "Praça"]
teste.igual(quis_dizer(lugares, "Escloa"), "Escola")
teste.igual(quis_dizer(lugares, "Praca"), "Praça")
teste.igual(quis_dizer(lugares, "Caza"), "Casa")
teste.igual(quis_dizer(lugares, "Rio"), "Rio")
