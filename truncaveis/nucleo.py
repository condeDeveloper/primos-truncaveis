"""Primalidade e as tres familias de primos truncaveis, em qualquer base.

Truncavel a esquerda: tirando o primeiro algarismo, de novo e de novo, sobra
sempre um primo, e nenhum algarismo e zero (senao 307 viraria 07 = 7 e a
definicao perde o sentido). Na base 10: 3, 13, 113, 3137, ... 357686312646216567629137.

Truncavel a direita: tirando o ultimo algarismo, sobra sempre um primo.
Na base 10: 7, 73, 739, 7393, ... 73939133.

Dos dois lados: as duas coisas ao mesmo tempo.

As listas crescem de baixo para cima, um algarismo por vez: um truncavel de k
algarismos e sempre um truncavel de k - 1 com um algarismo a mais. A busca
termina sozinha quando um nivel fica vazio, e e isso que faz as listas serem
finitas em toda base.
"""

from math import isqrt

# Miller-Rabin com os 13 primeiros primos como bases nao erra abaixo deste
# limite (Sorenson e Webster, 2015). Acima dele, o teste vira BPSW.
LIMITE_DETERMINISTICO = 3317044064679887385961981
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def _forte(n, a, d, s):
    """Miller-Rabin forte na base a: True se n passa (provavel primo)."""
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


def _decompoe(m):
    s = 0
    while m % 2 == 0:
        m //= 2
        s += 1
    return m, s


def jacobi(a, n):
    """Simbolo de Jacobi (a / n), n impar positivo."""
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def lucas_forte(n):
    """Teste forte de Lucas com os parametros de Selfridge (metodo A).

    n impar, maior que 2, que nao seja quadrado perfeito.
    """
    D = 5
    while True:
        j = jacobi(D, n)
        if j == -1:
            break
        if j == 0 and abs(D) != n:
            return False
        D = -D - 2 if D > 0 else -D + 2
    P, Q = 1, (1 - D) // 4
    d, s = _decompoe(n + 1)

    U, V, Qk = 1, P, Q % n
    for bit in bin(d)[3:]:
        U, V = U * V % n, (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
        if bit == '1':
            U, V = P * U + V, D * U + P * V
            if U % 2:
                U += n
            if V % 2:
                V += n
            U, V = (U // 2) % n, (V // 2) % n
            Qk = Qk * Q % n
    if U == 0 or V == 0:
        return True
    for _ in range(s - 1):
        V = (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
        if V == 0:
            return True
    return False


def bpsw(n):
    """Baillie-PSW: Miller-Rabin na base 2 e Lucas forte. Sem contraexemplo conhecido."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = _decompoe(n - 1)
    if not _forte(n, 2, d, s):
        return False
    r = isqrt(n)
    if r * r == n:
        return False
    return lucas_forte(n)


def eh_primo(n):
    """Miller-Rabin deterministico ate LIMITE_DETERMINISTICO; BPSW acima."""
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    if n >= LIMITE_DETERMINISTICO:
        return bpsw(n)
    d, s = _decompoe(n - 1)
    return all(_forte(n, a, d, s) for a in BASES)


def _primos_de_um_algarismo(b):
    return [p for p in range(2, b) if eh_primo(p)]


def esquerda(b=10):
    """Todos os primos truncaveis a esquerda na base b, em ordem de tamanho."""
    nivel = _primos_de_um_algarismo(b)
    todos = list(nivel)
    peso = b
    while nivel:
        nivel = [d * peso + x for d in range(1, b) for x in nivel if eh_primo(d * peso + x)]
        nivel.sort()
        todos += nivel
        peso *= b
    return todos


def direita(b=10):
    """Todos os primos truncaveis a direita na base b, em ordem de tamanho."""
    nivel = _primos_de_um_algarismo(b)
    todos = list(nivel)
    while nivel:
        nivel = [x * b + d for x in nivel for d in range(b) if eh_primo(x * b + d)]
        todos += nivel
    return todos


def dos_dois_lados(b=10):
    """Os que sao truncaveis a esquerda e a direita ao mesmo tempo."""
    d = set(direita(b))
    return [x for x in esquerda(b) if x in d]


def algarismos(n, b=10):
    """Os algarismos de n na base b, do mais significativo ao menos."""
    if n == 0:
        return [0]
    r = []
    while n:
        n, a = divmod(n, b)
        r.append(a)
    return r[::-1]


def cadeia(n, b=10, lado='esquerda'):
    """A sequencia de truncamentos de n, do proprio n ate um algarismo."""
    k = len(algarismos(n, b))
    if lado == 'esquerda':
        return [n % b ** i for i in range(k, 0, -1)]
    return [n // b ** i for i in range(k)]
