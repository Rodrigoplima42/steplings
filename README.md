<p align="center">
  <img src="logo.svg" alt="steplings" width="520">
</p>

100 exercícios curtos de algoritmos, em Python. Cada um é um programa quebrado,
incompleto ou lento demais: você conserta, salva e vê o resultado na hora. E dá
para ver o algoritmo andando, passo a passo.

É para quem já sabe o básico de Python: funções, listas, dicionários e classes
simples. Se ainda não sabe, comece pelo
[snakelings](https://github.com/Rodrigoplima42/snakelings).

> [!IMPORTANT]
> - **Tudo aqui foi gerado por IA:** o código, os exercícios, as soluções, as
>   dicas, a teoria, a logo e este texto, com o Claude Code, da Anthropic. Pode
>   haver erros.
> - **Só funciona em Linux.**
> - **Inspirado no [rustlings](https://github.com/rust-lang/rustlings)**, os
>   exercícios de Rust que deram origem à ideia. Este projeto não é oficial nem
>   tem ligação com ele.

## O que instalar

| Programa | Para quê | Confira com |
|----------|----------|-------------|
| **Python 3.12** ou mais novo | a linguagem do curso | `python3 --version` |

No Fedora:

```sh
sudo dnf install python3
```

Em outra distribuição, instale os mesmos programas pelo gerenciador de pacotes e
confira a versão. Se a de lá for mais antiga, veja [como instalar a nova](https://www.python.org/downloads/).
Não há mais nenhuma dependência.

## Como usar

```sh
git clone https://github.com/Rodrigoplima42/steplings.git
cd steplings
./steplings
```

Abra a pasta no seu editor, deixe o programa aberto em um terminal e edite o arquivo que ele indicar dentro de
`exercicios/`. A cada vez que você salva, ele roda de novo.

| Tecla | O que faz |
|-------|-----------|
| `d` | **Dica.** Explica o erro atual e mostra uma dica. Aperte de novo para a próxima, cada vez mais direta |
| `e` | **Teoria.** Explica o que está por trás do exercício. Aperte de novo para voltar |
| `v` | **Ver andando.** Mostra o seu código rodando, uma linha por vez, com as variáveis desenhadas |
| `n` | Vai para o próximo, depois que o exercício passa |
| `p` | Pula o exercício e deixa para depois |
| `l` | Mostra o progresso e permite ir para qualquer exercício |
| `r` | Recomeça o exercício do zero (pede confirmação) |
| `t` | Reseta tudo (pede para digitar `sim`) |
| `s` | Sai. O progresso fica salvo |

Na animação, use espaço para tocar e parar, as setas → e ← para andar um passo,
`+` e `-` para a velocidade e `s` para voltar. Ela roda o exemplo da linha
`# Animação:` do exercício, que você pode trocar por outro.

Também há comandos avulsos, como `./steplings rodar 12`, `./steplings dica 12` e
`./steplings ver 12`. Veja todos com `./steplings ajuda`.

## Como os passos são contados

Além da resposta, muitos exercícios conferem quantos passos a função usou. Um
passo é uma linha executada. O que esconde um laço custa o que custa de verdade:
`x in lista` conta um passo por item olhado, `sorted` conta a ordenação, e uma
fatia conta cada item copiado. Assim o resultado não depende da velocidade do
computador.

## Temas

| Exercícios | Tema |
|-----------|------|
| 1 a 8 | Quanto custa um algoritmo |
| 9 a 18 | Listas, dois ponteiros e janelas |
| 19 a 27 | Busca |
| 28 a 39 | Ordenação |
| 40 a 47 | Pilhas e filas |
| 48 a 53 | Listas ligadas |
| 54 a 61 | Dicionários e conjuntos |
| 62 a 70 | Recursão |
| 71 a 78 | Árvores e heap |
| 79 a 87 | Grafos |
| 88 a 94 | Algoritmos gulosos e programação dinâmica |
| 95 a 100 | Projeto: um mini GPS |

## Como mexer no conteúdo

- `conteudo/`: os originais, as soluções, as dicas (separadas por `~`) e a teoria.
- `teste.py`: as verificações, `teste.igual` e `teste.passos`.
- `src/passos.py`: conta os passos.
- `src/gravador.py` e `src/animacao.py`: gravam e desenham a animação.

Depois de mudar algo, rode `./steplings validar`: ele confere se todo original
falha, se toda solução passa, se todo erro tem explicação e se toda animação
chega ao fim.

## Licença

[MIT](LICENSE). O projeto é entregue como está, sem nenhuma garantia.
