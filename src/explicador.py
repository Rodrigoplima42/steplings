"""Explica em português, sem jargão, o que cada erro quer dizer."""

import builtins
import re

from executor import Situacao


def explicar(resultado):
    """A explicação do erro que parou o programa, ou None se não houver uma."""
    if resultado.situacao is Situacao.NAO_TERMINA:
        return (
            "O programa não parou sozinho e precisei encerrá-lo. Procure um laço cuja condição\n"
            "nunca fica falsa."
        )
    if resultado.situacao is Situacao.PASSOS_DEMAIS:
        return (
            "O programa acerta, mas repete trabalho. Cada linha executada conta um passo, e\n"
            "olhar uma lista inteira, como em \"x in lista\", conta um por item. Aperte v para ver\n"
            "onde ele se repete."
        )
    if resultado.erro is None:
        return None
    for padrao, texto in EXPLICACOES:
        if re.search(padrao, resultado.erro.mensagem):
            return texto.strip()
    tipo = resultado.erro.mensagem.partition(":")[0]
    if not hasattr(builtins, tipo):
        return "Uma exceção criada pelo próprio programa o parou, e nenhum except a segurou."
    return None


# A primeira que servir é a usada, então as mais específicas vêm antes.
EXPLICACOES = [
    # Sintaxe
    (
        r"was never closed",
        """
Um parêntese, colchete ou chave foi aberto e nunca foi fechado. A seta mostra qual.
""",
    ),
    (
        r"unmatched '|does not match opening parenthesis",
        """
Há um parêntese, colchete ou chave fechando algo que não foi aberto, ou que foi aberto
com outro símbolo.
""",
    ),
    (
        r"unterminated (f-|t-)?string literal|unterminated triple-quoted",
        """
Um texto foi aberto com aspas e nunca foi fechado. O fim precisa das mesmas aspas do
começo e, com aspas simples ou duplas, ficar na mesma linha.
""",
    ),
    (
        r"expected ':'",
        """
Linhas que começam um bloco, como if, for, while, def e class, terminam com dois pontos.
Se eles já estão lá, há algo escrito de um jeito que não existe antes deles.
""",
    ),
    (
        r"expected an indented block",
        """
Depois de uma linha que termina com dois pontos, o Python espera um bloco recuado, com 4
espaços, e com pelo menos uma instrução.
""",
    ),
    (
        r"unexpected indent",
        """
Esta linha tem espaços a mais no começo. Só fica recuado o que está dentro de um bloco.
""",
    ),
    (
        r"unindent does not match|inconsistent use of tabs",
        """
O recuo desta linha não combina com o de nenhum bloco acima. Alinhe-a com a linha a que
ela pertence, e não misture tabs com espaços.
""",
    ),
    (
        r"Maybe you meant '==' or ':='|cannot assign to .* here\. Maybe you meant '=='",
        """
Um = sozinho guarda um valor. Para comparar, use ==
""",
    ),
    (
        r"cannot assign to",
        """
O lado esquerdo do = precisa ser um nome em que dê para guardar o valor.
""",
    ),
    (
        r"invalid decimal literal|invalid .* literal$",
        """
Há um número grudado em letras. O nome de uma variável não pode começar com um número.
""",
    ),
    (
        r"leading zeros in decimal",
        """
Um número não pode começar com zero. Se é um código, escreva-o como texto, entre aspas.
""",
    ),
    (
        r"parameter without a default follows|non-default argument follows",
        """
Os parâmetros com valor padrão vêm depois dos que não têm.
""",
    ),
    (
        r"positional argument follows keyword",
        """
Na chamada, os valores com nome vêm depois dos que não têm nome.
""",
    ),
    (
        r"\"is( not)?\" with",
        """
O is pergunta se os dois são o mesmo objeto na memória. Para comparar valores, use ==
""",
    ),
    (
        r"invalid escape sequence",
        """
Dentro de um texto, a barra invertida começa um código especial, como \\n, e essa
combinação não existe. Para uma barra de verdade, use \\\\ ou um r antes das aspas.
""",
    ),
    (
        r"perhaps you missed a comma|Perhaps you forgot a comma",
        """
Há duas coisas lado a lado sem nada entre elas. Pode faltar uma vírgula, um operador ou,
se era para ser um texto, as aspas.
""",
    ),
    (
        r"assertion is always true",
        """
Os parênteses fazem do assert uma tupla, que vale sempre como verdadeira. Tire-os.
""",
    ),
    (
        r"in a 'finally' block",
        """
Um return, break ou continue dentro do finally esconde os erros que aconteceram antes.
""",
    ),
    (
        r"'(return|yield|await)' outside|outside loop|not properly in loop",
        """
Essa palavra só funciona dentro de uma função (return e yield) ou de um laço (break e
continue). Veja se o recuo está certo.
""",
    ),
    (
        r"expected 'except' or 'finally'",
        """
Um try sozinho não serve para nada: ele precisa de um except ou de um finally depois.
""",
    ),
    (
        r"invalid (non-printable )?character",
        """
Há um símbolo que não faz parte do Python. Acontece muito ao copiar código de um site, que
troca as aspas comuns por aspas curvas.
""",
    ),
    (
        r"^(SyntaxError|IndentationError|TabError)",
        """
O Python não reconhece o que está escrito nesse ponto. Olhe ali e um pouco antes: costuma
faltar ou sobrar um símbolo, ou a linha não é código Python.
""",
    ),
    # Nomes
    (
        r"UnboundLocalError",
        """
Como a função muda essa variável, o Python a trata como sendo só dela, e nesse ponto ela
ainda não tem valor. A de fora, com o mesmo nome, é outra.
""",
    ),
    (
        r"NameError: .*Did you forget to import|ModuleNotFoundError",
        """
O programa usa um módulo que não foi importado, ou que não existe com esse nome.
""",
    ),
    (
        r"NameError: .*Did you mean: '(True|False|None)'",
        """
True, False e None são escritos com a primeira letra maiúscula.
""",
    ),
    (
        r"NameError: .*Did you mean: 'self\.",
        """
Dentro de um método, os dados do objeto são lidos com self. na frente.
""",
    ),
    (
        r"NameError",
        """
O Python não conhece esse nome. Ou ele ainda não foi criado nesse ponto do programa, ou
está escrito de outro jeito, ou falta algo que o crie.
""",
    ),
    (
        r"ImportError",
        """
O módulo existe, mas não tem nada com esse nome.
""",
    ),
    # Tipos
    (
        r"can only concatenate str|unsupported operand type.*'str'",
        """
Você tentou somar um texto com algo que não é texto. Converta um dos dois: int() ou
float() fazem de um texto um número, e str() faz de um número um texto.
""",
    ),
    (
        r"unsupported operand type|bad operand type|can only concatenate|can't multiply sequence",
        """
Essa operação não existe entre valores desses tipos. A mensagem diz quais são.
""",
    ),
    (
        r"not supported between instances",
        """
Não dá para dizer qual é o maior entre valores desses tipos. A mensagem diz quais são.
""",
    ),
    (
        r"does not support item (assignment|deletion)",
        """
Textos e tuplas não mudam depois de criados. Crie um novo com a mudança que você quer.
""",
    ),
    (
        r"indices must be integers",
        """
Entre colchetes vai uma posição, que é um número inteiro. Se você queria usar uma chave,
isto não é um dicionário.
""",
    ),
    (
        r"object is not callable",
        """
Os parênteses chamam uma função, mas isso não é uma. Pode faltar um símbolo antes deles, ou
o nome da função pode ter sido usado para uma variável.
""",
    ),
    (
        r"object is not iterable",
        """
Isso não é uma sequência de valores, então não dá para percorrê-lo nem fazer dele uma lista.
""",
    ),
    (
        r"object is not subscriptable",
        """
Isso não tem posições nem chaves, então não aceita colchetes depois do nome.
""",
    ),
    (
        r"catching classes that do not inherit|exceptions must derive from",
        """
Só dá para lançar e segurar exceções, e essa classe não é uma: ela precisa herdar de
Exception.
""",
    ),
    # Chamadas
    (
        r"\w+\(\) takes no arguments",
        """
Essa classe não tem um __init__ que receba valores.
""",
    ),
    (
        r"__init__\(\) missing|missing \d+ required",
        """
Faltou passar um valor na chamada. A mensagem diz o nome de cada parâmetro que falta.
""",
    ),
    (
        r"takes .* positional arguments? but",
        """
A chamada passou mais valores do que a função aceita. Em um método, o próprio objeto conta
como o primeiro valor: ele chega no parâmetro self.
""",
    ),
    (
        r"unexpected keyword argument|multiple values for argument",
        """
O nome usado na chamada não é o de um parâmetro da função, ou o mesmo parâmetro recebeu dois
valores.
""",
    ),
    (
        r"^TypeError",
        """
Um valor é de um tipo que não serve para o que você tentou fazer com ele.
""",
    ),
    # Valores
    (
        r"too many values to unpack|not enough values to unpack|cannot unpack",
        """
A quantidade de variáveis é diferente da quantidade de valores a repartir entre elas.
""",
    ),
    (
        r"invalid literal for int|could not convert string to float",
        """
O programa tentou converter para número um texto que não é um número.
""",
    ),
    (
        r"IndexError",
        """
Você pediu uma posição que não existe. As posições começam em 0, então a última é o tamanho
menos 1.
""",
    ),
    (
        r"KeyError",
        """
Você pediu ao dicionário uma chave que não está lá.
""",
    ),
    (
        r"'NoneType' object has no attribute",
        """
A variável vale None. Costuma ser o resultado de algo que não devolve nada, como o append.
""",
    ),
    (
        r"AttributeError",
        """
Esse objeto não tem nada com esse nome depois do ponto. Ou o nome está errado, ou ainda não
foi guardado no objeto, ou o objeto é de outro tipo.
""",
    ),
    (
        r"ZeroDivisionError",
        """
Conta impossível: uma divisão por zero.
""",
    ),
    (
        r"RecursionError",
        """
Uma função ficou chamando a si mesma sem parar até chegar ao limite do Python.
""",
    ),
    (
        r"MemoryError",
        """
A memória acabou. Costuma ser uma lista ou um texto que cresce em um laço sem fim.
""",
    ),
    (
        r"FileNotFoundError",
        """
Não existe um arquivo com esse nome nesse lugar.
""",
    ),
    (
        r"EOFError",
        """
O input esperava que algo fosse digitado, mas não havia mais nada.
""",
    ),
    (
        r"^ValueError",
        """
O valor é do tipo certo, mas não é um que essa função aceite.
""",
    ),
]
