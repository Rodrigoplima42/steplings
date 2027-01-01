# Exercício 14: Um lê, o outro escreve
#
# Leve os zeros para o fim, sem mudar a ordem dos outros e sem criar outra
# lista.
#
# O lê passa por todos. O escreve marca onde vai o próximo que não é zero. Do
# jeito que está, o escreve nunca sai do lugar.
#
# Animação: zeros_no_fim([0, 5, 0, 3, 8])

import teste


def zeros_no_fim(lista):
    escreve = 0
    for le in range(len(lista)):
        if lista[le] != 0:
            lista[escreve], lista[le] = lista[le], lista[escreve]
            # TODO: a posição já foi usada: ande com o escreve
    return lista


teste.igual(zeros_no_fim([0, 5, 0, 3, 8]), [5, 3, 8, 0, 0])
teste.igual(zeros_no_fim([1, 2]), [1, 2])
teste.igual(zeros_no_fim([0, 0]), [0, 0])
teste.igual(zeros_no_fim([]), [])
