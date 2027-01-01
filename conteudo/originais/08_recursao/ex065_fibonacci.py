# Exercício 65: Não calcule duas vezes
#
# Na sequência 0, 1, 1, 2, 3, 5, 8, cada número é a soma dos dois anteriores. A
# função se chama duas vezes, e as mesmas contas se repetem milhares de vezes.
#
# O dicionário prontos é para guardar o que já foi calculado. Ele é consultado,
# mas ninguém guarda nada.
#
# Animação: fib(5)

import teste

prontos = {}


def fib(n):
    if n < 2:
        return n
    if n in prontos:
        return prontos[n]
    resposta = fib(n - 1) + fib(n - 2)
    # TODO: guarde a resposta em prontos, com a chave n
    return resposta


teste.igual(fib(7), 13)
teste.igual(fib(1), 1)
teste.igual(fib(20), 6765)
prontos.clear()
teste.passos(fib(20), limite=300)
