# Catálogo de fórmulas e parâmetros — IC03-v1.0

Parâmetros são hipóteses ou regras históricas. Nenhum foi medido em serviço real. Versão ORIGINAL de cada autor preservada; reconstruções levam sufixo -R e campo 'reconstrucao'.

Famílias do comando IC03: A = V3 histórica; B = V0 histórica; C = metragem recalibrada; D = ambientes; E = híbrido linear; F = híbrido residual; G = híbrido não linear; H = outras propostas.
Atenção: a letra usada por cada autor NÃO coincide necessariamente com a família do comando IC03 (ex.: o 'G' do Claude é uma regra por cômodos; o 'E' do Instinct e da Perplexity é residual = família F).

| ID | Autor | Família IC03 | Tipo de cálculo | Usa m² | Modalidade | Reconstrução |
|---|---|---|---|---|---|---|
| HIST-V3 | Histórico Marilene | A | v3 | True | interno | não |
| HIST-V0 | Histórico Marilene | B | v0 | True | interno | não |
| CLA02-C | Claude (IC02) | C | linear | True | multiplicador | não |
| CLA02-D | Claude (IC02) | D | linear | False | multiplicador | não |
| CLA02-E | Claude (IC02) | E | linear | True | multiplicador | não |
| CLA02-F | Claude (IC02) | G | area_faixas | True | multiplicador | não |
| CLA02-G | Claude (IC02) | H | quartos_limite_blocos | True | multiplicador | não |
| GPT02-C | GPT Anônimo (IC02) | C | linear | True | indefinido | não |
| GPT02-D | GPT Anônimo (IC02) | D | linear | False | indefinido | não |
| GPT02-E | GPT Anônimo (IC02) | E | linear | True | componentes | não |
| GPT02-F | GPT Anônimo (IC02) | G | area_potencia | True | indefinido | não |
| GEM02-C | Gemini (IC02) | C | linear | True | indefinido | não |
| GEM02-D | Gemini (IC02) | D | linear | False | indefinido | não |
| GEM02-E | Gemini (IC02) | E | linear | True | indefinido | não |
| GEM02-F | Gemini (IC02) | G | area_faixas | True | indefinido | não |
| GEM02-G | Gemini (IC02) | H | area_faixas | True | multiplicador | não |
| GRK02-C-R | Grok (IC02) | C | linear | True | multiplicador | sim |
| GRK02-D-R | Grok (IC02) | D | linear | False | multiplicador | sim |
| GRK02-E-R | Grok (IC02) | F | residual_aesp | True | multiplicador | sim |
| GRK02-F-R | Grok (IC02) | G | area_faixas | True | multiplicador | sim |
| GRK02-G-R | Grok (IC02) | H | blocos_quartos | False | indefinido | sim |
| PPX02-B | Perplexity (IC02) | C | v3 | True | interno | não |
| PPX02-C | Perplexity (IC02) | C | v3 | True | interno | não |
| PPX02-D | Perplexity (IC02) | D | linear | False | multiplicador | não |
| PPX02-E | Perplexity (IC02) | F | residual_aesp | True | multiplicador | não |
| PPX02-F | Perplexity (IC02) | G | mult_potencia_aesp | True | multiplicador | não |
| INS02-C | Instinct (IC02) | C | linear | True | indefinido | não |
| INS02-D | Instinct (IC02) | D | linear | False | indefinido | não |
| INS02-E | Instinct (IC02) | F | residual_instinct | True | indefinido | não |
| INS02-F | Instinct (IC02) | G | residual_instinct | True | indefinido | não |
| LAB03-H1 | Laboratório IC03 (nova hipótese) | F | residual_instinct | True | multiplicador | não |
| LAB03-H2 | Laboratório IC03 (nova hipótese) | D | porte_categorico | opcional | multiplicador | não |

## HIST-V3 — Histórico Marilene

