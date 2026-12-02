"""Medidor: as tabelas do README em markdown.

    python ferramentas/medidor.py          bases ate 11 (a esquerda) e ate 20 (a direita)
    python ferramentas/medidor.py --tudo   bases ate 17 e ate 30, crivo ate 10^7 (uns 2 min)
"""

import os
import sys
import time
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from truncaveis import juiz  # noqa: E402
from truncaveis.medidas import conferencia, lista, maior, por_algarismos, previsao  # noqa: E402
from truncaveis.nucleo import _decompoe, _forte, dos_dois_lados, lucas_forte  # noqa: E402


def tabela_de_bases(lado, ultima, oeis):
    print('| base | truncaveis | OEIS | heuristica | medido / previsto | o maior tem |')
    print('|---|---|---|---|---|---|')
    for b in range(3, ultima + 1):
        n = len(lista(b, lado))
        p = previsao(b, lado)
        k = 0
        x = maior(b, lado)
        while x:
            x //= b
            k += 1
        print('| %d | %d | %s | %.0f | %.2f | %d algarismos |' % (
            b, n, 'confere' if oeis[b] == n else 'DIVERGE: %d' % oeis[b], p, n / p, k))


def main():
    tudo = '--tudo' in sys.argv
    t0 = time.time()

    print('## Truncaveis a esquerda, por base')
    print()
    tabela_de_bases('esquerda', 17 if tudo else 11, juiz.A076623)

    print()
    print('## Truncaveis a direita, por base')
    print()
    tabela_de_bases('direita', 30 if tudo else 20, juiz.A076586)

    print()
    print('## Base 10, a esquerda, por numero de algarismos')
    print()
    print('| algarismos | truncaveis |')
    print('|---|---|')
    for k, q in por_algarismos(10, 'esquerda').items():
        print('| %d | %d |' % (k, q))

    print()
    print('## Base 10, dos dois lados')
    print()
    print(', '.join(map(str, dos_dois_lados(10))))

    print()
    print('## A busca contra o crivo')
    print()
    print('| ate | base | lado | pela busca | pelo crivo | iguais |')
    print('|---|---|---|---|---|---|')
    n = 10 ** 7 if tudo else 10 ** 6
    for b, lado in ((10, 'esquerda'), (10, 'direita'), (7, 'esquerda'), (6, 'esquerda')):
        a, c, ok = conferencia(n, b, lado)
        print('| %d | %d | %s | %d | %d | %s |' % (n, b, lado, a, c, 'sim' if ok else 'NAO'))

    print()
    print('## Onde cada metade do BPSW erra, ate 10^6')
    print()
    m = 10 ** 6
    primo = juiz.crivo(m)
    mr = [x for x in range(3, m + 1, 2) if not primo[x] and _forte(x, 2, *_decompoe(x - 1))]
    lu = [x for x in range(5, m + 1, 2) if not primo[x] and isqrt(x) ** 2 != x and lucas_forte(x)]
    print('| teste | compostos que passam | OEIS | em comum com o outro |')
    print('|---|---|---|---|')
    print('| Miller-Rabin na base 2 | %d | %s | %d |' % (
        len(mr), 'confere' if juiz.impressao(mr) == juiz.IMPRESSAO_A001262 else 'DIVERGE', len(set(mr) & set(lu))))
    print('| Lucas forte (Selfridge) | %d | %s | %d |' % (
        len(lu), 'confere' if juiz.impressao(lu) == juiz.IMPRESSAO_A217255 else 'DIVERGE', len(set(mr) & set(lu))))

    print()
    print('medido em %.1f s' % (time.time() - t0))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
