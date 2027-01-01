# Exercício 54: Quem se inscreveu duas vezes?
#
# A função diz se há algum nome repetido. A resposta está certa, mas ela
# compara cada nome com todos os outros. Com 500 inscritos, passa de 200 mil
# passos.
#
# Reescreva a função para olhar cada nome uma vez só.
#
# Animação: tem_repetido(["Ana", "Rui", "Bia", "Leo", "Rui"])

import teste


def tem_repetido(nomes):
    vistos = set()
    for nome in nomes:
        if nome in vistos:
            return True
        vistos.add(nome)
    return False


teste.igual(tem_repetido(["Ana", "Rui", "Bia", "Rui"]), True)
teste.igual(tem_repetido(["Ana", "Rui", "Bia"]), False)
teste.igual(tem_repetido([]), False)

inscritos = [f"pessoa {n}" for n in range(500)]
teste.igual(tem_repetido(inscritos), False)
teste.passos(tem_repetido(inscritos), limite=10_000)
