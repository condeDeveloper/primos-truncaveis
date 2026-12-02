"""Linha de comando.

    python -m truncaveis                 a base 10: esquerda, direita e dos dois lados
    python -m truncaveis base 7          a mesma coisa na base 7
    python -m truncaveis 739397          a cadeia de truncamentos de um numero
"""

import sys

from .medidas import lista, por_algarismos, previsao
from .nucleo import algarismos, cadeia, dos_dois_lados, eh_primo


def escreve(n, b):
    if b == 10:
        return str(n)
    dig = '0123456789abcdefghijklmnopqrstuvwxyz'
    return ''.join(dig[a] for a in algarismos(n, b)) + '_' + str(b)


def resumo(b):
    for lado in ('esquerda', 'direita'):
        v = lista(b, lado)
        print('base %d, truncaveis a %s: %d (a heuristica preve %.0f)' % (b, lado, len(v), previsao(b, lado)))
        print('   o maior: %s' % escreve(v[-1], b))
        print('   por numero de algarismos: %s' % ', '.join('%d: %d' % kv for kv in por_algarismos(b, lado).items()))
    dois = dos_dois_lados(b)
    print('dos dois lados: %d, o maior e %s' % (len(dois), escreve(dois[-1], b) if dois else '-'))


def mostra_cadeia(n):
    for lado in ('esquerda', 'direita'):
        c = cadeia(n, 10, lado)
        quebra = next((x for x in c if not eh_primo(x) or (lado == 'esquerda' and '0' in str(n))), None)
        print('cortando pela %s: %s' % (lado, ' -> '.join(map(str, c))))
        print('   %s' % ('todos primos: e truncavel' if quebra is None else 'quebra em %d' % quebra))


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == 'base':
        resumo(int(args[1]))
    elif len(args) == 1 and args[0].isdigit():
        mostra_cadeia(int(args[0]))
    else:
        resumo(10)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
