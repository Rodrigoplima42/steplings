# Exercício 91: O troco com qualquer moeda
#
# Com moedas de 1, 3 e 4, o guloso erra o troco de 6. A tabela não erra: ela
# guarda o menor número de moedas para cada valor, de 0 até o pedido.
#
# Para um valor, teste cada moeda como a última: são 1 mais as moedas do que
# falta. Fique com a menor opção. A função fica com a última que testou.
#
# Animação: menos_moedas([1, 3, 4], 6)

import teste


def menos_moedas(moedas, pedido):
    tabela = [0]
    for valor in range(1, pedido + 1):
        melhor = float("inf")
        for moeda in moedas:
            if moeda <= valor:
                melhor = 1 + tabela[valor - moeda]  # TODO: só troque se for menor
        tabela.append(melhor)
    return tabela[pedido]


teste.igual(menos_moedas([1, 3, 4], 6), 2)
teste.igual(menos_moedas([1, 3, 4], 3), 1)
teste.igual(menos_moedas([1, 5, 10], 27), 5)
teste.igual(menos_moedas([1, 5, 10], 0), 0)
teste.igual(menos_moedas([5], 3), float("inf"))
