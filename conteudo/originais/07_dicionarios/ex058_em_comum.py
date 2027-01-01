# Exercício 58: Quem está nas duas listas
#
# Quais convidados da festa também foram ao casamento? A função está certa, mas
# o "in" em uma lista olha nome por nome, e isso se repete para cada convidado.
#
# Mude só a linha marcada, para a procura ficar rápida.
#
# Animação: em_comum(["Ana", "Rui", "Bia"], ["Bia", "Leo", "Ana"])

import teste


def em_comum(festa, casamento):
    foram = casamento  # TODO: que tipo procura direto, sem olhar um por um?
    nos_dois = []
    for nome in festa:
        if nome in foram:
            nos_dois.append(nome)
    return nos_dois


teste.igual(em_comum(["Ana", "Rui", "Bia"], ["Bia", "Leo", "Ana"]), ["Ana", "Bia"])
teste.igual(em_comum(["Ana"], []), [])

a = [f"pessoa {n}" for n in range(500)]
b = [f"pessoa {n}" for n in range(400, 900)]
teste.igual(len(em_comum(a, b)), 100)
teste.passos(em_comum(a, b), limite=5_000)
