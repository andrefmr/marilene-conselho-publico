# IC04-B · Ponto de controle obrigatório do Bloco 1 (item E da autorização)

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

**Bloco 2 não iniciado. Aguarda autorização expressa do fundador.**

## 1. Registro consolidado de parâmetros

- [F] `config/parametros.csv` tem 91 parâmetros:
  - por classe: 24 F · 2 D · 6 I · 56 H · 3 L;
  - por tipo: 25 dados de fonte, 6 derivados, 6 regras, 51 faixas hipotéticas e 3 lacunas sem valor.
- Cada parâmetro tem unidade, mínimo, base, máximo, classe, origem, justificativa, contexto e limitações.
- As transformações estão em `config/reclassificacoes.csv`. O validador e os testes impedem lacuna com valor e faixa H sem mínimo, base e máximo.

## 2. Premissas econômicas e classificações

- [F] Usadas da IC04-A:
  - tarifas de pagamento (Stripe e Asaas);
  - WhatsApp, IA e infraestrutura (em USD);
  - transporte SPTrans;
  - CCT de R$234 por dia (facultativa);
  - pisos do emprego doméstico;
  - contabilidade;
  - preços de tela por perfil.
- [D] Salários-base de SAC e assistente administrativo.
- [I] Conversões em hora, estrutura do preço de tela e ponte de esforço.
- [H] Todas as faixas de cenário, inclusive esforço e fronteiras da IC03.
- [P] Já aprovadas e respeitadas:
  - D05;
  - D07;
  - os 5 fundamentos econômicos;
  - a comissão de 5% não é restrição;
  - o desconto não comprime o repasse (M03 = 1, mas a fração continua decisão do fundador).

## 3. Faixas hipotéticas propostas (H) e justificativas

| Parâmetro | Mínimo / base / máximo | Justificativa |
|---|---|---|
| Repasse por hora (R08) | R$25 / 30 / 45 | CCT de R$234/8h = R$29,25/h; preço premium por hora em 8h ≈ R$41 |
| Preço de 4h, A / B / C (C07 a C09) | 140–160 / 190–230 / 250–330 | menores ofertas de tela / plataformas e agências intermediárias / caso premium declarado |
| Taxa percentual (M01) | 10 / 20 / 30% | estrutura 0–30% publicada (Parafuzo), não calibrada |
| Taxa fixa (M02) | R$15 / 30 / 50 | 7% a 25% de um preço de R$200 |
| Deslocamento por dia (R13) | 60 / 120 / 180 min | IC03 e relato de até 3h |
| CAC da cliente (K-CAC1) | R$20 / 80 / 250 | sem referência; o resultado será o CAC máximo |
| Serviços por cliente (K-RET1) | 1 / 4 / 20 | de avulso único a recorrente |
| Suporte por serviço, piloto (O03) | 10 / 25 / 60 min | sem medição |
| Suporte por serviço, madura (O04) | 3 / 8 / 20 min | sem medição |
| Exceções (O01 / O02) | 2–20% / R$0–150 | sem frequência validada |
| Tecnologia fixa (G10) | US$30 / 60 / 150 por mês | uma alternativa por função |
| Tokens por serviço (G04) | 50 / 150 / 600 mil | inclui conversas sem conversão |
| Mensagens faturáveis (G09) | 4 / 10 / 30 | sem telemetria |
| Câmbio / spread / IOF (G12 a G14) | 4,5–7,0 / 0–6% / 0–6,38% | campos separados, a verificar |
| Gestão delegável (P07) | 20 / 60 / 160 h por mês | substituição integral (item B) |
| Custo da hora de gestão (P06) | R$30 / 50 / 100 | ancorado no salário administrativo com encargos |
| Multiplicador CLT (P03) | 1,5 / 1,8 / 2,2 | a verificar |
| Alíquota (X02) | 6 / 11 / 17% | a verificar; base T-A ou T-B |
| Segurança (S01, S03, S04) | R$5–40 por profissional · 30–120 min · R$1,5 mil a 15 mil | sem cotação |

## 4. Lacunas remanescentes

43 itens em `resultados/registro_lacunas.csv`. Nenhum impede o Bloco 2. Os mais decisivos:
- remuneração efetiva e hora líquida comprometida;
- base tributária;
- retenção e CAC;
- horas humanas;
- preço final pago.

