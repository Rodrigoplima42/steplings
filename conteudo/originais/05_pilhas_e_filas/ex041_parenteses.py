# Exercício 41: Tudo o que abre, fecha
#
# Em um texto com (), [] e {}, tudo o que abre precisa fechar, e na ordem
# certa: o último que abriu é o primeiro que fecha.
#
#   "(a[b]c)"   certo
#   "(a[b)c]"   errado: o ) chegou com o [ ainda aberto
#
# A pilha guarda o que ainda está aberto. Quando chega algo que fecha, a
# função tira da pilha o último que abriu.
#
# Falta só uma coisa: conferir se os dois combinam. O PAR diz quem combina
# com quem: PAR[")"] é "(".
#
# Animação: fecha_certo("(a[b)c]")

import teste

PAR = {")": "(", "]": "[", "}": "{"}


def fecha_certo(texto):
    pilha = []
    for letra in texto:
        if letra in "([{":
            pilha.append(letra)
        elif letra in PAR:
            if not pilha:
                return False  # fechou sem ter aberto
            abriu = pilha.pop()
            # TODO: se abriu não for o par da letra, devolva False
    return len(pilha) == 0  # no fim, não pode sobrar nada aberto


teste.igual(fecha_certo("(a[b]c)"), True)
teste.igual(fecha_certo("sem nada"), True)
teste.igual(fecha_certo("(a[b)c]"), False)
teste.igual(fecha_certo("((a)"), False)
teste.igual(fecha_certo("a)"), False)
teste.igual(fecha_certo("{[()()]}"), True)
teste.passos(fecha_certo("(" * 500 + ")" * 500), limite=10_000)
