# IC04-B · Consolidação das conclusões (autorização do Bloco 4, item 2)

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

**Natureza de toda conclusão: "sob hipóteses H; não comprovado".** Nada é homologado: nem preço, remuneração, modalidade, desconto, comissão, margem, fórmula, fornecedor, estrutura de delegação ou investimento.

Regras desta consolidação:
- todos os resultados anteriores ficam preservados nos commits e CSVs de origem;
- cada conclusão revista aparece com a situação (corrigida, substituída, condicionada ou reforçada) e onde foi revista;
- a faixa B **não** é teto comercial;
- "alternativa mais favorável entre as simuladas" **não** significa "alternativa rentável e operacionalmente disponível".

Tabela estruturada: `resultados/bloco4/consolidacao_conclusoes.csv`.

## 1. Conclusões revistas

| Conclusão original | Onde | Situação | Revista em | Motivo |
|---|---|---|---|---|
| Funções de contribuição lineares | Bloco 1, docs/02 §6 | **corrigida** | Bloco 1.1, item 07 | divisão por (1 − t) e trechos; varredura + bisseção |
| R05 (CCT/8h) como âncora de R08 | Bloco 1 | **substituída** | Bloco 1.1, item 01 | a CCT só existe em BRL/dia; R05 é ilustrativa |
| C09 premium 250–330 como faixa de 4h | Bloco 1 | **substituída** | Bloco 1.1 | separada por duração (C09, C09b, C09c) |
| Motor `fluxos.py` com valores padrão | Bloco 1 | **substituída** | Bloco 1.1, item 04 | `motor.py` sem valores implícitos |
| "IA, mensagens e câmbio pesam pouco" | Blocos 1 e 2 | **condicionada** | Bloco 1.1; Bloco 3.1, item 6 | vale só para o variável e depende do modelo de IA: até 24% da receita da Marilene |
| `resultado_caixa_piloto` mensal | Bloco 1.1 | **corrigida (errata)** | Bloco 2.1, item 2 | usava CAC amortizado; `mensal_v2` separa quatro leituras |
| Degrau de FTE ao custo de SAC para todas as funções | Bloco 2, B04 | **corrigida (errata)** | Bloco 2.1, item 5 | custo por função |
| "Mediana → maior" como faixa B de mercado | Bloco 2, B02 | **condicionada** | Bloco 2.1, item 1 | amostra não representativa; promoções separadas |
| "A faixa B sustenta…" / "exige preço acima de B" | Bloco 3, B05 | **substituída** | Bloco 3.1, item 1 | B não é limite nem teto comercial; preço necessário calculado por meta |
| 6h e 8h negativas | Blocos 2 e 3 | **condicionada** | Bloco 3.1, itens 1 e 6 | dependente de parâmetros (6h positiva no favorável); não recomendar exclusão |
| 8h em dois dias: R$21,32/h comprometida | Bloco 3 | **corrigida (errata)** | Bloco 3.1, item 5 | um deslocamento por dia; valor correto R$16,38 |
| Menor escala por grade de 10, só o primeiro ponto | Bloco 3 | **substituída** | Bloco 3.1, item 5 | varredura inteira, todos os intervalos |
| Delegação integral só no favorável, ~290/mês | Bloco 3 | **condicionada** | Bloco 3.1, item 3 | alternativas progressivas; A4/A5 em degraus nunca são as melhores na grade |
| Desconto de recorrência | Bloco 3 | **reforçada** | Bloco 3.1, item 4 | piora o caixa mesmo com retenção maior (hipótese) |
| A2 como melhor alternativa de delegação | Bloco 3.1, item 3 | **condicionada** | Bloco 4 (esta consolidação) | melhor entre as simuladas ≠ rentável e disponível: "por demanda" e P13 não verificados; no base, resultado com o fundador precificado só positivo perto de 2.000/mês |
| Equilíbrio de caixa A0 no base: 127/mês | Bloco 3.1, item 3 | **condicionada** | Bloco 4, auditoria A2 | a entrevista da profissional feita pelo fundador entrava como caixa; como trabalho do fundador, 111/mês. Ambas as leituras ficam publicadas |
| Ranking de variáveis dominantes | Bloco 3, B06; Bloco 3.1, item 6 | **condicionada** | Bloco 4, auditoria A5 | o mix de durações muda o sinal no base e não estava na sensibilidade; seria a 4ª variável |
| Ordem das medições | Bloco 3.1, item 6 | **substituída** (como proposta) | Bloco 4, B08 | quatro critérios separados; base tributária e pareceres antes do piloto; retenção começa cedo e conclui por último |

