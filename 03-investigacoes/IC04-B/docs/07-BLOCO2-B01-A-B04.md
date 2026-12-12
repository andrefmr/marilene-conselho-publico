# IC04-B · Bloco 2: remuneração, preços, monetização e custos (B01 a B04)

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

**Nada aqui é preço, repasse, comissão, margem ou fornecedor homologados.** Os números saem de cenários H sobre o registro `config/parametros-v2.csv`, com 124 parâmetros. O v2 incorpora as 10 buscas do Bloco 2 (`evidencias/registro-buscas.csv`).

- Saídas: `resultados/bloco2/`.
- Testes: 100 de 100 aprovados (`resultados/testes_bloco2.txt`).

## 0. O que mudou no registro com as buscas

| Parâmetro | Antes | Agora | Classe e fonte |
|---|---|---|---|
| R12 DAS-MEI | faixa H de R$0 a 170 | **R$86,05/mês** (INSS R$81,05 + ISS R$5) | F, Receita Federal (busca 1) |
| F11 liquidação do cartão | H de 2 a 30 dias | **30 dias**; Pix em 2 dias | F, Stripe Brasil (busca 7) |
| G12 câmbio | H 5,5 | base **R$5,69** (PTAX de 04/12/2026) | D (busca 6) |
| G14 IOF | H de 0 a 6,38% | **3,5%** | D (busca 5), conferir no Planalto |
| G07b WhatsApp | USD 0,0068 + câmbio | **R$0,0350 por mensagem de utilidade**, faturada em BRL | F (moeda) / D (valor) (busca 4) |
| X02 alíquota | H 6 / 11 / 17% | H **6 / 6 / 15,5%** (Simples, anexo III ou V, faixa 1) | D (busca 2) |
| X04 ISS intermediação | — | **5%** (item 10.02, fora do Simples) | F, Prefeitura de SP (busca 3) |
| P03 multiplicador CLT | H 1,5 / 1,8 / 2,2 | H **1,4 / 1,6 / 2,0** | I (busca 10) |
| R18 emprego doméstico | — | **R$13,73 por hora trabalhada** | I, sobre eSocial e LC 150 (busca 9) |

- [L] A tarifa do split do Asaas não foi encontrada (busca 8). F13 continua lacuna.

## B02 · Preços e competitividade

Saídas: `b02_ofertas_comparaveis.csv` e `b02_posicionamentos.csv`.
- [I] Só entram ofertas convencionais, de uma profissional, com a **mesma duração de bloco**.
- [L] Perfis e escopos não são idênticos (L04, LB-09).

| Bloco | Ofertas de tela | A (menor) | B, diretriz [P] (mediana → maior) | C premium [D] |
|---|---|---|---|---|
| 4h | 160 · 169 · 196,90 · 200 · 224,75 | R$160 | **R$196,90 a 224,75** | R$250 |
| 6h | 205 · 220 · 229 · 242,90 · 245,75 | R$205 | **R$229 a 245,75** | R$280 |
| 8h | 245 · 250 · 277,25 | R$245 | **R$250 a 277,25** | R$330 |

- [I] **De 4h para 8h, o preço B sobe só cerca de R$53**, ou seja, cerca de R$13 por hora adicional na faixa B. É a mesma estrutura "parte fixa por visita + hora marginal barata" vista no Bloco 1.
- [F] Promoções (SOS), fim de semana (+R$20, Maria Brasileira) e "a partir de" (Apepê) estão marcados; não são preço regular.
- **Onde não funciona:**
  - preço A combinado com repasse de R$30/h dá contribuição após aquisição negativa já em 4h. Com R$160, o repasse máximo é R$23,77/h;
  - o posicionamento C não tem evidência de demanda: um único caso declarado.

## B01 · Remuneração e atratividade

Saídas: `b01_remuneracao.csv` (grade de 3, 4, 6 e 8h; modelos por hora, visita + hora e mínimo garantido; deslocamento de 60, 120 ou 180 min; 1 ou 2 visitas por dia) e `b01_fronteiras_remuneracao.csv`.

**Repasse máximo suportável por hora com o preço B** [I/H] (contribuição após aquisição = 0, registro base, raiz validada):

