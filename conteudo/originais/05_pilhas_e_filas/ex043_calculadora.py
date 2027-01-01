# Exercício 43: A calculadora de pilha
#
# Algumas calculadoras recebem os números antes da operação: "7 2 -" é 7 - 2.
# Não é preciso usar parênteses.
#
# Cada número vai para a pilha. Uma operação tira os dois últimos, faz a conta e
# põe o resultado de volta. Aqui, a subtração sai ao contrário.
#
# Animação: calcular("8 3 2 * -")

import teste


def calcular(conta):
    pilha = []
    for parte in conta.split():
        if parte not in ("+", "-", "*"):
            pilha.append(int(parte))
            continue
        # TODO: em "7 2 -", quem sai primeiro da pilha é o 2, que é o b
        a = pilha.pop()
        b = pilha.pop()
        if parte == "+":
            pilha.append(a + b)
        elif parte == "-":
            pilha.append(a - b)
        else:
            pilha.append(a * b)
    return pilha.pop()


teste.igual(calcular("2 3 +"), 5)
teste.igual(calcular("7 2 -"), 5)
teste.igual(calcular("8 3 2 * -"), 2)
teste.igual(calcular("1 2 + 3 4 + *"), 21)