## 2. Conclusões vigentes

### 2.1 Robustas às hipóteses (testadas com as demais hipóteses no extremo favorável)

- [I] Cliente avulsa com CAC de R$80 não se paga, mesmo com o maior preço regular da amostra (−R$20 a −85 por serviço).
- [I] Duas profissionais em 8h custam mais que uma, mesmo sem sobrecarga (transporte e qualificação por profissional).
- [I] O subdimensionamento reduz a contribuição da Marilene (regra D05: a profissional recebe pelas horas trabalhadas; a cliente paga o contratado).
- [I] O desconto de recorrência pago pela Marilene piora o caixa mesmo que a retenção suba de 4 para 20 serviços.
- [I] No cenário adverso (retenção 2, CAC R$150, alíquota máxima, perdas máximas), **nenhuma escala fecha** e cada etapa adicional amplia o prejuízo.
- [I] Na validação (E0–E3), o maior "investimento" é o **tempo não remunerado do fundador** (≈R$107 mil, ≈2.000 h, no base), maior que a necessidade de caixa (≈R$27 mil).

### 2.2 Dependentes dos parâmetros

- [I] O sinal da contribuição no base: o ponto base está **na fronteira** (retenção 4 contra 4,21 necessária; CAC R$80 contra R$76 máximo).
- [I] 6h e 8h negativas com o preço da amostra (6h positiva no favorável).
- [I] O peso da IA (de R$1,35 a R$17,27 por serviço, conforme modelo e tokens).
- [I] O mix de durações (4h +R$13,81; 6h −R$8,91; 8h −R$31,89 por serviço no base).
- [I] Os volumes de equilíbrio (27 a 30/mês no favorável; 111 a 130/mês no base; nenhum no adverso).

### 2.3 Preço: B não é teto

- [I] Para entregar R$20/h comprometida à profissional e +R$10 de contribuição: R$226 (4h), R$267 (6h), R$308 (8h). Em 6h e 8h, isso fica 9% a 11% **acima do maior preço regular da amostra**. A amostra é de conveniência; a aceitação desse preço é lacuna (L), não conclusão.
- [I] Preço mínimo para contribuição ≥ 0 após aquisição, no base: R$196 (4h), R$247 (6h), R$298 (8h).

### 2.4 Delegação: mais favorável entre as simuladas ≠ rentável e disponível

| Pergunta | Resposta [I] |
|---|---|
| Qual alternativa é a mais favorável entre as simuladas? | A0 até ~100/mês; A2 (tecnologia e atendimento por demanda) a partir de ~200/mês, com o tempo do fundador precificado |
| Ela é rentável? | No favorável, sim, sob hipótese. No base, só perto de 2.000/mês com o fundador precificado. No adverso, não |
| Ela está operacionalmente disponível? | **Não verificado.** Não se sabe se existe atendimento "por demanda" ao preço suposto (P13 = 1,3 × hora CLT equivalente) |
| A contratação em degraus (A4/A5)? | Nunca é a melhor na grade simulada |

## 3. Onde não funciona (síntese)

- Retenção baixa (≤ 2 serviços por cliente) ou CAC alto (≥ R$150), em qualquer escala.
- Cliente avulsa com CAC na faixa base.
- Base tributária T-B com alíquota máxima, em 6h e 8h.
- Delegação contratada em degraus com volume baixo.
- Desconto de recorrência pago pela Marilene.
- Subsídio permanente de atratividade sem mudança de preço ou estrutura (cresce com o volume).
- Fundador sem disponibilidade de ~100 a 160 h/mês nas etapas de validação.
