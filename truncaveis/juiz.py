"""O juiz: crivo de Eratostenes e forca bruta, sem nada da busca.

A busca do nucleo cresce as listas de baixo para cima e nunca olha um numero
que nao seja extensao de um truncavel. O juiz faz o contrario: pega TODO primo
ate N pelo crivo e pergunta, cortando algarismos, se ele e truncavel. Nao usa
Miller-Rabin, nao usa BPSW, nao usa nenhuma funcao do nucleo.

As impressoes digitais (quantidade de termos, soma e hash) sao dos b-files da
OEIS, calculadas por programa direto do arquivo baixado. Os termos de
A076623 e A076586 sao as contagens por base publicadas la.
"""

MODULO = (1 << 61) - 1

# A024785: os 4.260 truncaveis a esquerda na base 10, de 2 a 357686312646216567629137
IMPRESSAO_A024785 = (4260, 1894755925195697477, 1526494450723400868)

# A024770: os 83 truncaveis a direita na base 10
A024770 = [2, 3, 5, 7, 23, 29, 31, 37, 53, 59, 71, 73, 79, 233, 239, 293, 311, 313, 317, 373, 379, 593, 599, 719, 733, 739, 797, 2333, 2339, 2393, 2399, 2939, 3119, 3137, 3733, 3739, 3793, 3797, 5939, 7193, 7331, 7333, 7393, 23333, 23339, 23399, 23993, 29399, 31193, 31379, 37337, 37339, 37397, 59393, 59399, 71933, 73331, 73939, 233993, 239933, 293999, 373379, 373393, 593933, 593993, 719333, 739391, 739393, 739397, 739399, 2339933, 2399333, 2939999, 3733799, 5939333, 7393913, 7393931, 7393933, 23399339, 29399999, 37337999, 59393339, 73939133]

# A020994: os 15 truncaveis dos dois lados na base 10
A020994 = [2, 3, 5, 7, 23, 37, 53, 73, 313, 317, 373, 797, 3137, 3797, 739397]

# A076623: quantos truncaveis a esquerda tem a base n
A076623 = {2: 0, 3: 3, 4: 16, 5: 15, 6: 454, 7: 22, 8: 446, 9: 108, 10: 4260, 11: 75, 12: 170053, 13: 100, 14: 34393, 15: 9357, 16: 27982, 17: 362, 18: 14979714, 19: 685, 20: 3062899, 21: 59131, 22: 1599447, 23: 1372, 24: 1052029701, 25: 10484, 26: 7028048, 27: 98336, 28: 69058060, 29: 3926}

# A076586: quantos truncaveis a direita tem a base n (ate a base 40 aqui)
A076586 = {2: 0, 3: 4, 4: 7, 5: 14, 6: 36, 7: 19, 8: 68, 9: 68, 10: 83, 11: 89, 12: 179, 13: 176, 14: 439, 15: 373, 16: 414, 17: 473, 18: 839, 19: 1010, 20: 1577, 21: 2271, 22: 2848, 23: 1762, 24: 3376, 25: 5913, 26: 6795, 27: 6352, 28: 10319, 29: 5866, 30: 14639, 31: 13303, 32: 19439, 33: 29982, 34: 38956, 35: 39323, 36: 58857, 37: 41646, 38: 68371, 39: 80754, 40: 128859}

# A001262: pseudoprimos fortes na base 2 ate 10^6 (46 termos, de 2047 a 983401)
IMPRESSAO_A001262 = (46, 16077470, 1123909357920344500)

# A217255: pseudoprimos fortes de Lucas (Selfridge) ate 10^6 (58 termos, de 5459 a 960859)
IMPRESSAO_A217255 = (58, 20784990, 2164613076344775536)


def impressao(valores):
    """(quantidade, soma, hash) com o mesmo calculo usado nos b-files."""
    h = s = n = 0
    for x in valores:
        h = (h * 1000003 + x) % MODULO
        s = (s + x) % MODULO
        n += 1
    return n, s, h


def crivo(n):
    """bytearray com 1 nas posicoes primas de 0 a n."""
    s = bytearray([1]) * (n + 1)
    s[0] = 0
    if n >= 1:
        s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
        i += 1
    return s


def _algarismos(n, b):
    r = []
    while n:
        n, a = divmod(n, b)
        r.append(a)
    return r[::-1]


def truncavel_a_esquerda(p, b, primo):
    """Corta algarismos pela esquerda e consulta o crivo em cada pedaco."""
    a = _algarismos(p, b)
    if 0 in a:
        return False
    for i in range(len(a)):
        resto = 0
        for x in a[i:]:
            resto = resto * b + x
        if not primo[resto]:
            return False
    return True


def truncavel_a_direita(p, b, primo):
    while p:
        if not primo[p]:
            return False
        p //= b
    return True


def ate(n, b=10, lado='esquerda'):
    """Todos os truncaveis ate n, achados olhando TODO primo ate n."""
    primo = crivo(n)
    teste = truncavel_a_esquerda if lado == 'esquerda' else truncavel_a_direita
    return [p for p in range(2, n + 1) if primo[p] and teste(p, b, primo)]


def primo_por_divisao(n):
    """Divisao por tentativa: lenta, mas nao tem como mentir."""
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True
