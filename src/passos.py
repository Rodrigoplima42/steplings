"""Conta os passos do código do aluno e, se pedido, grava cada um para a animação.

Um passo é uma linha executada dentro de uma função. O que esconde um laço custa mais: "x in lista"
olha item por item, sorted() ordena, uma fatia copia. Para isso, o código é reescrito antes de rodar:
cada linha ganha uma chamada a __passo__, sem mudar os números das linhas.
"""

import ast
import bisect
import heapq
import math
import sys
from collections import Counter, deque
from collections.abc import ValuesView
from operator import length_hint

total = 0
gravador = None  # recebe (linha, quadro) a cada passo, quando há animação

SEQUENCIAS = (list, tuple, str, deque)
PERCORREM = (sum, min, max, list, tuple, set, frozenset, any, all, dict)
METODOS = {"index", "count", "remove", "insert", "pop", "popleft", "appendleft", "copy", "reverse", "extend", "sort"}


def zerar():
    global total
    total = 0


def _somar(quantos):
    global total
    total += quantos


def _passo(linha):
    global total
    total += 1
    if gravador:
        gravador(linha, sys._getframe(1))
    return True


def _cortes(quantos):
    """Quantas vezes dá para dividir ao meio."""
    return max(1, math.ceil(math.log2(quantos + 1)))


# O custo das funções da biblioteca, a partir do primeiro argumento.
BIBLIOTECA = {
    heapq.heappush: lambda monte, *_: _cortes(len(monte)),
    heapq.heappop: lambda monte, *_: _cortes(len(monte)),
    heapq.heappushpop: lambda monte, *_: _cortes(len(monte)),
    heapq.heapreplace: lambda monte, *_: _cortes(len(monte)),
    heapq.heapify: lambda monte, *_: len(monte),
    heapq.nlargest: lambda n, itens, *_: length_hint(itens, 0) * _cortes(n),
    heapq.nsmallest: lambda n, itens, *_: length_hint(itens, 0) * _cortes(n),
    bisect.bisect_left: lambda lista, *_: _cortes(len(lista)),
    bisect.bisect_right: lambda lista, *_: _cortes(len(lista)),
    bisect.insort_left: lambda lista, item, *_: _cortes(len(lista)) + len(lista) - bisect.bisect_left(lista, item),
    bisect.insort_right: lambda lista, item, *_: _cortes(len(lista)) + len(lista) - bisect.bisect_right(lista, item),
    Counter: lambda itens=(), *_: length_hint(itens, 0),
}
METODOS |= {f.__name__ for f in BIBLIOTECA} | {"bisect", "insort"}


def _da_biblioteca(funcao):
    """A função com o custo dela, ou None se ela não está na tabela."""
    try:
        custo = BIBLIOTECA.get(funcao)
    except TypeError:  # o que não tem hash não está lá
        return None
    if not custo:
        return None

    def contada(*valores, **opcoes):
        try:
            _somar(custo(*valores))
        except TypeError:
            pass  # a chamada está errada, e a própria função vai dizer
        return funcao(*valores, **opcoes)

    return contada


def _contem(item, onde):
    if isinstance(onde, ValuesView):
        _somar(len(onde))
        return item in onde
    if not isinstance(onde, SEQUENCIAS):
        return item in onde
    achou = item in onde
    if isinstance(onde, str):
        _somar(onde.find(item) if achou else len(onde))
    else:
        _somar(onde.index(item) if achou else len(onde))
    return achou


def _criado(valor):
    """O resultado de uma fatia ou de um +. Se é uma sequência nova, cada item foi copiado."""
    if isinstance(valor, SEQUENCIAS):
        _somar(len(valor))
    return valor


def _somado(valor):
    """O lado direito de um +=. Juntar uma lista a outra copia os itens dela."""
    if isinstance(valor, (list, tuple, deque)):
        _somar(len(valor))
    return valor


def _ordenar(quantos):
    _somar(quantos * max(1, math.ceil(math.log2(quantos))) if quantos else 0)


def _funcao(funcao):
    if contada := _da_biblioteca(funcao):
        return contada
    if funcao is sorted:

        def contada(itens, /, **opcoes):
            resultado = sorted(itens, **opcoes)
            _ordenar(len(resultado))
            return resultado

        return contada
    if any(funcao is f for f in PERCORREM):

        def contada(*valores, **opcoes):
            # Um gerador já conta os próprios passos, e não diz o tamanho.
            _somar(length_hint(valores[0], 0) if len(valores) == 1 else len(valores))
            return funcao(*valores, **opcoes)

        return contada
    return funcao


