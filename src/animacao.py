"""O algoritmo andando: o código, com a linha da vez, e as variáveis desenhadas embaixo."""

import shutil

from terminal import amarelo, apagado, ciano, inverso, limpar
from terminal import magenta, negrito, verde, vermelho

VELOCIDADES = [1.5, 0.8, 0.4, 0.2, 0.08]  # segundos em cada passo
AJUDA = "[espaço] tocar/parar  [→] próximo  [←] anterior  [i] início  [+] [-] velocidade  [s] voltar"


def tocar(exercicio, animacao, terminal):
    atual, tocando, velocidade = 0, True, 1
    ultimo = len(animacao["passos"])  # o quadro depois do último passo mostra o resultado
    while True:
        limpar()
        print(quadro(exercicio, animacao, atual))
        estado = "tocando" if tocando else "parado"
        print(f"\n{apagado(estado + f', velocidade {velocidade + 1} de {len(VELOCIDADES)}')}\n{AJUDA}", flush=True)
        tecla = terminal.tecla(VELOCIDADES[velocidade] if tocando else None)
        match tecla.lower() if tecla else tecla:
            case None:
                atual = min(atual + 1, ultimo)
                tocando = atual < ultimo
            case " ":
                if atual == ultimo:
                    atual, tocando = 0, True
                else:
                    tocando = not tocando
            case "→" | "n" | "\n":
                atual, tocando = min(atual + 1, ultimo), False
            case "←" | "a":
                atual, tocando = max(atual - 1, 0), False
            case "i":
                atual, tocando = 0, False
            case "+" | "=":
                velocidade = min(velocidade + 1, len(VELOCIDADES) - 1)
            case "-":
                velocidade = max(velocidade - 1, 0)
            case "s" | "q" | "v" | "\x1b" | "":
                return


def quadro(exercicio, animacao, numero):
    """O desenho de um passo, como texto. O número depois do último é o do resultado."""
    passos = animacao["passos"]
    colunas, linhas = shutil.get_terminal_size()
    no_fim = numero == len(passos)
    passo = passos[min(numero, len(passos) - 1)]
    variaveis = desenhar_variaveis(passo["variaveis"], animacao["indices"].get(passo["funcao"], {}), colunas)
    cabecalho = [
        negrito(f"{exercicio.titulo} · {animacao['chamada']}"),
        apagado(f"passo {passo['numero']} de {passos[-1]['numero']}"),
        "",
    ]
    if len(passo["chamadas"]) > 1:
        cabecalho.insert(2, apagado(" → ".join(passo["chamadas"])[: colunas - 1]))
    # O fim, os botões e as linhas em branco ocupam umas 8.
    sobra = max(5, linhas - len(cabecalho) - len(variaveis) - 8)
    partes = cabecalho + codigo(animacao["codigo"], passo, no_fim, sobra, colunas) + [""] + variaveis
    if no_fim:
        cor = verde if animacao["fim"].startswith("Terminou") else vermelho
        partes += ["", cor(negrito(animacao["fim"]))]
    return "\n".join(partes)


def codigo(fonte, passo, no_fim, altura, largura):
    """A função inteira ou, se não couber, só o pedaço em volta da linha da vez."""
    inicio = passo["inicio"] - 1
    fim = inicio + 1
    while fim < len(fonte) and (not fonte[fim].strip() or fonte[fim].startswith((" ", "\t"))):
        fim += 1
    while not fonte[fim - 1].strip():
        fim -= 1
    if fim - inicio > altura:
        inicio = max(inicio, min(passo["linha"] - 1 - altura // 2, fim - altura))
        fim = inicio + altura
    prontas = []
    for numero in range(inicio + 1, fim + 1):
        texto = fonte[numero - 1].expandtabs(4)[: largura - 9]
        if numero == passo["linha"] and not no_fim:
            prontas.append(amarelo(f"{numero:4} ▶ ") + negrito(texto))
        else:
            prontas.append(apagado(f"{numero:4} │ ") + texto)
    return prontas


def desenhar_variaveis(variaveis, indices, largura):
    prontas = []
    posicoes = {n for nomes in indices.values() for n in nomes}
    tem_mapa = any("grade" in v for v in variaveis.values())
    for nome, v in variaveis.items():
        # O mapa ocupa quase a tela toda, e já mostra os lugares visitados.
        if tem_mapa and (nome in posicoes or "lugares" in v):
            continue
        if "grade" in v:
            prontas += grade(v["grade"], variaveis)
        elif "arvore" in v:
            prontas += [f"  {ciano(nome)}:"] + ["    " + linha for linha in v["arvore"]]
        elif "tabela" in v:
            prontas += tabela(nome, v["tabela"])
        elif v.get("itens"):
            apontam = [(n, variaveis[n]["numero"]) for n in indices.get(nome, []) if "numero" in variaveis.get(n, {})]
            prontas += lista(nome, v["itens"], apontam, largura)
        elif nome not in posicoes or "numero" in v:
            prontas.append(f"  {ciano(nome)} = {v['texto']}"[: largura + 10])
    return prontas


def lista(nome, itens, apontam, largura):
    """Os itens em casas e, embaixo, as variáveis que guardam uma posição dela."""
    tamanho = max(len(item) for item in itens)
    casas = [item.center(tamanho + 2) for item in itens]
    recuo = len(nome) + 5
    if recuo + len(casas) * (tamanho + 3) > largura:
        return [f"  {ciano(nome)} = [{', '.join(itens)}]"[: largura + 8]]
    marcadas = {posicao for _, posicao in apontam}
    linha = "│".join(inverso(casa) if i in marcadas else casa for i, casa in enumerate(casas))
    prontas = [f"  {ciano(nome)} = │{linha}│"]
    juntas = {}
    for quem, posicao in apontam:
        juntas.setdefault(posicao, []).append(quem)
    for posicao, nomes in juntas.items():
        quem = ", ".join(nomes)
        # Uma posição fora da lista também ajuda a entender o erro.
        if 0 <= posicao < len(casas):
            meio = recuo + posicao * (tamanho + 3) + (tamanho + 2) // 2
            prontas.append(" " * meio + magenta(f"↑ {quem}"))
        else:
            prontas.append(" " * recuo + magenta(f"{quem} = {posicao}, fora da lista"))
    return prontas


def tabela(nome, linhas):
    tamanho = max(len(casa) for linha in linhas for casa in linha)
    return [f"  {ciano(nome)}:"] + ["    " + " ".join(casa.rjust(tamanho) for casa in linha) for linha in linhas]


def grade(linhas, variaveis):
    """O mapa, com duas colunas por casa para ficar quadrado, o que já foi visitado e o ratinho."""
    visitados = {tuple(lugar) for v in variaveis.values() for lugar in v.get("lugares", [])}
    ratinho = tuple(variaveis.get("lugar", {}).get("lugar", ()))
    prontas = []
    for l, linha in enumerate(linhas):
        texto = "  "
        for c, casa in enumerate(linha):
            if (l, c) == ratinho:
                texto += "🐭"
            elif casa == "#":
                texto += apagado("██")
            elif casa == "S":
                texto += "🧀"
            elif (l, c) in visitados:
                texto += amarelo("··")
            else:
                texto += "  "
        prontas.append(texto)
    return prontas
