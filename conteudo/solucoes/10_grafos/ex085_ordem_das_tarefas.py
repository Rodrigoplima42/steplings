# Exercício 85: O que vem antes
#
# Para fazer um bolo, cada tarefa espera outras terminarem. Em que ordem fazer
# tudo?
#
# Comece pelas que não esperam ninguém. Quando uma termina, as que dependiam dela
# esperam uma a menos. Quem chega a zero está liberado. Falta liberar.
#
# Animação: ordenar({"misturar": ["assar"], "untar": ["assar"], "assar": ["comer"], "comer": []})

from collections import deque

import teste


def ordenar(libera):
    """libera[t] são as tarefas que dependem de t. Devolve None se for impossível."""
    esperam = {t: 0 for t in libera}
    for tarefa in libera:
        for depois in libera[tarefa]:
            esperam[depois] += 1
    prontas = deque(t for t in libera if esperam[t] == 0)
    ordem = []
    while prontas:
        tarefa = prontas.popleft()
        ordem.append(tarefa)
        for depois in libera[tarefa]:
            esperam[depois] -= 1
            if esperam[depois] == 0:
                prontas.append(depois)
    return ordem if len(ordem) == len(libera) else None


bolo = {"misturar": ["assar"], "untar": ["assar"], "assar": ["comer"], "comer": []}
teste.igual(ordenar(bolo), ["misturar", "untar", "assar", "comer"])
teste.igual(ordenar({"a": []}), ["a"])
teste.igual(ordenar({"ovo": ["galinha"], "galinha": ["ovo"]}), None)
