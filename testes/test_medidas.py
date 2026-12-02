"""Os numeros do README, presos. Todos sairam do medidor antes de entrar aqui."""

from truncaveis import juiz
from truncaveis.medidas import contagens, maior, por_algarismos, previsao


def test_contagens_da_esquerda_ate_a_base_11():
    c = contagens(range(3, 12), 'esquerda')
    assert c == {3: 3, 4: 16, 5: 15, 6: 454, 7: 22, 8: 446, 9: 108, 10: 4260, 11: 75}
    assert all(c[b] == juiz.A076623[b] for b in c)


def test_contagens_da_direita_ate_a_base_20():
    c = contagens(range(3, 21), 'direita')
    assert all(c[b] == juiz.A076586[b] for b in c)
    assert c[10] == 83


def test_o_maior_da_base_10():
    assert maior(10, 'esquerda') == 357686312646216567629137
    assert len(str(maior(10, 'esquerda'))) == 24
    assert maior(10, 'direita') == 73939133


def test_o_pico_e_nos_9_algarismos():
    h = por_algarismos(10, 'esquerda')
    assert h[9] == 545
    assert max(h, key=h.get) == 9
    assert h[8] == 521 and h[10] == 517
    assert sum(h.values()) == 4260
    assert h[24] == 1


def test_a_direita_para_em_8_algarismos():
    assert por_algarismos(10, 'direita') == {1: 4, 2: 9, 3: 14, 4: 16, 5: 15, 6: 12, 7: 8, 8: 5}


def test_a_heuristica_acerta_dentro_de_um_fator_2_ate_a_base_11():
    for b in range(3, 12):
        for lado in ('esquerda', 'direita'):
            r = contagens([b], lado)[b] / previsao(b, lado)
            assert 0.5 < r < 2, (b, lado, r)


def test_previsoes_da_base_10():
    assert round(previsao(10, 'esquerda')) == 3590
    assert round(previsao(10, 'direita')) == 70


def test_base_de_phi_pequeno_tem_mais():
    # 6 e 8 tem b/phi(b) = 3 e 2; 7 tem 7/6: base 6 tem 20 vezes os de 7
    c = contagens([6, 7, 8], 'esquerda')
    assert c[6] > 20 * c[7] and c[8] > 20 * c[7]