- **Fórmula original (do autor):** T = c·m + 45·max(0, B+L−1); c = 5,0 conv / 7,5 pesada e pré
- **Parâmetros usados no laboratório:** `{"coef": {"convencional": 5.0, "pesada": 7.5, "pre_mudanca": 7.5}, "banho_extra": 45}`
- **Origem declarada dos parâmetros:** 5,0 escolhido para 60 m² = 5h; 1,5× sem justificativa; 45 herdado da V0
- **Modalidades:** `{"tipo": "interno"}`

## HIST-V0 — Histórico Marilene

- **Fórmula original (do autor):** T = 60·(Hq + ceil(max(0, m − Lq)/20)) + 45·max(0, B+L−1); piso 240
- **Parâmetros usados no laboratório:** `{"base_h": {"convencional": {"1": 4, "2": 5, "3": 6, "4": 8}, "pesada": {"1": 5.5, "2": 7, "3": 9, "4": 12}}, "limite_m2": {"1": 70, "2": 80, "3": 100, "4": 120}, "bloco_m2": 20, "min_por_bloco": 60, "banho_extra": 45}`
- **Origem declarada dos parâmetros:** regra antiga de produção (Instinct A1/A2); lavabo como banheiro segue a reprodução do 021
- **Modalidades:** `{"tipo": "interno", "pre_mudanca": "indefinido"}`

## CLA02-C — Claude (IC02)

- **Fórmula original (do autor):** T = 3,2·m² + 30·(B−1) + 15·L
- **Parâmetros usados no laboratório:** `{"m": 3.2, "B_extra": 30, "L": 15}`
- **Origem declarada dos parâmetros:** 3,2 derivado de '150 m² em um dia' (circular)
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.75, "pre_mudanca": 1.75, "faixa_pesada": [1.5, 2.0]}`
- **Frequência:** `{"recorrente": 1.0, "avulsa": 1.2}` (base do autor: recorrente)

## CLA02-D — Claude (IC02)

- **Fórmula original (do autor):** T = 60 (cozinha) + 35 (sala) + 20 (área de serviço) + 30·Q + 45·B + 15·L
- **Parâmetros usados no laboratório:** `{"modulos": {"cozinha": 60, "sala": 35, "area_servico": 20}, "Q": 30, "B": 45, "L": 15}`
- **Origem declarada dos parâmetros:** minutos exibidos pela Donamaid (11/12); lavabo 15 [H]
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.75, "pre_mudanca": 1.75, "faixa_pesada": [1.5, 2.0]}`
- **Frequência:** `{"recorrente": 1.0, "avulsa": 1.2}` (base do autor: recorrente)

## CLA02-E — Claude (IC02)

- **Fórmula original (do autor):** T = 75 + 1,2·m² + 15·Q + 40·B + 15·L
- **Parâmetros usados no laboratório:** `{"fixo": 75, "m": 1.2, "Q": 15, "B": 40, "L": 15}`
- **Origem declarada dos parâmetros:** 1,2 do benchmark EUA; 75/15/40 da Donamaid descontado piso, ajustado ao Caso 002 (circular)
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.75, "pre_mudanca": 1.75, "faixa_pesada": [1.5, 2.0]}`
- **Frequência:** `{"recorrente": 1.0, "avulsa": 1.2}` (base do autor: recorrente)

## CLA02-F — Claude (IC02)

- **Fórmula original (do autor):** 3,6 min/m² até 50; 2,4 de 50 a 100; 1,6 acima de 100; + 35·(B−1) + 15·L
- **Parâmetros usados no laboratório:** `{"faixas": [[50, 3.6], [100, 2.4], [null, 1.6]], "B_extra": 35, "L": 15}`
- **Origem declarada dos parâmetros:** escolhidos para 65 m² ≈ 4h e 150 m² ≈ 8h (circular)
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.75, "pre_mudanca": 1.75, "faixa_pesada": [1.5, 2.0]}`
- **Frequência:** `{"recorrente": 1.0, "avulsa": 1.2}` (base do autor: recorrente)

## CLA02-G — Claude (IC02)

