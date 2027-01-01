# Exercício 60: Como um dicionário funciona
#
# Como o dicionário vai direto ao lugar certo? Ele faz uma conta com a chave, e o
# resultado é o número da gaveta. Para achar, faz a mesma conta.
#
# Aqui a conta soma o código das letras. Ela pode passar da última gaveta, e aí
# é preciso dar a volta. O % faz isso: o resto da divisão nunca passa do limite.
#
# Animação: guardar_e_ler([("ana", 9), ("rui", 7)], "rui")

import teste

GAVETAS = 8


def gaveta(chave):
    soma = 0
    for letra in chave:
        soma += ord(letra)
    return soma  # TODO: dê a volta: o resto da divisão por GAVETAS


def guardar_e_ler(pares, procurada):
    armario = [[] for _ in range(GAVETAS)]
    for chave, valor in pares:
        armario[gaveta(chave)].append((chave, valor))
    for chave, valor in armario[gaveta(procurada)]:
        if chave == procurada:
            return valor
    return None


teste.igual(gaveta("a"), 1)
teste.igual(guardar_e_ler([("ana", 9), ("rui", 7)], "rui"), 7)
teste.igual(guardar_e_ler([("roma", 1), ("amor", 2)], "amor"), 2)
teste.igual(guardar_e_ler([("ana", 9)], "leo"), None)
