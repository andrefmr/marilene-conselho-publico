# Marilene · IC04-B · Documento para avaliação independente do Conselho Estratégico

Versão do Bloco 4, 12/12/2026. Branch `claude/ic04b-laboratorio` do repositório privado `andrefmr/marilene-laboratorio`, pasta `04-investigacoes/IC04/IC04-B/`.

Este documento é **autossuficiente**: não depende de conversas anteriores. Cada número remete a um arquivo reproduzível.

Marcas: [F] fato documentado · [D] declaração de fonte · [I] inferência · [H] hipótese de simulação · [L] lacuna · [P] decisão do fundador.

> **Natureza de todo resultado: "sob hipóteses H; não comprovado".** Não há dados de operação real. Nada aqui é preço, remuneração, comissão, margem, modalidade, desconto, fórmula, fornecedor, estrutura de equipe ou investimento homologados. As conclusões do laboratório não são decisões; a decisão é do fundador.

## 1. O que foi perguntado

A Marilene quer intermediar serviços de diaristas em São Paulo capital, com uma IA no WhatsApp como principal interlocutora. O fundador pediu um laboratório para responder **em quais condições** o negócio pode ser, ao mesmo tempo:
- atrativo para as profissionais;
- competitivo e diferenciado para as clientes;
- economicamente sustentável;
- operacionalmente eficiente;
- progressivamente delegável, sem depender do trabalho cotidiano do fundador;

**onde não funciona**, e **quais evidências** são necessárias. Resultados desfavoráveis têm o mesmo peso que os favoráveis.

Cinco fundamentos aprovados pelo fundador orientam a análise (comando, §4): remuneração atrativa desde o início, sem promessa de volume; preço competitivo com diferenciação (posicionamento B), sem ser necessariamente o mais barato; eficiência sem encurtar serviços nem intensificar o trabalho; contribuição positiva quando viável, com déficits conscientes e limitados; investimento progressivo com critérios de parada.

## 2. Materiais e método

**Entradas** [F], com integridade conferida por SHA-256 (`04-investigacoes/MANIFESTO.sha256`):
- IC03 (dimensionamento de esforço) e sua complementação v1.1;
- IC04-A (pesquisa comercial em SP: 390 registros, ofertas de tela, custos, lacunas).

**Ressalvas herdadas da IC04-A** (comando, §5): A01 sem evidência representativa da remuneração real; A02 tarifas do WhatsApp; A03 custos de aquisição e qualificação desconhecidos; A04 pagamentos e tributação; A05 fontes decisivas; A06 segurança; A07 conversão, ocupação, recorrência e retenção desconhecidas. 88 das 91 imagens da IC04-A não foram inspecionadas individualmente.

**Método** (`docs/02`, `docs/06`):
- Python com biblioteca padrão, determinístico, em Decimal; **registro único de parâmetros** versionado (v4: 169 parâmetros), cada um com unidade, faixa, classe, origem, justificativa, contexto e limitação;
- motor financeiro que separa preço, repasse, reembolsos, receita da Marilene, descontos e quem os paga, custos variáveis, contribuição, fixos, resultado e caixa; a conservação do dinheiro é testada;
- **duas contas sempre separadas:** caixa do piloto (fundador não remunerado, tempo registrado como memória) e economia delegável (substituição integral do fundador, sem dupla contagem);
- tributação em dois cenários: T-A (sobre a receita própria) e T-B (sobre o valor cobrado). O split não define a base tributária;
- cenários nomeados (favorável, base, adverso), sensibilidade uma variável por vez, fronteiras não lineares (varredura + bisseção), coortes determinísticas, sem probabilidades;
- 10 buscas públicas gratuitas (de 40 autorizadas); custo externo US$ 0.

**Execução em quatro blocos com três pontos de controle independentes** (pareceres do ChatGPT aprovados pelo fundador), cada um seguido de complementação: 1 → 1.1 → 2 → 2.1 → 3 → 3.1 → 4. Os resultados de cada bloco ficaram preservados; as revisões estão no §8.

## 3. Profissionais e preço (B01, B02)

**Preço de tela** [I]: parte fixa por visita (R$55 a 170) mais hora marginal de R$12,50 a 28,84. O preço cresce pouco com a duração.