- **Fórmula original (do autor):** T = 90 + 60·Q + 30·B + 15·L; +30 min por 20 m² ou fração acima de 70/80/100/120
- **Parâmetros usados no laboratório:** `{"fixo": 90, "Q": 60, "B": 30, "L": 15, "limite_m2": {"1": 70, "2": 80, "3": 100, "4": 120}, "bloco_m2": 20, "min_por_bloco": 30}`
- **Origem declarada dos parâmetros:** reproduz blocos da Contrataly; limites da V0 com acréscimo reduzido [H]
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.75, "pre_mudanca": 1.75, "faixa_pesada": [1.5, 2.0]}`
- **Frequência:** `{"recorrente": 1.0, "avulsa": 1.2}` (base do autor: recorrente)

## GPT02-C — GPT Anônimo (IC02)

- **Fórmula original (do autor):** T = 100 + 1,8·M + X
- **Parâmetros usados no laboratório:** `{"fixo": 100, "m": 1.8}`
- **Origem declarada dos parâmetros:** escolhidos para curva próxima das referências e do caso de 65 m²
- **Modalidades:** `{"tipo": "indefinido"}`
- **Condição:** `{"aplica_em": "total", "leve": 0.9, "normal": 1.0, "acumulada": 1.25}`

## GPT02-D — GPT Anônimo (IC02)

- **Fórmula original (do autor):** T = 120 + 30·Q + 40·B + 15·L + X (20 preparação + 50 cozinha + 35 sala + 15 área)
- **Parâmetros usados no laboratório:** `{"modulos": {"preparacao": 20, "cozinha": 50, "sala": 35, "area_servico": 15}, "Q": 30, "B": 40, "L": 15}`
- **Origem declarada dos parâmetros:** estrutura das referências comerciais; não medidos
- **Modalidades:** `{"tipo": "indefinido"}`
- **Condição:** `{"aplica_em": "total", "leve": 0.9, "normal": 1.0, "acumulada": 1.25}`

## GPT02-E — GPT Anônimo (IC02)

- **Fórmula original (do autor):** T = 90 + 1,1·M + 15·Q + 35·B + 15·L + X
- **Parâmetros usados no laboratório:** `{"fixo": 90, "m": 1.1, "Q": 15, "B": 35, "L": 15}`
- **Origem declarada dos parâmetros:** hipóteses do autor
- **Modalidades:** `{"tipo": "componentes", "pesada": {"fixo": 1.4, "area": 1.4, "quartos": 1.3, "banheiros": 1.6, "lavabos": 1.4}, "pre_mudanca": {"fixo": 1.4, "area": 1.5, "quartos": 0.6, "banheiros": 1.5, "lavabos": 1.4}}`
- **Condição:** `{"aplica_em": "total", "leve": 0.9, "normal": 1.0, "acumulada": 1.25}`

## GPT02-F — GPT Anônimo (IC02)

- **Fórmula original (do autor):** T = 90 + 72·(M/65)^0,75 + 15·Q + 35·B + 15·L + X
- **Parâmetros usados no laboratório:** `{"fixo": 90, "k": 72, "m0": 65, "expo": 0.75, "Q": 15, "B": 35, "L": 15}`
- **Origem declarada dos parâmetros:** expoente 0,75 hipótese; 72 normaliza para E em 65 m²
- **Modalidades:** `{"tipo": "indefinido"}`
- **Condição:** `{"aplica_em": "total", "leve": 0.9, "normal": 1.0, "acumulada": 1.25}`

## GEM02-C — Gemini (IC02)

- **Fórmula original (do autor):** T = 60 + 2,5·A + 30·max(0, B−1) + 15·L
- **Parâmetros usados no laboratório:** `{"fixo": 60, "m": 2.5, "B_extra": 30, "L": 15}`
- **Origem declarada dos parâmetros:** hipótese do autor
- **Modalidades:** `{"tipo": "indefinido"}`

## GEM02-D — Gemini (IC02)

- **Fórmula original (do autor):** T = 105 + 30·Q + 45·B + 15·L (105 = 50 cozinha + 35 sala + 20 área)
- **Parâmetros usados no laboratório:** `{"modulos": {"cozinha": 50, "sala": 35, "area_servico": 20}, "Q": 30, "B": 45, "L": 15}`
- **Origem declarada dos parâmetros:** estrutura Donamaid ajustada; o autor cita cozinha 60 da Donamaid mas usa 50
- **Modalidades:** `{"tipo": "indefinido"}`

## GEM02-E — Gemini (IC02)

- **Fórmula original (do autor):** T = 60 + 1,8·A + 15·Q + 35·B + 15·L
- **Parâmetros usados no laboratório:** `{"fixo": 60, "m": 1.8, "Q": 15, "B": 35, "L": 15}`
- **Origem declarada dos parâmetros:** hipótese do autor
- **Modalidades:** `{"tipo": "indefinido"}`

## GEM02-F — Gemini (IC02)

- **Fórmula original (do autor):** T = 55 + f(A) + 15·Q + 35·B + 15·L; f: 2,0 até 60; 1,4 de 61 a 120; 1,0 acima
- **Parâmetros usados no laboratório:** `{"fixo": 55, "faixas": [[60, 2.0], [120, 1.4], [null, 1.0]], "Q": 15, "B": 35, "L": 15}`
- **Origem declarada dos parâmetros:** hipótese; ajustado para 65 m² (×0,9) = 4h e 150 m² = 8h (circular)
- **Modalidades:** `{"tipo": "indefinido"}`

## GEM02-G — Gemini (IC02)

- **Fórmula original (do autor):** T = T_F × K_serviço × K_estado + extras; K_serv 1,0/1,4/1,3; K_estado 0,85–0,90 recorrente, 1,0 avulsa, 1,15 acumulada
- **Parâmetros usados no laboratório:** `{"fixo": 55, "faixas": [[60, 2.0], [120, 1.4], [null, 1.0]], "Q": 15, "B": 35, "L": 15}`
- **Origem declarada dos parâmetros:** hipóteses do autor; matriz do autor usa K_estado 0,9
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.4, "pre_mudanca": 1.3}`
- **Frequência:** `{"recorrente": 0.9, "avulsa": 1.0, "acumulada": 1.15}` (base do autor: avulsa)

