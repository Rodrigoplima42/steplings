# Exercício 2: Parar na hora certa
#
# A função diz se fez frio abaixo de zero em algum dia. Ela acerta, mas
# continua olhando os outros dias mesmo depois de achar um.
#
# Faça com que ela pare assim que souber a resposta.
#
# Animação: fez_gelo([12, -3, 8, 15, 20])

import teste


def fez_gelo(temperaturas):
    achou = False
    for t in temperaturas:
        if t < 0:
            achou = True  # TODO: aqui a resposta já é certa: devolva True
    return achou


teste.igual(fez_gelo([12, -3, 8]), True)
teste.igual(fez_gelo([12, 3, 8]), False)

ano = [-1] + [20] * 364
teste.igual(fez_gelo(ano), True)
teste.passos(fez_gelo(ano), limite=10)
