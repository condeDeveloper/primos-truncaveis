"""As bases grandes e o crivo ate 10^7, rodados uma vez no job das tabelas.

    pytest -m pesado
"""

import pytest

from truncaveis import juiz
from truncaveis.medidas import conferencia, contagens, previsao

pytestmark = pytest.mark.pesado


def test_base_12_tem_170053():
    c = contagens([12], 'esquerda')
    assert c[12] == 170053 == juiz.A076623[12]
    assert round(previsao(12, 'esquerda')) == 132261


def test_bases_13_a_17_a_esquerda():
    c = contagens(range(13, 18), 'esquerda')
    assert c == {13: 100, 14: 34393, 15: 9357, 16: 27982, 17: 362}
    assert all(c[b] == juiz.A076623[b] for b in c)


def test_direita_ate_a_base_30():
    c = contagens(range(21, 31), 'direita')
    assert all(c[b] == juiz.A076586[b] for b in c)


def test_crivo_ate_dez_milhoes():
    assert conferencia(10 ** 7, 10, 'esquerda') == (1100, 1100, True)
    assert conferencia(10 ** 7, 10, 'direita') == (78, 78, True)
    assert conferencia(10 ** 7, 7, 'esquerda') == (22, 22, True)
    assert conferencia(10 ** 7, 6, 'esquerda') == (322, 322, True)
