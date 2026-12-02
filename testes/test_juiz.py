"""O juiz por crivo contra a busca, e as duas metades do BPSW contra a OEIS."""

from math import isqrt

from truncaveis import juiz
from truncaveis.nucleo import _decompoe, _forte, direita, eh_primo, esquerda, lucas_forte


def test_crivo_contra_divisao():
    primo = juiz.crivo(5000)
    assert all(bool(primo[n]) == juiz.primo_por_divisao(n) for n in range(5001))


def test_primalidade_do_nucleo_contra_o_crivo():
    primo = juiz.crivo(200000)
    assert all(eh_primo(n) == bool(primo[n]) for n in range(200001))


def test_esquerda_ate_um_milhao_pelo_crivo():
    assert [x for x in esquerda() if x <= 10 ** 6] == juiz.ate(10 ** 6)


def test_direita_ate_um_milhao_pelo_crivo():
    assert [x for x in direita() if x <= 10 ** 6] == juiz.ate(10 ** 6, lado='direita')


def test_outras_bases_pelo_crivo():
    for b in (3, 4, 5, 6, 7, 9):
        assert [x for x in esquerda(b) if x <= 300000] == juiz.ate(300000, b)
        assert [x for x in direita(b) if x <= 300000] == juiz.ate(300000, b, 'direita')


def test_juiz_pega_o_zero():
    primo = juiz.crivo(1000)
    assert not juiz.truncavel_a_esquerda(307, 10, primo)
    assert juiz.truncavel_a_esquerda(317, 10, primo)


def test_impressao_da_esquerda_bate_com_a_oeis():
    assert juiz.impressao(esquerda()) == juiz.IMPRESSAO_A024785


def test_direita_e_dois_lados_batem_com_a_oeis():
    assert direita() == juiz.A024770
    d = set(direita())
    assert [x for x in esquerda() if x in d] == juiz.A020994


def test_miller_rabin_da_base_2_erra_onde_a_oeis_diz():
    primo = juiz.crivo(10 ** 6)
    mr = [n for n in range(3, 10 ** 6 + 1, 2) if not primo[n] and _forte(n, 2, *_decompoe(n - 1))]
    assert juiz.impressao(mr) == juiz.IMPRESSAO_A001262


def test_lucas_forte_erra_onde_a_oeis_diz_e_nunca_junto():
    primo = juiz.crivo(10 ** 6)
    lu = [n for n in range(5, 10 ** 6 + 1, 2) if not primo[n] and isqrt(n) ** 2 != n and lucas_forte(n)]
    assert juiz.impressao(lu) == juiz.IMPRESSAO_A217255
    mr = {n for n in lu if _forte(n, 2, *_decompoe(n - 1))}
    assert mr == set()
