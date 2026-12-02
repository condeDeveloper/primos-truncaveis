"""As medidas do README: contagens por base, a heuristica, o crivo contra a busca."""

from collections import Counter
from functools import lru_cache
from math import gcd, log

from . import juiz
from .nucleo import algarismos, direita, eh_primo, esquerda


@lru_cache(maxsize=None)
def lista(b, lado):
    return tuple(esquerda(b) if lado == 'esquerda' else direita(b))


def contagens(bases, lado):
    """{base: quantos truncaveis daquele lado}."""
    return {b: len(lista(b, lado)) for b in bases}


def maior(b, lado):
    return lista(b, lado)[-1]


def por_algarismos(b, lado):
    """Quantos truncaveis tem k algarismos, para cada k: {k: quantos}."""
    return dict(sorted(Counter(len(algarismos(x, b)) for x in lista(b, lado)).items()))


def phi(b):
    return sum(1 for i in range(1, b + 1) if gcd(i, b) == 1)


def previsao(b, lado):
    """Quantos truncaveis a base b deveria ter, se primo fosse sorteio.

    Um numero de k algarismos na base b e primo com chance perto de 1 / (k ln b),
    pelo teorema dos numeros primos. Quem ja nao tem fator em comum com b ganha
    um bonus de b / phi(b): os multiplos dos fatores de b ja ficaram de fora.

    A esquerda, o ultimo algarismo nunca muda. O algarismo primo de partida
    que divide b (o 2 e o 5 na base 10) morre no primeiro passo, e os outros
    levam o bonus para sempre: cada nivel tem b - 1 filhos por pai, cada um
    primo com chance b / (phi(b) (k + 1) ln b).

    A direita, o algarismo novo e o ultimo, e so phi(b) dos b algarismos
    possiveis deixam o numero sem fator comum com b. O bonus e o filtro se
    cancelam: cada pai tem b / ((k + 1) ln b) filhos primos, em media.
    """
    primos = [p for p in range(2, b) if eh_primo(p)]
    total = float(len(primos))
    if lado == 'esquerda':
        nivel = float(sum(1 for p in primos if gcd(p, b) == 1))
        fator = (b - 1) * b / phi(b)
    else:
        nivel = float(len(primos))
        fator = float(b)
    k = 1
    while nivel > 1e-9:
        nivel *= fator / ((k + 1) * log(b))
        total += nivel
        k += 1
    return total


def conferencia(n, b=10, lado='esquerda'):
    """(pela busca ate n, pelo crivo ate n, iguais?)."""
    busca = [x for x in lista(b, lado) if x <= n]
    crivo = juiz.ate(n, b, lado)
    return len(busca), len(crivo), busca == crivo