## GRK02-C-R — Grok (IC02)

- **Fórmula original (do autor):** Minutos = m² × c' + ajustes leves de banheiro; c' 3,5–4,0 conv, 5,5–6,0 pesada (até ≈100 m²)
- **Parâmetros usados no laboratório:** `{"m": 3.75, "B_extra": 35, "L": 17.5, "m_max_dominio": 100}`
- **Origem declarada dos parâmetros:** âncoras de mercado + Caso 002
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.5333, "pre_mudanca": 1.5333}`
- **RECONSTRUÇÃO (não é o original):** Original dá faixas (3,5–4,0 min/m²; banheiro adicional 30–40; lavabo 15–20) e 'coeficiente decrescente ou teto suave' acima de ~100 m² sem definição. Reconstrução: pontos médios; domínio limitado a m ≤ 100.

## GRK02-D-R — Grok (IC02)

- **Fórmula original (do autor):** Soma de blocos por cômodo (faixas) × condição (0,9/1,0/1,3–1,6)
- **Parâmetros usados no laboratório:** `{"modulos": {"base": 30, "sala": 32.5, "cozinha": 50, "area_servico": 20}, "Q": 25, "B": 42.5, "L": 16}`
- **Origem declarada dos parâmetros:** decomposição lógica + extras observados
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.45, "pre_mudanca": 1.45}`
- **RECONSTRUÇÃO (não é o original):** Original dá faixas por cômodo. Reconstrução: pontos médios (base 30, sala 32,5, cozinha 50, área 20, quarto 25, banheiro 42,5, lavabo 16); condição pesada 1,3–1,6 → 1,45.

## GRK02-E-R — Grok (IC02)