def _metodo(objeto, nome):
    metodo = getattr(objeto, nome)
    if contada := _da_biblioteca(metodo):
        return contada
    if not isinstance(objeto, SEQUENCIAS):
        return metodo

    def contado(*valores, **opcoes):
        antes = len(objeto)
        if nome == "sort":
            _ordenar(antes)
        elif nome == "extend":
            _somar(length_hint(valores[0], 0) if valores else 0)
        elif nome in ("count", "copy", "reverse"):
            _somar(antes)
        elif nome in ("index", "remove") and valores:
            # O remove ainda puxa os que estão depois, então passa pela lista toda.
            _somar(objeto.index(*valores) if nome == "index" and valores[0] in objeto else antes)
        elif nome in ("pop", "insert") and valores and isinstance(objeto, list) and isinstance(valores[0], int):
            posicao = valores[0] if valores[0] >= 0 else antes + valores[0]
            _somar(max(0, antes - posicao - (nome == "pop")))
        return metodo(*valores, **opcoes)

    return contado


AJUDANTES = {
    "__passo__": _passo,
    "__contem__": _contem,
    "__criado__": _criado,
    "__somado__": _somado,
    "__funcao__": _funcao,
    "__metodo__": _metodo,
}


def preparar(arvore):
    """Muda só o que está dentro de funções: as verificações, fora delas, não contam."""
    for no in arvore.body:
        if isinstance(no, (ast.FunctionDef, ast.ClassDef)):
            _Contador().visit(no)
    return ast.fix_missing_locations(arvore)


def _chamada(modelo, nome, *argumentos):
    novo = ast.Call(ast.Name(nome, ast.Load()), list(argumentos), [])
    for no in ast.walk(novo):
        if not hasattr(no, "lineno"):
            ast.copy_location(no, modelo)
    return novo


class _Contador(ast.NodeTransformer):
    def _marca(self, no):
        return _chamada(no, "__passo__", ast.Constant(no.lineno))

    def _bloco(self, linhas):
        prontas = []
        for posicao, linha in enumerate(linhas):
            texto = posicao == 0 and isinstance(linha, ast.Expr) and isinstance(linha.value, ast.Constant)
            # O while conta a cada volta, na condição. As linhas abaixo não são executadas.
            if not texto and not isinstance(linha, (ast.While, ast.Global, ast.Nonlocal)):
                prontas.append(ast.copy_location(ast.Expr(self._marca(linha)), linha))
            prontas.append(self.visit(linha))
        return prontas

    def generic_visit(self, no):
        em_classe = isinstance(no, ast.ClassDef)
        for campo, valor in ast.iter_fields(no):
            if campo in ("body", "orelse", "finalbody") and isinstance(valor, list) and not em_classe:
                setattr(no, campo, self._bloco(valor))
            elif isinstance(valor, list):
                valor[:] = [self.visit(v) if isinstance(v, ast.AST) else v for v in valor]
            elif isinstance(valor, ast.AST):
                setattr(no, campo, self.visit(valor))
        return no

    def visit_While(self, no):
        marca = self._marca(no)
        self.generic_visit(no)
        no.test = ast.copy_location(ast.BoolOp(ast.And(), [marca, no.test]), no.test)
        return no

    def visit_For(self, no):
        marca = ast.copy_location(ast.Expr(self._marca(no)), no)
        self.generic_visit(no)
        no.body.insert(0, marca)
        return no

    def visit_Lambda(self, no):
        marca = self._marca(no)
        self.generic_visit(no)
        no.body = ast.copy_location(ast.BoolOp(ast.And(), [marca, no.body]), no.body)
        return no

    def visit_comprehension(self, no):
        marca = self._marca(no.target)
        self.generic_visit(no)
        no.ifs.insert(0, marca)
        return no

    def visit_Compare(self, no):
        self.generic_visit(no)
        if len(no.ops) != 1 or not isinstance(no.ops[0], (ast.In, ast.NotIn)):
            return no
        novo = _chamada(no, "__contem__", no.left, no.comparators[0])
        if isinstance(no.ops[0], ast.NotIn):
            novo = ast.copy_location(ast.UnaryOp(ast.Not(), novo), no)
        return novo

    def visit_Subscript(self, no):
        self.generic_visit(no)
        if isinstance(no.ctx, ast.Load) and isinstance(no.slice, ast.Slice):
            return _chamada(no, "__criado__", no)
        return no

    def visit_BinOp(self, no):
        self.generic_visit(no)
        return _chamada(no, "__criado__", no) if isinstance(no.op, ast.Add) else no

    def visit_AugAssign(self, no):
        self.generic_visit(no)
        if isinstance(no.op, ast.Add):
            no.value = _chamada(no.value, "__somado__", no.value)
        return no

    def visit_Call(self, no):
        self.generic_visit(no)
        if isinstance(no.func, ast.Name):
            # super() precisa ser chamado direto para achar a classe.
            if no.func.id != "super":
                no.func = _chamada(no.func, "__funcao__", no.func)
        elif isinstance(no.func, ast.Attribute) and no.func.attr in METODOS:
            no.func = _chamada(no.func, "__metodo__", no.func.value, ast.Constant(no.func.attr))
        return no
