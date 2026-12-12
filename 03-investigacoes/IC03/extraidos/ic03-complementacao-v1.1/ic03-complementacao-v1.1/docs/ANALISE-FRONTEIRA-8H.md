# Fronteira de 8 horas — IC03

Arquivo: `resultados/fronteira_8h.csv`, com 192 linhas: 32 modelos × 3 modalidades × 2 conjuntos.

Os limites **não foram alterados**. A fronteira de 8h foi mantida, provisoriamente, conforme a diretriz aprovada.

## Grandezas separadas

| Grandeza | Tratamento no laboratório |
|---|---|
| Horas-profissional | Saída de todos os modelos: minutos de **uma** profissional, brutos. |
| Duração do atendimento | **Não calculada.** Duas profissionais não reduzem a duração exatamente à metade: há coordenação, cômodos indivisíveis e deslocamento interno. Não existe parâmetro medido para isso. |
| Disponibilidade diária | O limite de 8h foi tratado como jornada. Não foi alterado. |
| Pausas e deslocamento | Não modelados. Ficam fora das horas-profissional e são lacuna para o piloto. |

## Arredondamentos

- **Bruto.**
- **Bloco de 30 min**, com piso de 3h (piso de 4h na V0).
- **Hora inteira.**

**Encaminhamento histórico:**
- até 480 min: 1 profissional;
- até 960 min: 2 profissionais ou 2 dias;
- acima de 960 min: manual.

## Resultado: 7 perfis originais, convencional

| Contagem | Modelos |
|---|---|
| 4 perfis acima de 8h | V3 (1 acima de 16h) |
| 3 | V0 |
| 3 | PPX02-B, GRK02-F-R (reconstrução) |
| 2 | CLA02-C, GEM02-C, GEM02-E, PPX02-C |
| 1 | CLA02-E, CLA02-F, CLA02-G, GPT02-E, GEM02-F, GEM02-G, INS02-C |
| 0 | Todos os D (ambientes), GPT02-C/F, PPX02-E/F, INS02-E/F, GRK02-E-R/G-R, LAB03-H1/H2 (GRK02-C-R: só 4 de 7 calculáveis) |

## Resultado: matriz completa (28 cenários, convencional)

| Modelo | > 8h | > 10h | > 16h | Faixa U-GPT (±20%) cruza 8h |
|---|---|---|---|---|
| HIST-V3 | 17 | 11 | 4 | 9 |
| HIST-V0 | 11 | 6 | 2 | 13 |
| PPX02-B | 12 | 8 | 2 | 9 |
| GRK02-F-R | 10 | 6 | 0 | 6 |
| CLA02-C / PPX02-C | 8 | 5–6 | 0–1 | 5 |
| GEM02-C / GEM02-E | 6 | 2–3 | 0 | 7–8 |
| CLA02-F / G, INS02-C | 5 | 1–3 | 0 | 5–7 |
| GEM02-F/G | 4 | 1 | 0 | 6 |
| CLA02-E, GPT02-E, INS02-E, PPX02-F | 3 | 0–1 | 0 | 5–6 |
| GPT02-C | 2 | 0 | 0 | 5 |
| GPT02-F, PPX02-E, INS02-F, GRK02-E-R, LAB03-H1/H2 | 1 | 0 | 0 | 4–5 |
| GRK02-G-R (blocos por quartos) | 0 | 0 | 0 | 15 (degraus de 7–8h) |
| GRK02-C-R | 0 de 16 calculáveis | 0 | 0 | 0 |
| Modelos D | 0 | 0 | 0 | 1 |

## Pesada e pré-mudança (7 originais)

| Modelo | Perfis acima de 8h | Observação |
|---|---|---|
| V3 | 5 de 7 | 3 acima de 16h |
| CLA02-D/E | 4 | |
| GPT02-E, PPX02-E, LAB03-H1 | 2–3 | |
| GEM02-F, INS02-E e modelos com modalidade indefinida | AUSENTE | Não é zero. |

## Leitura

1. **[F] O arredondamento nunca muda o encaminhamento (0 casos).** Para cruzar 8h depois de arredondar, o valor bruto já precisa estar acima de 480 min.
2. **[F] A escolha do modelo muda radicalmente quantos imóveis exigem 2 profissionais.** Nos 28 cenários, a contagem vai de 17 (V3) a 0 (D). É o efeito operacional mais forte da escolha.
3. **[F] A incerteza importa mais que o arredondamento.** Com faixa de ±20%, 4 a 9 cenários ficam "em cima da fronteira" (a faixa cruza 8h) nos híbridos. Para esses casos seria necessária uma regra operacional de confirmação [P].
4. **[I] A troca de 1 para 2 profissionais e a troca de 1 para 2 dias têm consequências diferentes** (agenda, remuneração, deslocamento). Este laboratório não as distingue: só conta horas-profissional.
5. **[L] Não há dados observados de quanto dura um atendimento com 2 profissionais.**

## Saídas preparadas para a IC04 (não executada)

Para cada modelo e cenário, `resultados_modelos.csv` traz:
- minutos brutos;
- bloco de 30 min;
- hora inteira;
- encaminhamento histórico.

`fronteira_8h.csv` traz as contagens.

A IC04 (agenda, remuneração e preço) **não foi executada**.