- **Fórmula original (do autor):** Base D + correção ±0,8–1,2 min/m² sobre a área que excede a área típica dos cômodos
- **Parâmetros usados no laboratório:** `{"modulos": {"base": 30, "sala": 32.5, "cozinha": 50, "area_servico": 20}, "Q": 25, "B": 42.5, "L": 16, "c": 1.0, "simetrico": true, "aesp": {"1": 45, "2": 67.5, "3": 97.5, "4": 140}}`
- **Origem declarada dos parâmetros:** combinação de D e C
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.45, "pre_mudanca": 1.45}`
- **RECONSTRUÇÃO (não é o original):** Base D-R + 1,0 min/m² (ponto médio de 0,8–1,2) sobre a diferença para a área típica (pontos médios 45/67,5/97,5/140); sinal ± conforme o texto, sem limite.

## GRK02-F-R — Grok (IC02)

- **Fórmula original (do autor):** a·m^b + blocos (b 0,75–0,85) OU faixas 4,0/3,2/2,5–2,8 + blocos
- **Parâmetros usados no laboratório:** `{"faixas": [[70, 4.0], [120, 3.2], [null, 2.65]], "B_extra": 35, "L": 17.5}`
- **Origem declarada dos parâmetros:** hipótese de não linearidade
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.45, "pre_mudanca": 1.45}`
- **RECONSTRUÇÃO (não é o original):** Variante por faixas do original (4,0 até 70; 3,2 de 70 a 120; 2,5–2,8 acima → 2,65) + blocos de banheiro do C-R (35 por banheiro extra, 17,5 por lavabo), cuja inclusão o texto não especifica.

## GRK02-G-R — Grok (IC02)

- **Fórmula original (do autor):** Blocos comerciais 4/6/8h/'equipe' ajustados por quartos+banheiros+condição
- **Parâmetros usados no laboratório:** `{"horas": {"1": 4, "2": 5.5, "3": 7, "4": 8}}`
- **Origem declarada dos parâmetros:** prática comercial observada
- **Modalidades:** `{"tipo": "indefinido"}`
- **RECONSTRUÇÃO (não é o original):** Blocos: ≤1q → 4h; 2q → 5–6h (5,5); 3q → 6–8h (7); ≥4q → 8h+ (registrado 8, com alerta). Banheiros e condição sem regra numérica.

## PPX02-B — Perplexity (IC02)

- **Fórmula original (do autor):** Igual à V3 com 4,0 min/m²
- **Parâmetros usados no laboratório:** `{"coef": {"convencional": 4.0, "pesada": 6.0, "pre_mudanca": 6.0}, "banho_extra": 45}`
- **Origem declarada dos parâmetros:** sugestão do relatório 021 [H]; pesada ×1,5 por analogia (não declarada pelo autor)
- **Modalidades:** `{"tipo": "interno"}`

## PPX02-C — Perplexity (IC02)

- **Fórmula original (do autor):** Igual à V3 com 3,2 min/m²
- **Parâmetros usados no laboratório:** `{"coef": {"convencional": 3.2, "pesada": 4.8, "pre_mudanca": 4.8}, "banho_extra": 45}`
- **Origem declarada dos parâmetros:** construído a partir do Caso 002 (circular); pesada ×1,5 por analogia
- **Modalidades:** `{"tipo": "interno"}`

## PPX02-D — Perplexity (IC02)

