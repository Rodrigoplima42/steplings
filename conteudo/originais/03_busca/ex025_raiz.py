# Exercício 25: Procurar uma resposta
#
# Qual é o maior número inteiro que, multiplicado por ele mesmo, não passa de
# n? Para 30 é 5, porque 5 × 5 = 25 e 6 × 6 = 36.
#
# Não há lista nenhuma: a busca é entre as respostas possíveis, de 0 a n. Se o
# meio serve, ele é guardado, e a busca continua entre os maiores.
#
# Animação: raiz(30)

import teste


def raiz(n):
    inicio = 0
    fim = n
    resposta = 0
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if meio * meio <= n:
            resposta = meio
            fim = meio - 1  # TODO: o meio serve, então tente um maior
        else:
            fim = meio - 1
    return resposta


teste.igual(raiz(30), 5)
teste.igual(raiz(36), 6)
teste.igual(raiz(0), 0)
teste.igual(raiz(1), 1)
teste.igual(raiz(10**12), 10**6)
teste.passos(raiz(10**12), limite=300)
