"""Grava o que muda a cada passo de uma chamada, para a tela mostrar o algoritmo andando."""

import ast

LIMITE_PASSOS = 1500
LIMITE_SEM_MUDAR = 50_000  # em um mapa, só entram os passos em que algo mudou nele
MAX_ITENS = 40
MAX_TEXTO = 60
MAX_CHAMADAS = 4
MAX_NOS = 31
LADO_MAXIMO = 60


class Chega(BaseException):
    """Passos demais para uma animação."""


class Gravador:
    def __init__(self, arquivo, arvore):
        self.arquivo = arquivo
        self.passos = []
        self.numero = 0
        self.mapa = None
        self.no_mapa = None  # o que o último quadro do mapa mostrava
        self.indices = _indices(arvore)

    def __call__(self, linha, quadro):
        codigo = quadro.f_code
        if codigo.co_name.startswith("<"):  # lambda ou gerador
            return
        self.numero += 1
        if len(self.passos) >= LIMITE_PASSOS or self.numero >= LIMITE_SEM_MUDAR:
            raise Chega
        variaveis = {}
        for nome, valor in quadro.f_locals.items():
            if nome == "self":  # dentro de um método, interessa o que o objeto guarda
                variaveis |= {f"self.{n}": descrever(v) for n, v in vars(valor).items()}
            elif not nome.startswith("_") and not callable(valor):
                variaveis[nome] = descrever(valor)
        parado = self._mapa_parado(variaveis)
        self.ultimo = {
            "numero": self.numero,
            "linha": linha,
            "funcao": codigo.co_name,
            "inicio": codigo.co_firstlineno,
            "variaveis": variaveis,
            "chamadas": self._chamadas(quadro),
        }
        if not parado:
            self.passos.append(self.ultimo)

    def _chamadas(self, quadro):
        """As funções que estão esperando, da mais antiga para a atual, como fatorial(3), fatorial(2)."""
        abertas = []
        while quadro:
            codigo = quadro.f_code
            if codigo.co_filename == self.arquivo and not codigo.co_name.startswith("<"):
                nomes = [n for n in codigo.co_varnames[: codigo.co_argcount] if n != "self"]
                valores = [descrever(quadro.f_locals[n])["texto"][:16] for n in nomes if n in quadro.f_locals]
                abertas.append(f"{codigo.co_name}({', '.join(valores)})")
            quadro = quadro.f_back
        abertas.reverse()
        return abertas if len(abertas) <= MAX_CHAMADAS else [f"({len(abertas) - MAX_CHAMADAS} antes)", *abertas[-MAX_CHAMADAS:]]

    def fechar(self):
        """O último passo entra sempre, para as variáveis baterem com o resultado."""
        if self.passos and self.passos[-1] is not self.ultimo:
            self.passos.append(self.ultimo)

    def _mapa_parado(self, variaveis):
        """Diz se há um mapa e nada mudou nele: nem o lugar do ratinho, nem os já visitados."""
        mapa = next((v for v in variaveis.values() if "grade" in v), None)
        self.mapa = mapa or self.mapa
        if not self.mapa:
            return False
        if not mapa and "lugar" in variaveis.get("lugar", {}):
            variaveis["mapa"] = self.mapa  # outra função continua a andar no mesmo mapa
        mostra = (variaveis.get("lugar"), [v["lugares"] for v in variaveis.values() if "lugares" in v])
        parado, self.no_mapa = mostra == self.no_mapa, mostra
        return parado


def _curto(valor, limite=MAX_TEXTO):
    texto = repr(valor)
    return texto if len(texto) <= limite else texto[: limite - 1] + "…"


def _lugar(valor):
    return isinstance(valor, tuple) and len(valor) == 2 and all(type(v) is int for v in valor)


