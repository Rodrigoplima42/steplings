# Exercício 17: A janela que estica e encolhe
#
# Qual é o maior trecho de um texto sem letra repetida? Em "abcab" é "abc",
# com 3 letras.
#
# A janela cresce para a direita. Quando a letra nova já está nela, a janela
# encolhe pela esquerda até a repetida sair. Falta andar com a esquerda, e por
# isso o laço não termina.
#
# Animação: maior_trecho("abcabd")

import teste


def maior_trecho(texto):
    na_janela = set()
    inicio = 0
    maior = 0
    for fim in range(len(texto)):
        while texto[fim] in na_janela:
            na_janela.discard(texto[inicio])
            # TODO: a letra do início saiu: ande com o início
        na_janela.add(texto[fim])
        maior = max(maior, fim - inicio + 1)
    return maior


teste.igual(maior_trecho("abcabd"), 4)
teste.igual(maior_trecho("aaaa"), 1)
teste.igual(maior_trecho("abc"), 3)
teste.igual(maior_trecho(""), 0)
teste.passos(maior_trecho("abcdefghij" * 50), limite=6_000)
