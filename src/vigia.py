"""Roda um exercício em um processo separado e anota em um arquivo o erro que o derrubou.

Uso: vigia.py <anotação> <raiz do steplings> <exercício> [chamada]

Com uma chamada, como "ordenar([3, 1, 2])", as verificações do exercício não rodam: só a chamada, e
cada passo dela vai para a anotação.
"""

import ast
import json
import os
import sys
import traceback
import types

import passos
from gravador import Chega, Gravador, descrever


def main():
    anotacao, raiz, arquivo, *chamada = sys.argv[1:]

    def anotar(**dados):
        with open(anotacao, "w", encoding="utf-8") as saida:
            json.dump(dados, saida)
        return 1

    with open(arquivo, "rb") as entrada:
        fonte = entrada.read()
    try:
        # Esta compilação é só pelos erros e avisos, com o código como o aluno o escreveu.
        compile(fonte, arquivo, "exec", dont_inherit=True)
        arvore = ast.parse(fonte, arquivo)
    except SyntaxError as erro:
        mensagem = f"{type(erro).__name__}: {erro.msg}"
        return anotar(rodou=False, mensagem=mensagem, linha=erro.lineno or 0, coluna=erro.offset or 0)

    gravador = Gravador(arquivo, arvore) if chamada else None
    if gravador:
        arvore.body = [no for no in arvore.body if not _so_verifica(no)]
    codigo = compile(passos.preparar(arvore), arquivo, "exec", dont_inherit=True)

    # Daqui em diante, tudo deve parecer um "python3 exercicio.py" comum.
    modulo = types.ModuleType("__main__")
    modulo.__file__ = arquivo
    modulo.__dict__.update(passos.AJUDANTES)
    sys.modules["__main__"] = modulo
    sys.argv = [arquivo]
    sys.path[0] = os.path.dirname(arquivo)
    sys.path.append(raiz)  # onde está o teste.py
    fim = ""
    try:
        exec(codigo, modulo.__dict__)
        if gravador:
            _dar_nomes(modulo)
            passos.zerar()
            passos.gravador = gravador
            valor = eval(chamada[0], modulo.__dict__)
            fim = f"Terminou e devolveu {descrever(valor, limite=200)['texto']}"
    except SystemExit:
        raise
    except Chega:
        fim = f"Parei a animação em {len(gravador.passos)} passos. O programa pode não ter fim."
    except BaseException as erro:
        mensagem = "".join(traceback.TracebackException.from_exception(erro).format_exception_only()).strip()
        if not gravador:
            return anotar(rodou=True, mensagem=mensagem, linha=linha_no(arquivo, erro), coluna=0)
        fim = f"Um erro parou o programa: {mensagem}"
    if gravador:
        passos.gravador = None
        gravador.fechar()
        anotar(passos=gravador.passos, indices=gravador.indices, fim=fim)
    return 0


def _dar_nomes(modulo):
    """Na animação, um objeto do exercício aparece como No(5), e não com o endereço dele na memória."""
    for classe in vars(modulo).values():
        if isinstance(classe, type) and classe.__module__ == "__main__" and "__repr__" not in vars(classe):
            classe.__repr__ = lambda self: f"{type(self).__name__}({getattr(self, 'valor', '')!r})".replace("('')", "()")


def _so_verifica(no):
    """Uma linha solta que chama algo, como teste.igual(...) ou print(...)."""
    return isinstance(no, ast.Expr) and isinstance(no.value, ast.Call)


def linha_no(arquivo, erro):
    """A linha mais funda que é do exercício, e não de um módulo que ele usa."""
    return max(
        (
            (profundidade, quadro.lineno)
            for profundidade, quadro in enumerate(traceback.extract_tb(erro.__traceback__))
            if quadro.filename == arquivo
        ),
        default=(0, 0),
    )[1]


sys.exit(main())