**Faixa de exploração B** [I], tirada de uma **amostra de conveniência, não representativa**, de ofertas regulares com a mesma duração e escopo **não** verificado como equivalente (mediana → maior oferta): 4h R$196,90–224,75 · 6h R$229–245,75 · 8h R$250–277,25. **B não é teto comercial.**

**Tensão estrutural** [I]: o serviço longo é melhor para a profissional (o deslocamento se dilui) e pior para a Marilene (o preço cresce ~R$13 por hora adicional na amostra). Com R$30/h e 2h de deslocamento, o líquido por **hora comprometida** é R$15,42 (4h), R$18,96 (6h) e R$21,11 (8h); a contribuição da Marilene é +R$23 (4h), −R$9 (6h) e −R$41 (8h).

**Preço necessário** [I] para entregar ao mesmo tempo R$20/h comprometida à profissional e +R$10 de contribuição: **R$226 (4h), R$267 (6h), R$308 (8h)**, 9% a 11% acima do maior preço regular da amostra em 6h e 8h. Se as clientes aceitariam é lacuna. **Não se recomenda excluir 6h e 8h** com base nessa amostra.

**Duas visitas de 4h no mesmo dia** favorecem as duas partes (+R$27,61 de contribuição no dia, R$19,76/h comprometida), mas passam de 10h comprometidas com deslocamentos realistas: esbarram em descanso, qualidade e autonomia. Dependem de eficiência geográfica não demonstrada e de escolha voluntária da profissional.

**Comparadores** sem igualar regimes: emprego doméstico R$13,73 por hora trabalhada (com direitos); CCT R$234 por dia (referência facultativa).

## 4. Monetização e custos (B03, B04)

- [I] Nenhuma regra de monetização com repasse por hora único cai dentro de B em todas as durações. A **estrutura de repasse** (visita + hora) e a **escada de preço por duração** pesam mais que o modo de cobrança.
- [I] Comissão sobre o total tributa e encarece reembolsos de transporte; comissão não é margem.
- [I] Em T-B, o tributo de 4h vai de R$1,80 para R$10,13: a base tributária muda o sinal em 6h e 8h.
- [H] Custo integral delegável com 300 serviços/mês: **R$73,73 por serviço contra R$72,06 de receita** no ponto de cálculo. Com 50/mês, quase 3 vezes a receita. O piloto só fecha no caixa porque o fundador não é pago.
- [I] IA e mensagens pesam pouco **no variável** com modelos baratos (R$1,70 por serviço), mas podem chegar a 24% da receita da Marilene com o modelo mais caro e tokens no máximo.

## 5. Economia unitária, fronteiras e escala (B05, B06)

| Cenário | Equilíbrio de caixa (fundador não remunerado, A0) | Com delegação | Com o fundador precificado |
|---|---|---|---|
| Favorável | 27 a 30 serviços/mês | A2 a partir de ~120/mês | positivo a partir de ~250/mês (A2) |
| Base | **111 a 130/mês** (conforme a classificação da entrevista; auditoria A2) | A2: ~1.100/mês | só perto de **2.000/mês** |
| Adverso | **nenhum** | nenhum | nenhum |

- [I] **Fronteiras de decisão no base** (`resultados/bloco4/b08_fronteiras_decisao.csv`): a contribuição após aquisição só fica positiva com **≥ 4,21 serviços por cliente** (base 4) e **CAC ≤ R$76** (base R$80). O ponto base está na fronteira: pequenas diferenças reais mudam o sinal.
- [I] **Variáveis dominantes**, por amplitude no caixa mensal em 300 serviços: retenção (R$22,8 mil), CAC (R$17,3 mil), repasse por hora (R$15,1 mil), **mix de durações (R$13,7 mil; incluído pela auditoria)**, erro de dimensionamento (R$11,4 mil), perdas por exceção (R$10,8 mil).
- [I] Delegação: com o tempo do fundador precificado, a melhor alternativa simulada passa de A0 (até ~100/mês) para A2 (tecnologia e atendimento por demanda) a partir de ~200/mês. A contratação em degraus nunca é a melhor. **A2 não está verificada:** não se sabe se existe atendimento "por demanda" ao custo suposto.

## 6. Investimento progressivo (B07)