| Bloco | B mínimo | B máximo | Mesma B máxima, cliente avulsa (1 serviço) | Mesma B máxima, cliente recorrente (20 serviços) |
|---|---|---|---|---|
| 4h | R$32,77 | **R$39,56** | R$23,64 | R$43,80 |
| 6h | R$27,06 | **R$29,79** | R$19,18 | R$32,62 |
| 8h | R$22,86 | **R$26,18** | R$18,22 | R$28,30 |

**Profissional com repasse de R$30/h** [I/H] (preço B médio, 2h de deslocamento por dia, 1 visita, transporte reembolsado, alimentação de R$15, DAS-MEI rateado):

| Bloco | Líquido por visita | Líquido por hora trabalhada | **Líquido por hora comprometida** | Bruto por dia ÷ CCT R$234 | Contribuição após aquisição |
|---|---|---|---|---|---|
| 4h | R$96,40 | R$24,10 | **R$15,42** | 0,59 | +R$23,23 |
| 6h | R$156,40 | R$26,07 | **R$18,96** | 0,85 | −R$8,91 |
| 8h | R$216,40 | R$27,05 | **R$21,11** | 1,11 | −R$41,32 |

Leituras:
- [I] **Tensão estrutural.** Para a profissional, o serviço longo é melhor: o deslocamento se dilui. Para a Marilene, é pior: o preço B cresce pouco com as horas. Um repasse por hora único não fecha as duas pontas em todas as durações.
- [I] **Duas visitas de 4h no mesmo dia** (visita + hora, R$30 + R$22/h) dão R$213 líquidos por dia e R$20,30 por hora comprometida, com contribuição positiva (+R$25). Só valem como sensibilidade: dependem de agenda, deslocamento curto e aceite voluntário (L05).
- [I] Comparadores, sem igualar regimes:
  - emprego doméstico: R$13,73 por hora trabalhada (R18). O autônomo com R$30/h tem 1,8 a 2,0 vezes esse valor por hora trabalhada, mas arca com ocupação incerta, sem férias, 13º, FGTS nem estabilidade;
  - CCT de R$234 é referência por dia (facultativa). Só o bloco de 8h com R$30/h passa dela no bruto do dia.
- [L] Não há dado de ganho real por hora comprometida (A01, K01 a K03). A "atratividade" segue sem limiar observado.
- **Onde não funciona:**
  - repasse de R$30/h ou mais em blocos de 6h a 8h com preço B;
  - com cliente avulsa, qualquer repasse acima de cerca de R$24/h em 4h, ou de R$18 a 19/h em 6h e 8h;
  - serviço de 3h com comissão de 20% (contribuição após aquisição de −R$22).
  - Deslocamento de 3h por dia derruba a hora comprometida em cerca de 28% frente a 1h (R$18,36 → R$13,30 em 4h).

## B03 · Monetização

Saída: `b03_monetizacao.csv`. Seis regras com denominador explícito (Bloco 1.1); repasse de R$30/h e registro base.

| Bloco | Comissão 20% s/ total | 20% sem reembolso (= acréscimo de 25%) | Fixa R$30 | Híbrido R$10 + 10% |
|---|---|---|---|---|
| 4h | R$173 (abaixo de B) | R$169 (abaixo) | R$169 (abaixo) | R$163 (abaixo) |
| 6h | R$248 (acima) | R$244 (**dentro**) | R$229 (abaixo) | R$230 (**dentro**) |
| 8h | R$323 (acima) | R$319 (acima) | R$289 (acima) | R$297 (acima) |

- [I] **Nenhuma regra com repasse por hora fixo cai dentro de B em todas as durações.** Regras percentuais sobem rápido demais com as horas; a taxa fixa cobra pouco nos serviços curtos. O modo de monetização importa menos que a **estrutura de repasse** (visita + hora) e a escada de preço por duração.
- [F] Comissão sobre o total encarece o reembolso de transporte: mais R$4,69 no preço de 4h, sem valor para ninguém. Comissão não é margem: em 4h, sobre o preço sem reembolso, a margem de contribuição sobre a receita fica em cerca de 29%.
- [I] Base tributária: em T-B, sobre o valor cobrado, o tributo de 4h vai de R$1,80 para R$10,13. Isso derruba a contribuição na hipótese de enquadramento como prestação (item A, X01 L).

