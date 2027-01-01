# Exercício 4: A mesma conta toda vez
#
# A nota de cada aluno vira uma porcentagem da maior nota da turma. Está
# certo, mas a função procura a maior nota de novo para cada aluno.
#
# A maior nota não muda. Calcule-a uma vez, antes do laço.
#
# Animação: porcentagens([5, 10, 8])

import teste


def porcentagens(notas):
    prontas = []
    for nota in notas:
        maior = max(notas)  # TODO: isto não precisa se repetir
        prontas.append(nota * 100 // maior)
    return prontas


teste.igual(porcentagens([5, 10, 8]), [50, 100, 80])
teste.igual(porcentagens([4]), [100])

turma = list(range(1, 501))
teste.igual(porcentagens(turma)[-1], 100)
teste.passos(porcentagens(turma), limite=3_000)
