# Exercício 88: O troco com menos moedas
#
# Para dar o troco com poucas moedas, use sempre a maior que couber. Com 80
# centavos: 50, 25 e 5.
#
# As moedas já estão da maior para a menor. A função usa cada uma no máximo uma
# vez, mas às vezes é preciso repetir.
#
# Animação: troco(95)

import teste

MOEDAS = [100, 50, 25, 10, 5]


def troco(centavos):
    usadas = []
    for moeda in MOEDAS:
        if centavos >= moeda:  # TODO: repita enquanto a moeda couber
            usadas.append(moeda)
            centavos -= moeda
    return usadas


teste.igual(troco(80), [50, 25, 5])
teste.igual(troco(95), [50, 25, 10, 10])
teste.igual(troco(300), [100, 100, 100])
teste.igual(troco(0), [])
