# Exercício 20: Adivinhe o número
#
# Na lista em ordem, a busca binária olha o item do meio e joga fora a metade
# onde o procurado não pode estar. Com 1.000 itens, bastam umas 10 olhadas.
#
# A busca vai de inicio até fim, e os dois ainda podem ser o procurado.
#
# Esta aqui às vezes desiste cedo demais. Aperte v para ver onde.
#
# Animação: buscar([3, 8, 12, 20, 31, 44, 57], 57)

import teste


def buscar(lista, procurado):
    """A posição do procurado, ou -1 se ele não está na lista."""
    inicio = 0
    fim = len(lista) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == procurado:
            return meio
        if lista[meio] < procurado:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1


numeros = [3, 8, 12, 20, 31, 44, 57]
teste.igual(buscar(numeros, 20), 3)
teste.igual(buscar(numeros, 57), 6)
teste.igual(buscar(numeros, 3), 0)
teste.igual(buscar(numeros, 13), -1)
teste.igual(buscar([], 5), -1)

mil = list(range(1000))
teste.igual(buscar(mil, 999), 999)
teste.passos(buscar(mil, 999), limite=100)
