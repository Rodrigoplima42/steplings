# Exercício 84: Separar em dois times
#
# Algumas pessoas não podem ficar no mesmo time. Dá para dividir todas em dois?
#
# Ponha a primeira no time 1, os rivais dela no time 2, os rivais deles no 1... Se
# em algum momento dois rivais estão no mesmo time, não dá. Falta perceber isso.
#
# Animação: da_para_dividir({"a": ["b", "c"], "b": ["a", "c"], "c": ["a", "b"]})

import teste


def da_para_dividir(rivais):
    time = {}
    for primeira in rivais:
        if primeira in time:
            continue
        time[primeira] = 1
        esperando = [primeira]
        while esperando:
            pessoa = esperando.pop()
            for rival in rivais[pessoa]:
                if rival not in time:
                    time[rival] = 3 - time[pessoa]  # 1 vira 2, e 2 vira 1
                    esperando.append(rival)
                # TODO: se o rival já tem time, e é o mesmo da pessoa, devolva False
    return True


teste.igual(da_para_dividir({"a": ["b"], "b": ["a"]}), True)
teste.igual(da_para_dividir({"a": ["b", "c"], "b": ["a", "c"], "c": ["a", "b"]}), False)
quadrado = {"a": ["b", "d"], "b": ["a", "c"], "c": ["b", "d"], "d": ["c", "a"]}
teste.igual(da_para_dividir(quadrado), True)
