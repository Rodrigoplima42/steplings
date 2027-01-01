# Exercício 37: Ordenar sem comparar
#
# As notas vão de 0 a 10. Então nem é preciso comparar: conte quantas vezes cada
# nota aparece e escreva as notas de volta, na ordem.
#
#   notas        [7, 10, 7, 0]
#   quantas de cada   0: 1   7: 2   10: 1
#   resposta     [0, 7, 7, 10]
#
# Na hora de escrever, a função põe cada nota uma vez só.
#
# Animação: ordenar_notas([3, 1, 3, 0])

import teste


def ordenar_notas(notas):
    quantas = [0] * 11
    for nota in notas:
        quantas[nota] += 1
    prontas = []
    for nota in range(11):
        if quantas[nota] > 0:  # TODO: repita a nota as vezes que ela apareceu
            prontas.append(nota)
    return prontas


teste.igual(ordenar_notas([3, 1, 0]), [0, 1, 3])
teste.igual(ordenar_notas([7, 10, 7, 0]), [0, 7, 7, 10])
teste.igual(ordenar_notas([]), [])

escola = [n % 11 for n in range(2000)]
teste.igual(ordenar_notas(escola)[-1], 10)
teste.passos(ordenar_notas(escola), limite=12_000)
