# Exercício 63: Um dígito de cada vez
#
# A soma dos dígitos de 472 é 13. O último dígito é 472 % 10, que dá 2. O resto
# do número é 472 // 10, que dá 47.
#
# Então: a soma de 472 é 2 mais a soma de 47. A função passa adiante o pedaço
# errado.
#
# Animação: soma_digitos(472)

import teste


def soma_digitos(n):
    if n < 10:
        return n
    return n % 10 + soma_digitos(n % 10)  # TODO: some o último com a soma do resto


teste.igual(soma_digitos(472), 13)
teste.igual(soma_digitos(5), 5)
teste.igual(soma_digitos(1000), 1)
teste.igual(soma_digitos(99_999), 45)