Ver `04-LACUNAS-DOMINANTES-E-CONTRAPONTOS.md`.

## 5. Mapa dos fluxos financeiros

A cadeia tem 18 fluxos (`docs/03-MAPA-FLUXOS-FINANCEIROS.md` e `resultados/mapa_fluxos.csv`):
1. cliente → conta de pagamento;
2. repasse, reembolsos e gorjeta à profissional;
3. receita da Marilene;
4. descontos, com financiador explícito;
5. custos variáveis;
6. contribuição;
7. aquisição;
8. fixos;
9. resultado;
10. caixa e capital de giro.

Há duas contas (caixa do piloto e economia delegável) e duas estruturas jurídicas possíveis com o mesmo caixa (T-A e T-B).

## 6. Metodologia matemática

Em `docs/02-METODOLOGIA-MATEMATICA.md`:
- ledger com conservação exata;
- regras de preço (percentual, fixa, preço fechado);
- custos por cobrança, por lote e por evento;
- hora trabalhada × comprometida;
- equilíbrio só com contribuição positiva;
- fronteiras por raiz linear verificada;
- CAC máximo suportável;
- delegabilidade pelos fixos de substituição;
- capital de giro;
- sensibilidade uma variável por vez e quatro cenários nomeados no Bloco 3.

## 7. Testes iniciais de consistência

- [F] **34 de 34 aprovados** (`resultados/testes_bloco1.txt`).
- Cobertura:
  - conservação e dupla contagem em 128 combinações de monetização, desconto, gorjeta, base tributária e gateway;
  - sinais e monotonicidade;
  - D05;
  - duas profissionais;
  - equilíbrio;
  - fronteiras;
  - extremos;
  - arredondamento;
  - inventário: hashes, contagens e classes preservadas.
- Um teste pegou um erro real e foi corrigido: uma origem citava um ID inexistente na base (A12).
- Outro mostrou uma não linearidade real (tributo ≥ 0), agora sinalizada pela função de fronteira.

## 8. Variáveis potencialmente dominantes

Triagem preliminar em ponto H, não resultado:
- **Por serviço:** retenção, CAC, taxa e preço, erro de dimensionamento sob preço fechado, minutos de suporte, repasse por hora, base tributária e exceções.
- **Por mês:** retenção, horas fixas de gestão delegável, CAC, manutenção e custo da hora de gestão.
- IA, mensagens e câmbio pesam pouco por serviço.

## 9. Contrapontos

Os nove contrapontos estão em `docs/04`. Os principais:
- (a) o preço de tela tem parte fixa por visita; a hora marginal ao cliente (R$12,50 a R$28,84) é menor que o repasse por hora em análise. Modelar visita + hora;
- (b) a taxa percentual não deve incidir sobre reembolsos;
- (c) medir retenção antes de investir em aquisição;
- (d) verificar a base tributária antes de discutir preço;
- (e) o deslocamento derruba a hora líquida comprometida (R$24,12 → R$15,44 no ponto ilustrativo);
- (f) o subdimensionamento inverte a contribuição;
- (g) a delegação pode exigir centenas de serviços por mês (ordem de grandeza H).

## 10. Endereço dos materiais publicados

Repositório privado `andrefmr/marilene-laboratorio`, branch `claude/ic04b-laboratorio`, pasta `04-investigacoes/IC04/IC04-B/`. O commit está registrado em `CONTINUIDADE.md`.

## 11. Estimativa atualizada para os blocos restantes

| Bloco | Trabalho | Sessões | Buscas |
|---|---|---|---|
| 2 (B01–B04) | 3 a 5 h | 1 a 2 | 10 a 20 (lista em `evidencias/`) |
| 3 (B05–B06) | 2 a 4 h | 1 | 0 a 5 |
| 4 (B07–B08, consolidado, pacote) | 2 a 4 h | 1 | 0 a 5 |
| **Total restante** | **7 a 13 h** | **2 a 4** | **até 30 de 40** |

- Custo externo: US$ 0.
- O Bloco 1 levou cerca de 15 min pelo relógio do contêiner; o tempo real é maior.