- **Fórmula original (do autor):** T = 115 + 30q + 45b + 20l
- **Parâmetros usados no laboratório:** `{"fixo": 115, "Q": 30, "B": 45, "L": 20}`
- **Origem declarada dos parâmetros:** estrutura Donamaid; lavabo 20 reproduz 240 min no Caso 002 (circular)
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.5, "pre_mudanca": 1.5, "variantes_pesada": [1.5, 1.75]}`
- **Condição:** `{"aplica_em": "total", "leve": 0.9, "normal": 1.0, "acumulada": 1.2}`
- **Frequência:** `{"recorrente": 0.9, "avulsa": 1.0}` (base do autor: avulsa)

## PPX02-E — Perplexity (IC02)

- **Fórmula original (do autor):** T = D + 1,0·max(0, m² − A_esp(q)); A_esp 45/60/90/150
- **Parâmetros usados no laboratório:** `{"fixo": 115, "Q": 30, "B": 45, "L": 20, "c": 1.0, "simetrico": false, "aesp": {"1": 45, "2": 60, "3": 90, "4": 150}}`
- **Origem declarada dos parâmetros:** A_esp = conversão histórica; 1,0 [H]
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.5, "pre_mudanca": 1.5, "variantes_pesada": [1.5, 1.75]}`
- **Condição:** `{"aplica_em": "total", "leve": 0.9, "normal": 1.0, "acumulada": 1.2}`
- **Frequência:** `{"recorrente": 0.9, "avulsa": 1.0}` (base do autor: avulsa)

## PPX02-F — Perplexity (IC02)

- **Fórmula original (do autor):** T = D·(max(m², A_esp)/A_esp)^0,5
- **Parâmetros usados no laboratório:** `{"fixo": 115, "Q": 30, "B": 45, "L": 20, "expo": 0.5, "aesp": {"1": 45, "2": 60, "3": 90, "4": 150}}`
- **Origem declarada dos parâmetros:** expoente 0,5 ilustrativo
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.5, "pre_mudanca": 1.5, "variantes_pesada": [1.5, 1.75]}`
- **Condição:** `{"aplica_em": "total", "leve": 0.9, "normal": 1.0, "acumulada": 1.2}`

## INS02-C — Instinct (IC02)

- **Fórmula original (do autor):** T = 30 + 3·m·s + X
- **Parâmetros usados no laboratório:** `{"fixo": 30, "m": 3.0}`
- **Origem declarada dos parâmetros:** ponto experimental abaixo de 5
- **Modalidades:** `{"tipo": "indefinido"}`
- **Condição:** `{"aplica_em": ["area"], "normal": 1.0, "acumulada": 1.25}`

## INS02-D — Instinct (IC02)

- **Fórmula original (do autor):** W = 105 + 25q + 40b + 20l; T = 15 + W·s + X
- **Parâmetros usados no laboratório:** `{"fixo": 15, "modulos_W": {"sala": 35, "cozinha": 50, "area_servico": 20}, "Q": 25, "B": 40, "L": 20}`
- **Origem declarada dos parâmetros:** ordem de grandeza da Donamaid; lavabo = metade do banheiro [H]
- **Modalidades:** `{"tipo": "indefinido"}`
- **Condição:** `{"aplica_em": ["modulos", "quartos", "banheiros", "lavabos", "area"], "normal": 1.0, "acumulada": 1.25}`

## INS02-E — Instinct (IC02)

- **Fórmula original (do autor):** R = 45 + 20(q−1); d = m − R; U = max(−60, 1,2·d); T = 15 + (W+U)·s + X
- **Parâmetros usados no laboratório:** `{"fixo": 15, "modulos_W": {"sala": 35, "cozinha": 50, "area_servico": 20}, "Q": 25, "B": 40, "L": 20, "R0": 45, "Rq": 20, "slope": 1.2, "cap": -60, "limiar": null, "slope2": null}`
- **Origem declarada dos parâmetros:** parâmetros experimentais
- **Modalidades:** `{"tipo": "indefinido"}`
- **Condição:** `{"aplica_em": ["modulos", "quartos", "banheiros", "lavabos", "area"], "normal": 1.0, "acumulada": 1.25}`

## INS02-F — Instinct (IC02)

- **Fórmula original (do autor):** Como E; para d > 30: U = 36 + 0,6·(d − 30)
- **Parâmetros usados no laboratório:** `{"fixo": 15, "modulos_W": {"sala": 35, "cozinha": 50, "area_servico": 20}, "Q": 25, "B": 40, "L": 20, "R0": 45, "Rq": 20, "slope": 1.2, "cap": -60, "limiar": 30, "slope2": 0.6}`
- **Origem declarada dos parâmetros:** patamar e inclinação escolhas de sensibilidade
- **Modalidades:** `{"tipo": "indefinido"}`
- **Condição:** `{"aplica_em": ["modulos", "quartos", "banheiros", "lavabos", "area"], "normal": 1.0, "acumulada": 1.25}`

## LAB03-H1 — Laboratório IC03 (nova hipótese)

- **Fórmula original (do autor):** Ambientes (medianas do conselho) + área residual linear com limite: T = 117,5 + 30Q + 43,75B + 15,5L + max(−60, 1,0·(m − Aref(Q))), Aref = conversão histórica 45/60/90/150
- **Parâmetros usados no laboratório:** `{"fixo": 117.5, "Q": 30, "B": 43.75, "L": 15.5, "aref_tabela": {"1": 45, "2": 60, "3": 90, "4": 150}, "slope": 1.0, "cap": -60, "limiar": null, "slope2": null}`
- **Origem declarada dos parâmetros:** medianas dos módulos D dos 6 pareceres; inclinação mediana (1,0); limite −60 do Instinct. Mediana de opiniões NÃO é validação: serve só como comparador central.
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.5, "pre_mudanca": 1.5, "faixa_pesada": [1.4, 1.75]}`

