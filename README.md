# primos-truncaveis

Primos truncáveis em Python 3.10+, sem dependência nenhuma: as listas completas em todas
as bases de 3 a 17 (à esquerda) e de 3 a 30 (à direita), uma primalidade própria
(Miller-Rabin determinístico e Baillie-PSW) e um juiz que acha os mesmos números por
crivo, olhando todo primo até 10^7.

## O que é

Um primo é **truncável à esquerda** quando, tirando o primeiro algarismo de novo e de novo,
sobra sempre um primo, e nenhum algarismo é zero:

```
357686312646216567629137 -> 57686312646216567629137 -> ... -> 137 -> 37 -> 7
```

É **truncável à direita** quando o mesmo vale tirando o último:

```
73939133 -> 7393913 -> 739391 -> 73939 -> 7393 -> 739 -> 73 -> 7
```

As duas listas são finitas em qualquer base. A busca cresce um algarismo por vez a
partir dos primos de um algarismo e termina sozinha quando um nível fica vazio.

## Os quatro achados

- **Na base 10 são 4.260 à esquerda, 83 à direita e 15 dos dois lados.** O maior à
  esquerda é `357686312646216567629137`, com 24 algarismos. O maior à direita é
  `73939133`, e o maior dos dois lados é `739397`. À esquerda, o pico fica nos 9
  algarismos, com 545 primos. À direita, a lista acaba nos 8.
- **Todas as bases batem com a OEIS uma por uma.** São 15 bases à esquerda, de 3 a 17,
  e 28 à direita, de 3 a 30, e nenhuma contagem diverge de A076623 nem de A076586. A
  base 12 tem **170.053** truncáveis à esquerda, contra 4.260 da base 10, e o maior deles
  tem 32 algarismos.
- **Uma conta de probabilidade explica por que a base 12 explode.** Fingindo que cada
  número é primo por sorteio, com chance `1 / ln` do tamanho, a contagem prevista fica
  entre 0,57 e 1,40 vez a medida em todas as bases até 17, à esquerda. O segredo é o
  bônus `b / phi(b)`: à esquerda, o último algarismo nunca muda, e quem já escapou dos
  fatores da base continua escapando. A base 6 (bônus 3) tem 454, e a vizinha 7 (bônus
  7/6) tem 22. À direita, a mesma conta fica entre 0,60 e 2,16 até a base 30.
- **As duas metades do BPSW erram em lugares que nunca se cruzam.** Até 10^6, o
  Miller-Rabin na base 2 deixa passar 46 compostos, exatamente os de A001262. O Lucas
  forte de Selfridge deixa passar 58, exatamente os de A217255. Nenhum número está nas
  duas listas, e é por isso que o teste junta os dois.

## Truncáveis à esquerda, por base

| base | truncáveis | OEIS | heurística | medido / previsto | o maior tem |
|---|---|---|---|---|---|
| 3 | 3 | confere | 5 | 0,57 | 3 algarismos |
| 4 | 16 | confere | 18 | 0,88 | 6 algarismos |
| 5 | 15 | confere | 14 | 1,09 | 6 algarismos |
| 6 | 454 | confere | 518 | 0,88 | 17 algarismos |
| 7 | 22 | confere | 30 | 0,74 | 7 algarismos |
| 8 | 446 | confere | 375 | 1,19 | 15 algarismos |
| 9 | 108 | confere | 130 | 0,83 | 10 algarismos |
| 10 | 4.260 | confere | 3.590 | 1,19 | 24 algarismos |
| 11 | 75 | confere | 85 | 0,88 | 9 algarismos |
| 12 | 170.053 | confere | 132.261 | 1,29 | 32 algarismos |
| 13 | 100 | confere | 156 | 0,64 | 8 algarismos |
| 14 | 34.393 | confere | 34.150 | 1,01 | 26 algarismos |
| 15 | 9.357 | confere | 6.690 | 1,40 | 22 algarismos |
| 16 | 27.982 | confere | 23.115 | 1,21 | 25 algarismos |
| 17 | 362 | confere | 403 | 0,90 | 11 algarismos |

A base 12 leva mais de um minuto. As bases 18, 20 e 24 ficaram de fora: pela
OEIS, elas têm 14.979.714, 3.062.899 e 1.052.029.701 truncáveis, e a busca não as mediu.

## Truncáveis à direita, por base