| Alternativa | Piloto | Operação validada ou madura |
|---|---|---|
| Taxa fixa por serviço | [I] Simples de explicar e conciliar; pesa no ticket baixo | Pode virar parte de híbrido |
| Comissão sem reembolso / acréscimo sobre repasse | [I] Transparente se a base for explícita; não incide sobre transporte | Viável com escada de preço por duração |
| Comissão sobre o total | [I] Desaconselhável: tributa reembolsos | — |
| Híbrido fixo + % | [I] Mais complexo; melhor aderência a B em 6h | Candidato após medir o mix de durações |
| Preço fechado por duração | [I] Alinha com B; a Marilene absorve o erro de dimensionamento | Exige dados de duração real (D05) |
| Recorrência, pacote ou assinatura | [I] Adiar (IC04-A D07c) | Só com retenção e capacidade medidas |

- **Onde não funciona:**
  - comissão percentual em serviço curto (3h);
  - qualquer regra com base T-B e alíquota acima de 6%;
  - desconto de recorrência financiado pela Marilene sem aumento comprovado de retenção.

## B04 · Estrutura integral de custos

Saída: `b04_custos.csv`. Seis categorias, cada item classificado, duas contas e dois volumes de **grade** (50 e 300 serviços por mês, não demanda). Ponto de cálculo: preço B médio de 4h e R$30/h.

| Conta | 50 serviços/mês | 300 serviços/mês |
|---|---|---|
| Desembolso do piloto (fundador executa: atendimento, gestão, tecnologia e conciliação) | R$3.278/mês · **R$65,56/serviço** | R$13.025/mês · **R$43,42/serviço** |
| Custo integral delegável (substituição integral, item B) | R$9.910/mês · **R$198,21/serviço** | R$22.119/mês · **R$73,73/serviço** |

- Receita da Marilene por serviço nesse ponto: **R$72,06**.
- Maiores linhas por serviço na conta delegável com 300 serviços por mês:
  - CAC amortizado: R$20,00;
  - gestão e supervisão: R$10,00;
  - atendimento: R$9,85;
  - manutenção e evolução tecnológica: R$8,80;
  - tributos T-A: R$4,32;
  - cobrança: R$3,77;
  - perdas: R$3,20.
- IA (R$1,35) e mensageria (R$0,35) continuam pequenas no variável.
- [I] Com executores contratados, o **caixa** paga degraus de FTE: 1 FTE (R$3.154) com 50 serviços e 2 FTE (R$6.308) com 300. No caixa, esse valor substitui as linhas de atendimento, gestão e conciliação.
- **Onde não funciona:**
  - [H] no ponto base, **a operação integralmente delegada fica no zero ou negativa mesmo com 300 serviços por mês**: R$73,73 de custo contra R$72,06 de receita;
  - com 50 serviços por mês, o custo delegável por serviço é quase 3 vezes a receita;
  - o piloto só "fecha" no caixa porque o fundador não é pago. A memória econômica precisa acompanhar o caixa.
- [L] Custos ainda sem verificação: split do Asaas, antecipação, APIs de identidade, admissibilidade de antecedentes (S02), seguro, jurídico e CAC.

## Variáveis dominantes revistas (para o Bloco 3)

[I] Em ordem de efeito observado no Bloco 2:
1. Estrutura e nível do repasse por duração.
2. Preço B por duração.
3. Retenção da cliente e CAC.
4. Base tributária (T-A × T-B).
5. Horas humanas de gestão e atendimento na delegação.
6. Erro de dimensionamento sob preço fechado.
7. Deslocamento, que pesa na atratividade e não no caixa da Marilene.

## Decisões que o laboratório não toma [P]

- Repasse por hora único ou visita + hora, e o nível de cada componente.
- Escada de preço por duração dentro de B.
- Política para serviços longos de 8h ou mais: preço acima de B, divisão em duas profissionais ou dois dias (IC03).
- Base tributária e enquadramento (exige parecer profissional).
- Fornecedor de pagamentos.

Nenhuma dessas decisões impede o Bloco 3, que vai tratá-las como cenários.

## Lista de verificação atualizada

Ver `evidencias/lista-verificacao-chatgpt.md`. Os itens 3, 7, 8 e 12 foram respondidos pelas buscas. Os itens 1, 2, 4, 5 e 9 foram respondidos parcialmente, com fonte secundária ou com valor não oficial. Os itens 10 e 11 seguem abertos.