## LAB03-H2 — Laboratório IC03 (nova hipótese)

- **Fórmula original (do autor):** T = (117,5 + 30Q + 43,75B + 15,5L) × k_porte; k = 0,9 compacto / 1,0 típico / 1,15 amplo; porte vem de m/Aref(Q) (<0,85 compacto; >1,25 amplo) ou da descrição da cliente
- **Parâmetros usados no laboratório:** `{"fixo": 117.5, "Q": 30, "B": 43.75, "L": 15.5, "aref_tabela": {"1": 45, "2": 60, "3": 90, "4": 150}, "k": {"compacto": 0.9, "tipico": 1.0, "amplo": 1.15}, "corte_compacto": 0.85, "corte_amplo": 1.25}`
- **Origem declarada dos parâmetros:** hipótese do laboratório para testar se uma pergunta categórica de porte substitui a metragem
- **Modalidades:** `{"tipo": "multiplicador", "pesada": 1.5, "pre_mudanca": 1.5, "faixa_pesada": [1.4, 1.75]}`

## Referências de mercado (não são modelos de esforço)

- **MKT-DONAMAID**: T = 115 + 30q + 45(b+l). ajuste exato aos 6 perfis relatados (Perplexity e Claude, a partir da Pesquisa 11/12); minutos exibidos pelo simulador, NÃO tempo medido.
- **MKT-CONTRATALY**: T = 90 + 60q + 30b (lavabo sem campo). ajuste exato aos blocos sugeridos relatados; NÃO tempo medido.

## Camadas de incerteza (complementares; não são estimativas centrais)

- **U-GPT02** (GPT Anônimo): `{"tipo": "relativa", "inferior": 0.8, "superior": 1.2}`
- **U-PPX02** (Perplexity (modelo G)): `{"tipo": "relativa", "inferior": 0.85, "superior": 1.25}`
- **U-CLA02** (Claude): `{"tipo": "relativa", "inferior": 0.85, "superior": 1.15, "pesada": [0.75, 1.25]}`
- **U-INS02** (Instinct (modelo G)): `{"tipo": "absoluta", "menos_min": 30, "mais_min": 30, "sem_area_min": 60, "piso_inferior_min": 15}`

## Extras (minutos; somados antes do arredondamento único)

- geladeira: histórico 30; faixa do conselho 30–60
- fogao_forno: histórico 30; faixa do conselho 30–45
- armarios: histórico 45; faixa do conselho 30–60
- janelas: histórico 30; faixa do conselho 20–60
- varanda: histórico 20; faixa do conselho 15–40
- passadoria_pequena: histórico 90; faixa do conselho 60–120
- passadoria_grande: histórico 180; faixa do conselho 120–180