| base | truncáveis | heurística | medido / previsto |
|---|---|---|---|
| 3 | 4 | 5 | 0,76 |
| 5 | 14 | 14 | 1,02 |
| 7 | 19 | 30 | 0,64 |
| 10 | 83 | 70 | 1,19 |
| 12 | 179 | 128 | 1,39 |
| 16 | 414 | 332 | 1,25 |
| 20 | 1.577 | 949 | 1,66 |
| 23 | 1.762 | 1.671 | 1,05 |
| 25 | 5.913 | 2.734 | 2,16 |
| 29 | 5.866 | 5.745 | 1,02 |
| 30 | 14.639 | 7.676 | 1,91 |

A tabela inteira, de 3 a 30, sai do medidor. Todas as 28 bases conferem com A076586.

## Base 10, por número de algarismos (à esquerda)

| algarismos | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| truncáveis | 4 | 11 | 39 | 99 | 192 | 326 | 429 | 521 | **545** | 517 | 448 | 354 |

| algarismos | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| truncáveis | 276 | 212 | 117 | 72 | 42 | 24 | 13 | 6 | 5 | 4 | 3 | 1 |

## A heurística

Um número de `k` algarismos na base `b` é primo com chance perto de `1 / (k ln b)`, pelo
teorema dos números primos. Quem já não tem fator em comum com `b` ganha um bônus de
`b / phi(b)`, porque os múltiplos dos fatores da base ficaram de fora.

- **À esquerda**, o último algarismo nunca muda. O primo de partida que divide a base (o 2
  e o 5 na base 10) morre no primeiro passo, e os outros levam o bônus para sempre. Cada
  pai tem `b - 1` filhos, cada um primo com chance `b / (phi(b) (k + 1) ln b)`.
- **À direita**, o algarismo novo é o último, e só `phi(b)` dos `b` possíveis deixam o
  número sem fator comum com a base. O bônus e o filtro se cancelam: cada pai tem, em
  média, `b / ((k + 1) ln b)` filhos primos.

Somando nível por nível até a conta ficar desprezível, sai a coluna "heurística".

## A primalidade

`eh_primo` usa Miller-Rabin com os 13 primeiros primos como bases, que não erra abaixo de
3.317.044.064.679.887.385.961.981 (Sorenson e Webster, 2015). Acima disso entra o
Baillie-PSW: Miller-Rabin na base 2 mais o teste forte de Lucas com os parâmetros de
Selfridge, sem contraexemplo conhecido. Os maiores das bases 12, 14, 15 e 16 à esquerda passam
do limite: o maior da base 12 tem 114 bits, e o limite fica perto de 81.

## O juiz

`juiz.py` não usa nada do núcleo. Ele monta um crivo de Eratóstenes até `N`, pega **todo**
primo até `N`, corta os algarismos e pergunta ao crivo se cada pedaço é primo.

| até | base | lado | pela busca | pelo crivo | iguais |
|---|---|---|---|---|---|
| 10^7 | 10 | esquerda | 1.100 | 1.100 | sim |
| 10^7 | 10 | direita | 78 | 78 | sim |
| 10^7 | 7 | esquerda | 22 | 22 | sim |
| 10^7 | 6 | esquerda | 322 | 322 | sim |

## O que as medidas me corrigiram

- **Escrevi no teste que 2^89 - 1 fica abaixo do limite do Miller-Rabin determinístico.**
  O limite tem 25 algarismos e 2^89 - 1 tem 27, então ele já cai no BPSW. O teste agora
  usa 2^61 - 1 abaixo do limite e 2^89 - 1 acima, cada um do lado em que está.
- **Escrevi a tabela do crivo antes de ler o medidor.** No rascunho deste README, a linha
  da direita dizia 79 e a da base 6 dizia 182. O medidor diz 78 e 322. Os dois números
  agora estão presos no teste pesado, copiados da saída.

As 43 contagens por base bateram com a OEIS na primeira rodada.

## Rodar

```bash
pip install -e ".[dev]"
pytest                              # a bateria rápida
pytest -m pesado                    # base 12 a 17, direita até 30, crivo até 10^7
python -m truncaveis                # a base 10
python -m truncaveis base 7         # outra base
python -m truncaveis 739397         # a cadeia de um número
python ferramentas/medidor.py --tudo
```

## Mapa

| arquivo | o que faz |
|---|---|
| `truncaveis/nucleo.py` | Miller-Rabin, Lucas forte, BPSW e as três listas em qualquer base |
| `truncaveis/juiz.py` | crivo e força bruta, e as impressões dos b-files da OEIS |
| `truncaveis/medidas.py` | contagens, histograma, heurística e o crivo contra a busca |
| `ferramentas/medidor.py` | imprime as tabelas deste README |
| `testes/test_medidas.py` | os números acima, presos |
| `testes/test_pesados.py` | as bases grandes e o crivo até 10^7 |

37 testes. MIT.
