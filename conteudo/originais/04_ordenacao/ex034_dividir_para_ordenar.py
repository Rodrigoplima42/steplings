# Exercício 34: Dividir, ordenar, juntar
#
# Para ordenar uma lista grande: divida ao meio, ordene cada metade e junte as
# duas. E como ordenar cada metade? Do mesmo jeito!
#
# Só que falta dizer quando parar de dividir, e a função se chama para sempre.
#
# Animação: ordenar([6, 3, 8, 1])

import teste


def juntar(a, b):
    junta = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            junta.append(a[i])
            i += 1
        else:
            junta.append(b[j])
            j += 1
    return junta + a[i:] + b[j:]


def ordenar(lista):
    # TODO: uma lista com 0 ou 1 item já está em ordem: devolva a própria lista
    meio = len(lista) // 2
    return juntar(ordenar(lista[:meio]), ordenar(lista[meio:]))


teste.igual(ordenar([6, 3, 8, 1]), [1, 3, 6, 8])
teste.igual(ordenar([5]), [5])
teste.igual(ordenar([]), [])

ao_contrario = list(range(1000, 0, -1))
teste.igual(ordenar(ao_contrario)[0], 1)
teste.passos(ordenar(ao_contrario), limite=120_000)
