# Exercício 23: Onde o novo entra
#
# Um aluno novo chegou à fila, que é por ordem de altura. Em que posição ele
# entra para a fila continuar em ordem?
#
# A busca binária termina com o inicio exatamente nesse lugar, mas a função
# devolve outra coisa.
#
# Animação: onde_entra([150, 160, 170, 180], 165)

import teste


def onde_entra(alturas, nova):
    inicio = 0
    fim = len(alturas) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if alturas[meio] < nova:
            inicio = meio + 1
        else:
            fim = meio - 1
    return meio  # TODO: que variável parou no lugar certo?


teste.igual(onde_entra([150, 160, 170, 180], 165), 2)
teste.igual(onde_entra([150, 160, 170, 180], 200), 4)
teste.igual(onde_entra([150, 160, 170, 180], 100), 0)
teste.igual(onde_entra([150], 155), 1)
