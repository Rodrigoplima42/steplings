# Exercício 99: Mini GPS 5: rua fechada
#
# Há obras na cidade, e algumas ruas estão fechadas. O GPS recebe a lista e deve
# fazer de conta que elas não existem.
#
# Uma rua fechada vale nos dois sentidos: fechar Escola - Praça também fecha
# Praça - Escola. A função só confere um.
#
# Animação: abertas(CIDADE, [("Praça", "Escola")])

import teste

CIDADE = {
    "Casa": {"Praça": 4, "Escola": 2},
    "Escola": {"Casa": 2, "Praça": 1},
    "Praça": {"Casa": 4, "Escola": 1},
}


def abertas(ruas, fechadas):
    """O mesmo mapa, sem as ruas fechadas."""
    sobra = {}
    for lugar in ruas:
        sobra[lugar] = {}
        for vizinho, minutos in ruas[lugar].items():
            if (lugar, vizinho) in fechadas:  # TODO: confira também a ordem contrária
                continue
            sobra[lugar][vizinho] = minutos
    return sobra


teste.igual(abertas(CIDADE, []), CIDADE)
teste.igual(
    abertas(CIDADE, [("Praça", "Escola")]),
    {"Casa": {"Praça": 4, "Escola": 2}, "Escola": {"Casa": 2}, "Praça": {"Casa": 4}},
)
teste.igual(CIDADE["Praça"], {"Casa": 4, "Escola": 1})
