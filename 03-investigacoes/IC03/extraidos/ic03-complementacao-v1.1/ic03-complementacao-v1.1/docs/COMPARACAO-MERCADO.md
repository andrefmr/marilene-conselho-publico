# Comparação com referências de mercado — IC03

Arquivo: `resultados/comparacao_mercado.csv` (224 linhas).

**A proximidade com o mercado NÃO é critério de acerto.** Concorrentes podem errar, vender duração por razões comerciais ou entregar escopo diferente.

## O que cada referência representa

| Referência | Natureza | Origem |
|---|---|---|
| Donamaid: T = 115 + 30q + 45(b+l) | **Duração sugerida** pelo simulador. Ajuste exato aos valores registrados. | Pesquisa histórica (021, H-fontes). Não foi acessada nesta sessão. |
| Contrataly: T = 90 + 60q + 30b | **Duração comercial em blocos.** Ajuste exato aos valores registrados. | Idem |
| Maria Brasileira, catálogo P01–P07 | **Duração comercialmente selecionada:** 4, 4, 6, 8, 8, 8×2, 8×2 h | Idem |
| Caso 002 (BH) | **Duração observada** num único serviço: 65 m², 2q/1b/1L, ~4h, R$150 | Relato. Foi usado para calibrar vários pareceres, então **não é independente**. |
| Caso 001 | 200 m², 2 diárias por semana, tarefas divididas entre visitas | **Não comparável:** o escopo foi dividido. |

**Lacunas [L]:** nenhuma referência informa as horas-profissional efetivas, o escopo contratado em detalhe, o escopo realmente concluído, nem quantas profissionais trabalharam.

Os simuladores ficaram inacessíveis na rede desta sessão. Isso foi registrado no comando 021, e a rede não foi alterada.

## Razão modelo / Donamaid (convencional, minutos brutos)

| Modelo | P01 | P02 | P03 | P04 | P05 | P06 | P07 |
|---|---|---|---|---|---|---|---|
| HIST-V3 | 0,79 | 1,18 | 1,40 | 1,68 | 2,03 | 2,30 | 2,73 |
| CLA02-D | 1,00 | 1,00 | 0,89 | 1,00 | 0,91 | 0,92 | 0,93 |
| CLA02-E | 0,87 | 0,97 | 0,90 | 1,04 | 1,06 | 1,13 | 1,23 |
| GPT02-E | 0,91 | 1,00 | 0,91 | 1,03 | 1,04 | 1,09 | 1,18 |
| GEM02-F | 0,87 | 1,03 | 0,99 | 1,13 | 1,14 | 1,18 | 1,25 |
| PPX02-E | 1,00 | 1,00 | 0,92 | 1,00 | 1,01 | 1,09 | 1,06 |
| INS02-E | 0,88 | 0,97 | 0,87 | 0,95 | 0,99 | 1,07 | 1,14 |
| LAB03-H1 | 0,93 | 1,01 | 0,91 | 1,00 | 1,00 | 1,08 | 1,05 |

Minutos de referência:

| Referência | P01 | P02 | P03 | P04 | P05 | P06 | P07 |
|---|---|---|---|---|---|---|---|
| Donamaid | 190 | 190 | 265 | 295 | 340 | 385 | 415 |
| Contrataly | 180 | 180 | 240 | 330 | 330 | 360 | 420 |
| Maria Brasileira | 240 | 240 | 360 | 480 | 480 | 480×2 | 480×2 |

## Leitura

1. **[F] A V3 se afasta de todas as referências a partir de 65 m²**, chegando a 2,7× em P07.
2. **[F] Os híbridos e os modelos de cômodos ficam entre 0,87× e 1,25× da Donamaid.** Vários pareceres calibraram explicitamente com a Donamaid e o Caso 002. A proximidade é, em parte, **circular**.
3. **[I] A Maria Brasileira vende durações maiores** (P03: 6h contra 4h–4h25 nos demais). Isso indica que a duração vendida inclui folga comercial ou escopo diferente. Não é medida de tempo de execução.
4. **[I] Os três concorrentes usam cômodos, não m²**, como base dos números registrados. Isso indica viabilidade comercial de perguntar cômodos. Não indica acerto do tempo.
5. **[L] Para comparar de fato**, seria preciso duração observada e escopo concluído do mesmo atendimento. A comparação complementar com os simuladores está listada no pacote 021 (SIMULACOES-COMPLEMENTARES.md).
