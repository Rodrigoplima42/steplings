# Exercício 68: Levar ou não levar
#
# De quantos jeitos dá para montar um lanche com pão, queijo e tomate? Cada
# ingrediente pode entrar ou não: são 8 jeitos, contando o prato vazio.
#
# Para o primeiro item, há dois caminhos: todas as combinações do resto sem ele e
# todas com ele. A função só faz o primeiro.
#
# Animação: combinacoes(["pão", "queijo"])

import teste


def combinacoes(itens):
    if not itens:
        return [[]]
    primeiro = itens[0]
    sem_ele = combinacoes(itens[1:])
    com_ele = []  # TODO: ponha o primeiro na frente de cada combinação de sem_ele
    return sem_ele + com_ele


teste.igual(combinacoes([]), [[]])
teste.igual(combinacoes(["pão"]), [[], ["pão"]])
teste.igual(combinacoes(["pão", "queijo"]), [[], ["queijo"], ["pão"], ["pão", "queijo"]])
teste.igual(len(combinacoes([1, 2, 3, 4, 5])), 32)
