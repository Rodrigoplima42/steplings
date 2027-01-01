# Exercício 42: Ctrl+Z
#
# O editor guarda uma cópia do texto antes de cada mudança. Quando chega um
# "desfazer", o texto volta a ser o da última cópia.
#
# Falta essa volta: hoje o "desfazer" não faz nada.
#
# Animação: editar(["oi", " mundo", "desfazer", "!"])

import teste


def editar(comandos):
    texto = ""
    antes = []
    for comando in comandos:
        if comando != "desfazer":
            antes.append(texto)
            texto += comando
        elif antes:
            pass  # TODO: o texto volta a ser o último que foi guardado
    return texto


teste.igual(editar(["oi", " mundo"]), "oi mundo")
teste.igual(editar(["oi", " mundo", "desfazer", "!"]), "oi!")
teste.igual(editar(["a", "b", "c", "desfazer", "desfazer"]), "a")
teste.igual(editar(["desfazer", "a"]), "a")
