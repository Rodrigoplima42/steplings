# Exercício 11: De trás para a frente
#
# "arara" e "ovo" são iguais lidas dos dois lados. A função compara a primeira
# letra com a última, depois a segunda com a penúltima...
#
# Falta dizer o que fazer quando as duas letras são diferentes.
#
# Animação: palindromo("radar")

import teste


def palindromo(palavra):
    esquerda = 0
    direita = len(palavra) - 1
    while esquerda < direita:
        # TODO: se as letras das duas pontas forem diferentes, devolva False
        esquerda += 1
        direita -= 1
    return True


teste.igual(palindromo("arara"), True)
teste.igual(palindromo("abba"), True)
teste.igual(palindromo("arado"), False)
teste.igual(palindromo("abca"), False)
teste.igual(palindromo("a"), True)
