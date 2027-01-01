"""Colore os exemplos de código da teoria, como um editor faria."""

import keyword
import re

from terminal import amarelo, ciano, magenta, verde

# A ordem importa: dentro de um texto ou de um comentário, nada mais é colorido.
PARTES = re.compile(
    r"""
    (?P<texto>[fr]?(?:"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'))
    |(?P<comentario>\#.*)
    |(?P<palavra>\b(?:PALAVRAS)\b|^[ ]*(?:match|case)\b(?=.*:$))
    |(?P<tipo>\b[A-Z]\w*|@\w+)
    |(?P<numero>\b\d[\d_]*(?:\.\d+)?\b)
    """.replace("PALAVRAS", "|".join(keyword.kwlist)),
    re.VERBOSE | re.MULTILINE,
)
CORES = {"texto": amarelo, "comentario": verde, "palavra": magenta, "tipo": ciano, "numero": amarelo}


def colorir(codigo):
    return PARTES.sub(lambda parte: CORES[parte.lastgroup](parte[0]), codigo)