def descrever(valor, limite=MAX_TEXTO):
    """O texto do valor e, se der para desenhar, os itens da lista, a grade ou os lugares dela."""
    if hasattr(valor, "proximo"):
        return {"texto": _corrente(valor)}
    if hasattr(valor, "esquerda") and hasattr(valor, "direita"):
        return {"texto": f"No({valor.valor!r})", "arvore": _arvore(valor)}
    d = {"texto": _curto(valor, limite)}
    if type(valor) is int:
        d["numero"] = valor
    elif _lugar(valor):
        d["lugar"] = valor
    elif _e_grade(valor):
        d["grade"] = ["".join(map(str, linha)) for linha in valor]
    elif _e_tabela(valor):
        d["tabela"] = [[_curto(casa) for casa in linha] for linha in valor]
    elif isinstance(valor, (list, tuple)) and len(valor) <= MAX_ITENS:
        d["itens"] = [_curto(v) for v in valor]
    if isinstance(valor, (set, dict)) and valor and all(map(_lugar, valor)):
        d["lugares"] = list(valor)
    return d


def _corrente(no):
    """Uma lista ligada: 3 → 5 → 8. Se ela dá a volta, mostra para onde."""
    partes, vistos = [], set()
    while no is not None and len(partes) < MAX_NOS:
        if id(no) in vistos:
            return " → ".join([*partes, f"volta para {no.valor!r}"])
        vistos.add(id(no))
        partes.append(repr(no.valor))
        no = no.proximo
    return " → ".join(partes) + (" → fim" if no is None else " → …")


def _arvore(raiz):
    """Uma árvore deitada: a raiz em cima e, em cada nível, primeiro o lado esquerdo."""
    prontas = []

    def ramo(no, recuo, marca, lado):
        if len(prontas) >= MAX_NOS:
            return
        prontas.append(f"{recuo}{marca}{lado}{no.valor!r}" if no else f"{recuo}{marca}{lado}·")
        if no and (no.esquerda or no.direita):
            mais = "" if not marca else "│  " if marca[0] == "├" else "   "
            ramo(no.esquerda, recuo + mais, "├─ ", "e: ")
            ramo(no.direita, recuo + mais, "└─ ", "d: ")

    ramo(raiz, "", "", "")
    return prontas


def _e_tabela(valor):
    return (
        isinstance(valor, list)
        and 1 < len(valor) <= 12
        and all(isinstance(linha, list) for linha in valor)
        and len({len(linha) for linha in valor}) == 1
        and 1 < len(valor[0]) <= 14
        and all(isinstance(casa, (int, str)) for linha in valor for casa in linha)
    )


def _e_grade(valor):
    return (
        isinstance(valor, (list, tuple))
        and 1 < len(valor) <= LADO_MAXIMO
        and all(isinstance(linha, (str, list)) for linha in valor)
        and len({len(linha) for linha in valor}) == 1
        and 1 < len(valor[0]) <= LADO_MAXIMO
        and all(len(str(casa)) == 1 for linha in valor for casa in linha)
        # Uma lista de palavras do mesmo tamanho não é um mapa.
        and any("#" in linha for linha in valor)
    )


def _nome(no):
    if isinstance(no, ast.Name):
        return no.id
    if isinstance(no, ast.Attribute) and isinstance(no.value, ast.Name) and no.value.id == "self":
        return f"self.{no.attr}"
    return ""


def _indices(arvore):
    """Que variáveis servem de posição em cada lista, em cada função: {"ordenar": {"lista": ["i", "j"]}}."""
    achados = {}
    for funcao in ast.walk(arvore):
        if not isinstance(funcao, ast.FunctionDef):
            continue
        listas = achados.setdefault(funcao.name, {})
        # Em meio = (inicio + fim) // 2, inicio e fim também são posições.
        vem_de = {}
        for no in ast.walk(funcao):
            if isinstance(no, ast.Assign) and isinstance(no.targets[0], ast.Name) and isinstance(no.value, (ast.Name, ast.BinOp)):
                nomes = [p.id for p in ast.walk(no.value) if isinstance(p, ast.Name)]
                vem_de.setdefault(no.targets[0].id, []).extend(nomes)
        for no in ast.walk(funcao):
            if isinstance(no, ast.Subscript) and _nome(no.value):
                nomes = listas.setdefault(_nome(no.value), [])
                for parte in ast.walk(no.slice):
                    if isinstance(parte, ast.Name):
                        nomes += [n for n in [parte.id, *vem_de.get(parte.id, [])] if n not in nomes]
    return achados