Seis etapas (grade H, não plano): E0 preparação → E1 validação operacional (~20/mês) → E2 validação comercial (~60/mês) → E3 validação econômica (~130/mês) → E4 estabilização (~300/mês) → E5 crescimento (~1.000/mês). Componentes separados: investimento inicial, resultado de caixa, custo de evidência, subsídio opcional, capital de giro, reserva e trabalho não remunerado do fundador.

**Necessidade máxima de caixa acumulada** (R$ mil; ponto base de meses e, entre colchetes, variação com os meses mínimos e máximos) e trabalho não remunerado do fundador no base:

| Até a etapa | Meses | Favorável | Base | Adverso | Fundador (base) |
|---|---|---|---|---|---|
| I1 validação operacional | 5 | 14 [13–16] | 17 [15–19] | 24 [20–28] | R$29 mil |
| I2 validação comercial | 9 | 14 [13–16] | 24 [22–27] | 57 [46–74] | R$58 mil |
| I3 validação econômica | 15 | 14 [13–16] | 27 [25–29] | 141 [91–198] | R$107 mil |
| I4 estabilização | 21 | 14 [13–16] | 53 [51–73] | 361 [311–622] | R$131 mil |
| I5 crescimento | 33 | 14 [13–16] | 80 [80–100] | 1.659 [990–1.920] | R$192 mil |

Leituras [I]:
- Na validação, **o tempo do fundador é o maior investimento** (~100 a 160 h/mês). Com A0 em 300/mês, seriam ~238 h/mês, acima da capacidade H registrada (160).
- No adverso, o custo de **ignorar critérios de parada** cresce de R$24 mil para R$1,66 milhão. O investimento racional nesse cenário é o necessário para **descobrir cedo** e parar (I1–I2).
- A faixa em que a evidência compra mais informação por real é E1–E2: R$17 a 27 mil de caixa no base, mais R$29 a 58 mil de trabalho do fundador.
- Valor já investido não justifica continuar; cada etapa se decide pelo custo incremental e pela evidência.
- **Nenhum orçamento está aprovado.**

## 7. Validação e continuidade (B08)

**Ordem proposta das medições** (quatro critérios separados, sem nota composta; `resultados/bloco4/b08_medicoes.csv`):

1. **Antes do piloto** (sem recrutamento nem operação; barato): base tributária (M01), tarifas oficiais (M03), fronteiras jurídicas de jornada e relação com profissionais (M02).
2. **Com recrutamento:** CAC por canal (M11), líquido real e aceite das profissionais (M05), aceitação de preço (M12), disponibilidade de profissionais (M06).
3. **Com operação real:** mix de durações (M15), duração real × estimada (M07), exceções e qualidade (M08), horas humanas (M09), consumo de IA (M04), deslocamentos (M10), caixa da etapa (M14).
4. **Longitudinal:** retenção e frequência (M13). **É a variável de maior impacto, mas a última a concluir; a coleta deve começar na primeira cliente.**

**Três estados de evidência, nunca confundidos:** ausência (nenhuma conclusão; manter as faixas H), insuficiência (prolongar a observação sem ampliar o gasto), desfavorável com volume suficiente (fundamenta ajustar ou interromper). Volumes informativos propostos são H (30–100 clientes; 30–120 serviços; 5–20 profissionais; 3–12 meses), sem cálculo de poder estatístico, porque não há variância observada.

**Critérios por etapa** (continuar, ajustar, suspender, interromper): `docs/11`, §2.4. Exemplo, validação comercial: continuar se o CAC ficar abaixo da fronteira em ao menos um canal com conversão a preço que entrega o alvo; ajustar trocando canal ou escada de preço; suspender (prolongar sem gastar mais) se houver menos de EVD-NCLI clientes; interromper se o CAC ficar acima da fronteira em todos os canais **e** o preço necessário for rejeitado.

## 8. O que foi corrigido, substituído ou condicionado

Tabela completa em `docs/13` e `resultados/bloco4/consolidacao_conclusoes.csv` (18 linhas). Principais:
- **Substituída:** "a faixa B sustenta… / exige preço acima de B" → B não é limite; preço necessário por meta.
- **Corrigidas (erratas):** linearidade das fronteiras; caixa mensal com CAC amortizado; custo de FTE por função; líquido de 8h em dois dias (R$21,32 → R$16,38).
- **Condicionadas:** "IA pesa pouco" (até 24% da receita); "6h e 8h negativas" (dependem dos parâmetros); A2 como melhor delegação (não verificada); equilíbrio de 127/mês (111/mês com a entrevista como trabalho do fundador); ranking de dominantes (falta o mix).
- **Reforçada:** desconto de recorrência piora o caixa.

