"""A primalidade e as listas, em casos que se conferem de cabeca."""

import random

from truncaveis.nucleo import (
    BASES,
    _decompoe,
    _forte,
    LIMITE_DETERMINISTICO,
    algarismos,
    bpsw,
    cadeia,
    direita,
    dos_dois_lados,
    eh_primo,
    esquerda,
    jacobi,
)


def test_primos_pequenos():
    assert [n for n in range(60) if eh_primo(n)] == [
        2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]


def test_bpsw_nos_pequenos():
    assert [n for n in range(60) if bpsw(n)] == [n for n in range(60) if eh_primo(n)]


def test_pseudoprimos_fortes_da_base_2_nao_enganam():
    # 2047 = 23 x 89 passa no Miller-Rabin da base 2 sozinho
    for n in (2047, 3277, 4033, 4681, 8321, 3215031751):
        assert not eh_primo(n)
        assert not bpsw(n)


def test_carmichael_nao_engana():
    for n in (561, 1105, 1729, 2465, 2821, 6601, 8911):
        assert not eh_primo(n)


def test_primos_grandes_conhecidos():
    assert eh_primo(2 ** 61 - 1)
    assert eh_primo(2 ** 89 - 1)
    assert eh_primo(2 ** 127 - 1)
    assert not eh_primo(2 ** 67 - 1)  # 193707721 x 761838257287 (Cole, 1903)


def test_acima_do_limite_usa_bpsw_e_concorda():
    r = random.Random(2026)
    for _ in range(300):
        n = r.randrange(LIMITE_DETERMINISTICO, 10 ** 40) | 1
        # acima do limite o BPSW decide; o Miller-Rabin de 13 bases tem que concordar
        d, s = _decompoe(n - 1)
        assert bpsw(n) == all(_forte(n, a, d, s) for a in BASES)
    # 2^61 - 1 fica abaixo do limite; 2^89 - 1 (27 algarismos) ja passa dele
    assert eh_primo(2 ** 61 - 1) and 2 ** 61 - 1 < LIMITE_DETERMINISTICO
    assert eh_primo(2 ** 89 - 1) and 2 ** 89 - 1 > LIMITE_DETERMINISTICO


def test_jacobi():
    assert jacobi(2, 7) == 1
    assert jacobi(3, 7) == -1
    assert jacobi(5, 15) == 0
    assert jacobi(1001, 9907) == -1


def test_os_primeiros_da_esquerda():
    assert esquerda()[:12] == [2, 3, 5, 7, 13, 17, 23, 37, 43, 47, 53, 67]


def test_os_da_direita_terminam_em_73939133():
    d = direita()
    assert d[:8] == [2, 3, 5, 7, 23, 29, 31, 37]
    assert d[-1] == 73939133


def test_nenhum_zero_a_esquerda():
    # 307 -> 07 nao vale: 307 e primo, 7 e primo, mas o zero fica de fora
    assert 307 not in esquerda()
    assert all(0 not in algarismos(x) for x in esquerda())


def test_dos_dois_lados_na_base_10():
    assert dos_dois_lados() == [2, 3, 5, 7, 23, 37, 53, 73, 313, 317, 373, 797, 3137, 3797, 739397]


def test_cadeias():
    assert cadeia(3137) == [3137, 137, 37, 7]
    assert cadeia(3137, lado='direita') == [3137, 313, 31, 3]
    assert all(eh_primo(x) for x in cadeia(739397)) and all(eh_primo(x) for x in cadeia(739397, lado='direita'))


def test_base_3():
    # base 3: 2, 12 = 5, 212 = 23
    assert esquerda(3) == [2, 5, 23]


def test_base_2_nao_tem_nenhum():
    assert esquerda(2) == [] and direita(2) == []


def test_algarismos():
    assert algarismos(255, 16) == [15, 15]
    assert algarismos(0) == [0]