## 9. Auditoria

`docs/12` e `resultados/bloco4/auditoria_par8.csv`: 37 verificações automáticas (fórmulas, unidades, sinais, arredondamentos, consistência entre tabelas, dupla contagem, casos extremos, comportamentos esperados) e revisão metodológica. Nenhum erro inverte conclusões publicadas. Achados com efeito quantitativo:
- **A2:** a entrevista da profissional feita pelo fundador era contada como caixa nos blocos anteriores (conservador); muda o equilíbrio A0 base de 127 para 111/mês.
- **A5:** o mix de durações muda o sinal no base e não estava na sensibilidade; incluído no B08.

Testes: **178 de 178**, 0 pulados (`resultados/testes_bloco4.txt`). Execução determinística conferida; os 47 CSVs publicados dos Blocos 1 a 3.1 seguem intactos.

## 10. Contrapontos, hipóteses e lacunas para o Conselho

**Contrapontos que o laboratório faz a si mesmo:**
1. A amostra de preços é de conveniência; toda comparação com "o mercado" é posição relativa à amostra.
2. O ponto base está na fronteira; o sinal do base não informa por si.
3. Cenários favorável e adverso são cantos (vários extremos juntos), não cenários prováveis.
4. A sensibilidade uma por vez não capta interações (retenção × CAC).
5. As alternativas de delegação não foram verificadas na prática.
6. Escolhas de modelagem pequenas (A2, A5) movem o equilíbrio em 10% a 15%: ler os números como ordem de grandeza.
7. A IA no WhatsApp como interlocutora principal não foi testada; seu custo foi modelado, não sua aceitação.

**Hipóteses mais sensíveis** (todas H no registro): retenção K-RET1, CAC K-CAC1, repasse R19/R20, mix MIX4/6/8, erro T07, perdas O01/O02, horas humanas O03/O04, multiplicador da terceirização P13, horas do fundador P11.

**Lacunas abertas** (43 em `resultados/registro_lacunas.csv`; verificações sugeridas em `evidencias/lista-verificacao-chatgpt.md`): remuneração real (A01, K01–K03); conversão, retenção e ocupação (A07); base tributária e enquadramento (X01); split, transferências e antecipação (F13, F15, F17); verificação de identidade e antecedentes admissíveis (S02); validação jurídica das fronteiras de jornada; pendências da IC03 (P-13, P-15, pesada × extras, cálculo automático); 88 imagens da IC04-A.

## 11. Decisões pendentes do fundador [P] (nenhuma tomada)

1. Meta de atratividade (líquido por hora comprometida) a validar com profissionais; preço para 6h e 8h.
2. Estrutura de repasse e escada de preço por duração.
3. Política para duas visitas por dia e para serviços ≥ 8h.
4. Caminho de delegação e escala mínima aceitável.
5. Desconto de recorrência.
6. Base tributária, enquadramento e fornecedor de pagamentos (parecer profissional).
7. Pendências da IC03.
8. Se e até que etapa investir; teto de caixa por etapa; limite de horas do fundador por mês.
9. Subsídio de atratividade: usar ou não.
10. Ordem das medições, volumes informativos e critérios de continuidade.

## 12. Perguntas sugeridas ao Conselho

1. As fronteiras de retenção (≥ 4,21 serviços por cliente) e de CAC (≤ R$76) parecem alcançáveis para diaristas em SP? Que evidência externa existe?
2. O tempo do fundador (~100 a 160 h/mês por 9 a 15 meses) é viável? Há alternativa à validação com o fundador executando?
3. Faz sentido testar preço acima da amostra em 6h e 8h, ou concentrar o piloto em 4h (o mix muda o sinal)?
4. Os critérios de parada são objetivos o bastante para serem cumpridos quando o resultado for desfavorável?
5. Que riscos não foram modelados (reputação, segurança, dependência do WhatsApp, concorrência) mudariam a leitura?

## 13. Onde encontrar cada coisa

Índice dos 18 entregáveis: `docs/00-INDICE-ENTREGAVEIS.md`. Pacote de preservação com manifesto SHA-256: `pacote/`.
