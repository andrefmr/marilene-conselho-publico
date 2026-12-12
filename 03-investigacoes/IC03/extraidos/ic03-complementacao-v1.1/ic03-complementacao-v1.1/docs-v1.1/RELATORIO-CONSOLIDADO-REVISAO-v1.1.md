# IC03-v1.1 — Relatório consolidado para revisão independente

Este arquivo junta, sem alterações, os documentos 01 a 08 de `docs-v1.1/`. Os dados estão em `resultados-v1.1/`. Para reproduzir, veja o `LEIA.md` (seção v1.1). A v1.0 continua em `docs/` e `resultados/`.

Marcas: [F] fato · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador · H-LAB = hipótese do laboratório.


---

<!-- fonte: docs-v1.1/01-RELATORIO-EXECUTIVO-v1.1.md -->

## IC03 — Complementação final do laboratório de dimensionamento (v1.1)

Relatório executivo, 11/12/2026. Marcas: [F] fato · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

### 1. O que foi feito

- Laboratório revisado (configuração IC03-v1.1):
  - seis candidatos (Claude D, Instinct D, Claude E, GPT E, Instinct E, Instinct F);
  - V3 como controle;
  - os demais modelos arquivados com rastreabilidade (D02).
- A v1.0 está preservada e é reproduzida byte a byte.
- Correções indispensáveis (D01), sem fórmula nova:
  - ambientes de acordo com o texto do autor;
  - frequência harmonizada pelo coeficiente do autor;
  - regra do Instinct sem metragem;
  - validação de entradas;
  - métricas futuras;
  - fronteiras por hora inteira e faixa em três estados.
- Leitura integral dos seis pareceres do Conselho e confronto com D01–D07: 49 observações classificadas (doc 03).
  - Por classe: 11 contempladas, 10 corrigidas após a leitura, 21 documentadas e 8 fora do escopo. A observação 19 foi corrigida e também documentada, por isso está em duas classes.

### 2. Principais resultados

1. **[F] Harmonização muda a leitura do Claude.**
   - Na primeira visita (×1,2 do autor), o Claude E passa de 3 para 6 cenários acima de 8h.
   - O Claude D passa de 0 para 1.
2. **[F] Na convencional, as fronteiras quase não importam.**
   - No máximo 6 de 28 cenários passam de 8h, todos com 150 m² ou mais, ou casas.
   - A pesada concentra o efeito: até 23 de 28.
   - Lá, a dúvida sobre o multiplicador e sobre a composição com o ×1,2 (P-13) pesa tanto quanto mover 8h para 10h.
3. **[F] Metragem.**
   - Sem metragem, os híbridos se deslocam de 37 a 50 min em média, com máximo de 111 a 186 min em imóveis atípicos.
   - Para Claude E e GPT E não há regra do autor sem área: o resultado é AUSENTE ou uma estimativa interna rotulada.
   - Os modelos por ambientes não dependem de m.
   - [I] Errar um banheiro custa tanto quanto errar 15–30% da área.
4. **[F] Auditoria.**
   - 0 violações de monotonicidade e nenhum salto nos sete modelos.
   - O Instinct E/F viola a monotonicidade em quartos quando um parâmetro varia 20%. É fragilidade documentada, sem recalibração.
5. **[F] Arredondamento.**
   - O bloco de 30 min nunca muda a classe.
   - A hora inteira muda a classe em 8h30 e 9h30.
   - Margem implícita média: 11–16 min por serviço.
6. **[F] As 65 contagens de fronteira publicadas pelos conselheiros conferem com a v1.0.** Na v1.1 mudam só as casas X17/X18, pela correção de ambientes.

### 3. Critérios de encerramento (§10)

| Critério | Situação |
|---|---|
| Inconsistências relevantes dos candidatos corrigidas ou documentadas | Cumprido (docs 02 e 03) |
| Condições harmonizadas | Cumprido (doc 04) |
| Cinco fronteiras simuladas | Cumprido (doc 05) |
| Reprodutível | Cumprido: dois comandos, testes com 0 falhas, manifesto SHA-256 |
| Premissas da IC04 organizadas | Cumprido (doc 07; P-01 a P-16) |
| Limitações explícitas | Cumprido. Nenhuma validação empírica foi exigida ou feita |

### 4. Limitações principais

- [L] Nenhum dado real: os resultados descrevem fórmulas, não tempo de trabalho.
- [I] Os candidatos são correlacionados (o INS02-E é algebricamente um híbrido linear) e podem estar todos na ponta baixa.
- [L] Pesada e pré-mudança: o Instinct não define; o Claude tem composição pendente.
- [L] Duas profissionais, deslocamento e composições de demanda são hipóteses do laboratório.
- [L] Validação jurídica das fronteiras pendente.

### 5. Decisões que dependem do fundador [P]

1. Composição pesada × avulsa do Claude (P-13).
2. Premissa de produto: escopo integral ou janela priorizada (P-15).
3. Matriz de escopo pesada × extras.
4. Encomenda de validação jurídica antes de qualquer mudança de fronteira.
5. Domínio do cálculo automático (avisos já existem no validador).
6. Quando iniciar a IC04.

### 6. Não realizado, por restrição

- Nenhuma alteração em produção, n8n, bancos, regras comerciais, fluxos, preços ou arquitetura.
- Nenhum commit, push, contato ou despesa.
- IC04 não iniciada.
- Custo: US$ 0.

---

<!-- fonte: docs-v1.1/02-RELATORIO-INCONSISTENCIAS-E-CORRECOES.md -->

## IC03-v1.1 — Inconsistências encontradas e correções

Marcas: [F] fato verificado · [I] inferência · [H] hipótese · [L] lacuna.

### Regras desta revisão

- A v1.0 está preservada: `config/modelos-v1.json`, `resultados/`, `auditoria/` e `docs/`.
- `executar.py` com a configuração v1.0 reproduz os 12 arquivos de `resultados/` byte a byte; isso é testado.
- Nenhuma mudança silenciosa: todo comportamento novo é ligado por campo explícito em `config/modelos-v1.1.json` e aparece nas sinalizações de cada linha.
- Nenhum coeficiente foi recalibrado nem atribuído a um autor.
- "Defeito demonstrado" significa reproduzido pelo laboratório. "Hipotético" significa possível, mas não observado com os parâmetros do autor.

### A. Defeitos demonstrados, corrigidos na v1.1

| # | Inconsistência | Evidência | Correção |
|---|---|---|---|
| A1 | Os módulos de sala, cozinha e área de serviço eram multiplicados pela contagem do cenário. Nenhum autor definiu isso, e o documento da matriz afirmava o contrário. | [F] X17/X18 com 2 salas: +35 min; X11 sem área de serviço: −20 min | Claude D: constante do autor (premissa 1/1/1), com sinal `fora_da_premissa`. Instinct: o bloco ausente é retirado (regra do autor) e o ambiente adicional é sinalizado sem atribuir minutos. A variante que conta os ambientes fica como sensibilidade H-LAB. |
| A2 | Claude em base recorrente e Instinct em base avulsa eram comparados como se fossem a mesma condição. | [F] Contagens acima de 8h mudam (CLA02-E 3 → 6) | Harmonização com o ×1,2 do próprio autor. As frequências são mostradas em colunas separadas. GPT e Instinct não variam com a frequência (regra do autor); a V3 tem valor único. |
| A3 | Instinct sem metragem dava AUSENTE, mas o autor define m = R. | [F] | `sem_area_regra: m_igual_R`, com sinal; faixa ±60 do autor. |
| A4 | Frequência sem regra virava variação zero. | [F] (sensibilidade v1.0) | Status `frequencia_indefinida`, ou regra explícita do autor. |
| A5 | Não havia validação de entradas: valores negativos, fracionários, texto e NaN eram aceitos. | [F] | `validar_cenario`: recusa (`entrada_invalida`) ou aviso. |
| A6 | Métricas futuras: escopo não confirmado contado como completo; cobertura de faixa com um só limite; extensão e término em branco = 0; erro de 8h sem direção; faltavam P90 e disponibilidade. | [F] leitura do código | `metricas.py` corrigido (ver confronto, item 12). |
| A7 | Fronteiras só em bruto e bloco de 30; a hora inteira muda a classe em 8h30 e 9h30. | [F] 490 min → bloco 8h30, hora 9h | Classe por hora inteira em todas as fronteiras. |
| A8 | Classificação de fronteira sem tolerância numérica (o bloco de 30 tinha). | [F] código; sem efeito na matriz | Tolerância de 1e-9 na v1.1. A função da v1.0 fica intacta. |

### B. Fragilidades hipotéticas ou demonstradas por sensibilidade (documentadas, sem mudança de fórmula)

| # | Item | Evidência |
|---|---|---|
| B1 | Monotonicidade do Instinct E/F depende de 25 ≥ 1,2 × 20 (margem de 1 min por quarto). | [F] Com os parâmetros do autor, 0 violações. Com ±20%: violações em Q de até −4,0 min; na combinação adversa, −14,6 (`auditoria_monotonicidade_sob_variacao.csv`). Claude, GPT e INS02-D: nenhuma. |
| B2 | Estúdio no Instinct: R usa 1 quarto (convenção do laboratório). | [F] Com R literal de 25 m², X11 fica +24 min; o bloco não muda (piso de 3h). |
| B3 | Composição pesada × avulsa do Claude (1,75 × 1,2 = 2,1). | [F] CLA02-E acima de 8h: 19 (sem ×1,2) contra 23 (com). Faixa do autor 1,5–2,0: 13 a 22 em base recorrente. Pendência P-13. |
| B4 | Margem implícita do arredondamento. | [F] 11 a 16 min no bloco de 30; 25 a 33 min na hora inteira (`margem_arredondamento.csv`). |
| B5 | INS02-E é algebricamente um híbrido linear: 90 + 1,2m + 1·Q + 40B + 20L, quando m > 20Q − 25. | [F] Confere. Os candidatos são correlacionados. |
| B6 | Piso de 3h decide o resultado em imóveis pequenos. | [F] Até 3 de 28 cenários por modelo. O piso é regra comercial, não esforço. |

### C. Erros de documentação da v1.0 (preservados; corrigidos aqui por errata)

| # | Documento da v1.0 | Texto | Errata |
|---|---|---|---|
| C1 | `MATRIZ-EXPERIMENTAL.md` §2 | "nenhum modelo dos pareceres usa essas variáveis" (salas etc.) | Falso na v1.0: 8 modelos multiplicavam os módulos pela contagem (A1). |
| C2 | `MATRIZ-EXPERIMENTAL.md` | casas de 2 pavimentos: "os resultados são limite inferior" | Leia "não modelado". Escada e 2º pavimento não entram em nenhum modelo; não há base para afirmar o sentido do erro. |
| C3 | `ANALISE-INFORMACAO-INCOMPLETA.md` | C2c "entre 0,7× e 1,4× do real; resultado no ponto médio" | O código usa a área **típica** histórica e devolve a média das estimativas em 0,7× e 1,4× (≈ 1,05× a área típica nos lineares). Não usa a área real. |
| C4 | idem | C4 por porte | O porte foi derivado da área verdadeira, o que é otimista: supõe que a cliente classifica o porte sem erro. |
| C5 | `COMPARACAO-MERCADO.md` | "A V3 se afasta de todas as referências a partir de 65 m²" | Falso pela própria tabela: a V3 fica perto da Maria Brasileira em 65 e 90 m² (≈ 1,03). |
| C6 | `RELATORIO-EXECUTIVO.md` / `RELATORIO-CONSOLIDADO-CONSELHO.md` / `ANALISE-FRONTEIRA-8H.md` | "4 a 8" e "4 a 9" para o mesmo número | Use `fronteiras_resumo.csv` da v1.1 (faixa em três estados). |
| C7 | `ANALISE-FRONTEIRA-8H.md` | "o arredondamento nunca muda o encaminhamento" | Vale só porque 480 é múltiplo de 30 e de 60. Com hora inteira, 8h30 e 9h30 mudam (A7). |
| C8 | `ANALISE-INFORMACAO-INCOMPLETA.md` | "não saber a metragem desloca 25 a 45 min" | Resultado da matriz sintética, não do mundo. É coeficiente × distância à área de conversão. |
| C9 | catálogo × relatório | H2 na família D no catálogo e na família H no relatório | Modelo arquivado; inconsistência registrada. |
| C10 | `AUDITORIA-PARECERES.md` | 4 das 6 "divergências de afirmações" são julgamentos fixados no código, não recálculos | Registrado. A divergência da Perplexity ("de 4 a 7 perfis") é provavelmente leitura errada do laboratório. |

### D. Itens sem correção possível nesta etapa (pendências)

- Validade empírica de qualquer coeficiente: nenhuma medição real.
- Pesada e pré-mudança do Instinct: o autor não definiu (AUSENTE).
- Sobrecarga de duas profissionais e deslocamento real: H-LAB.
- Área típica de 4 quartos (105 contra 150 m²): sem fonte.
- Matriz de escopo pesada × extras: decisão de produto.
- Validação jurídica das fronteiras (LC 150/2015, EC 141/2026 e outras): pendente.
- Duas células do PPX02-E (modelo arquivado) não reproduzidas por um conselheiro.

### E. Situação dos testes

- [F] `tests/test_v11.py`: 46 verificações, `FALHAS: 0`. Inclui âncoras dos textos originais, propriedades, domínio, métricas fictícias, reprodutibilidade da v1.1 e da v1.0, e um meta-teste de falha (código de saída 1).
- [F] `tests/test_lab.py` (v1.0): 15 verificações, `FALHAS: 0`.
- Nenhum teste falhou na versão entregue.
- Durante o trabalho, um teste falhou de forma legítima: a âncora do kitnet estava errada no teste (120). O valor correto é 140 = 15 + 35 + 50 + 40. Corrigi a âncora do teste, não o motor.

---

<!-- fonte: docs-v1.1/03-CONFRONTO-PARECERES-CONSELHO.md -->

## IC03-v1.1 — Confronto entre os seis pareceres do Conselho e a complementação

Marcas: [F] fato verificado no laboratório · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

### 1. Acesso e regra de precedência

- [F] Li na íntegra os seis pareceres do arquivo consolidado (3.202 linhas):

  | Parecer | Linhas |
  |---|---|
  | Grok | 8–258 |
  | Perplexity | 259–552 |
  | Gemini | 553–755 |
  | Instinct | 756–1506 |
  | GPT Anônimo | 1507–2787 |
  | Claude Anônimo | 2788–3202 |

  - A leitura foi feita numa cópia isolada, sem os links.
  - SHA-256 do arquivo recebido: `a0ead889e71e76f3004577d40dd102e8898be2a0f0582269ff0db2fe9ff57cbf`.
  - O arquivo **não** está no pacote: ele contém links externos e não é produto do laboratório.
- [P] As deliberações D01–D07 prevalecem. Os pareceres são evidência e contraponto, não autorização nova.
- O que segue classifica só as observações **técnicas relevantes**. Opiniões gerais e repetições foram agrupadas.

### 2. Classificação

Legenda das classes:

- **1 Contemplada:** já tratada na complementação antes da leitura.
- **2 Corrigida:** corrigida depois da leitura dos pareceres.
- **3 Documentada:** registrada como limitação ou pendência.
- **4 Fora do escopo:** fora do escopo aprovado.

| # | Observação (conselheiros) | Classe | Tratamento / justificativa |
|---|---|---|---|
| 1 | O motor multiplica sala, cozinha e área de serviço pela contagem do cenário, ao contrário do que diz a documentação. Afeta X11, X17 e X18 (Gemini, Instinct, Claude Anônimo) | 1 | Na v1.1 a regra segue o autor: `premissa_fixa` (Claude D) e `retira_ausente` (Instinct). A variante que conta os ambientes fica como sensibilidade H-LAB em `ambientes_fora_da_premissa.csv`. INS02-E acima de 8h passa de 3 para 2 cenários (X17), como o Claude Anônimo previu. |
| 2 | Bases de condição não harmonizadas: Claude em base recorrente, Instinct em base avulsa (GPT Anônimo, Instinct, Claude Anônimo) | 1 | Harmonização com o coeficiente do próprio autor (×1,2 do Claude). GPT e Instinct não variam com a frequência. A V3 tem valor único. Resultado: CLA02-E acima de 8h passa de 3 para 6 e CLA02-D de 0 para 1, o que confere com os pareceres. |
| 3 | Regra do Instinct sem metragem (m = R, faixa ±60) não implementada (Instinct) | 1 | Implementada (`sem_area_regra`), com sinalização. |
| 4 | Frequência indefinida aparecia como variação zero em vez de AUSENTE (Claude Anônimo) | 1 | Na v1.1 o status é `frequencia_indefinida` ou há regra explícita do autor. O arquivo da v1.0 fica preservado. |
| 5 | Falta validação de entradas e domínio (Instinct, GPT Anônimo) | 1 | `validar_cenario`: recusa valores inválidos e avisa nos casos atípicos. Saída em `auditoria_validacao_entradas.csv`. |
| 6 | Faltam testes de propriedade, como monotonicidade e continuidade (Instinct, Claude Anônimo) | 1 | Auditoria automática nos 7 modelos e em testes: 0 violações e nenhum salto contínuo. |
| 7 | Um teste falho deve ser inequívoco (Instinct) | 1 | Meta-teste: a falha simulada imprime "FALHA" e o processo termina com código 1. |
| 8 | Escopo não confirmado era tratado como completo nas métricas (Instinct) | 1 | Registros insuficientes ficam separados. |
| 9 | Separar 2 profissionais no mesmo dia de 1 profissional em 2 dias, sem supor metade (GPT Anônimo, Claude Anônimo, Grok) | 1 | `duas_profissionais_e_dois_dias.csv`, com sobrecarga de 0, 10 ou 25% e +15 ou +30 min por visita (H-LAB). |
| 10 | Combinações diárias 4+4 … 5+5 e tempo total comprometido (Claude Anônimo, GPT Anônimo) | 1 | `combinacoes_diarias.csv`, com deslocamento, pausa e trajeto como H-LAB. |
| 11 | Faltam pesos de demanda: "3 de 28" não é taxa (Claude Anônimo, GPT Anônimo) | 1 | Três composições hipotéticas (H-MIX-A/B/C), rotuladas como não-demanda. |
| 12 | Métricas: cobertura de faixa com só um limite; extensão e término em branco contados como zero; erro de 8h sem direção; faltam P90 e disponibilidade; incompletos usados só como exclusão (Instinct, GPT Anônimo, Claude Anônimo) | 2 | `metricas.py` corrigido: cobertura exige os dois limites; denominador só com campo informado; sub- e superdimensionamento separados; P90; % calculável; incompletos com real ≥ estimado contam como subestimação certa. Seis testes fictícios novos. |
| 13 | A invariância ao arredondamento não vale para hora inteira com 8h30 ou 9h30 (Claude Anônimo, Instinct) | 2 | Classificação por hora inteira acrescentada. [F] Com bloco de 30 min nada muda em nenhuma modalidade. Com hora inteira, mudam só 8h30 e 9h30, nunca 8h, 9h ou 10h. Na convencional: V3 3 casos em 8h30 e 1 em 9h30; GPT02-E e INS02-E 1 em 8h30; CLA02-E 1 a 2. Na pesada há até 4 casos por modelo (CLA02-D/E, GPT02-E). |
| 14 | A faixa deve ser lida em três estados em relação à fronteira, e não só como "cruza" (GPT Anônimo, Instinct) | 2 | `faixa_autor_<L>`: inteiramente abaixo, cruza ou inteiramente acima. Em 8h, convencional avulsa: CLA02-E 18/6/4; GPT02-E 22/6/0; INS02-E 25/2/1. |
| 15 | O Instinct só é monótono por margem pequena (25 contra 24); com +20% na inclinação, ΔQ = −3,8 (Instinct, Claude Anônimo) | 2 | Nova auditoria `auditoria_monotonicidade_sob_variacao.csv`. [F] INS02-E e INS02-F violam em Q com Q×0,8 (−4,0), inclinação×1,2 (−3,8) ou Rq×1,2 (−3,8); na combinação adversa, −14,6. Claude, GPT e INS02-D: 0. **Fragilidade demonstrada sob variação, não defeito nos parâmetros do autor.** Nada foi recalibrado. |
| 16 | Estúdio no Instinct: o quarto zero vira 1 em R sem regra do autor (Claude Anônimo) | 2 | Sinal `estudio:R_com_1_quarto_convencao_lab` e sensibilidade com R literal de 25 m²: X11 +24 min, bloco igual (180, pelo piso). |
| 17 | Faltam testes de domínio: 0 banheiro, 5 quartos, ambientes omitidos, cortes ±ε (Instinct, GPT Anônimo) | 2 | 12 testes novos em `test_v11.py` (46 verificações, 0 falhas). |
| 18 | `encaminhamento_historico` não tem tolerância numérica (Claude Anônimo) | 2 | A classificação da v1.1 usa tolerância de 1e-9. A função da v1.0 ficou intacta para preservar a reprodução byte a byte (sem efeito na matriz atual). |
| 19 | Pesada × avulsa: o motor aplica 1,75 × 1,2 = 2,1 sem regra do autor; 1,4 contra 1,75 vale tanto quanto mover a fronteira de 8h para 10h (Claude Anônimo, GPT Anônimo) | 2 + 3 | Sensibilidade na faixa do próprio autor (1,5 / 1,75 / 2,0), com e sem o ×1,2 (`sensibilidade_pesada_claude*.csv`). [F] CLA02-E acima de 8h: 19 sem e 23 com o ×1,2. A composição fica **pendente** (P-13). Nenhum coeficiente foi atribuído ao autor. |
| 20 | O arredondamento para cima embute margem média de cerca de 15 min (Claude Anônimo) | 2 | `margem_arredondamento.csv`: [F] 11 a 16 min no bloco de 30 e 25 a 33 min na hora inteira, fora dos casos em que o piso de 3h decide. Registrado como P-14. |
| 21 | Conferir as contagens de fronteira dos conselheiros por script (Claude Anônimo, GPT Anônimo) | 2 | `conferencia_contagens_conselho.csv`: [F] as 65 contagens publicadas conferem com a v1.0. Na v1.1 mudam só X17/X18, pelo item 1. |
| 22 | A descrição de C2c ("ponto médio entre 0,7× e 1,4× do real") não corresponde ao código (GPT Anônimo, Instinct) | 3 | [F] O código usa a área **típica** histórica, não a real, e devolve a média das estimativas em 0,7× e 1,4×, o que equivale a cerca de 1,05× a área típica nos lineares. Erro de documentação da v1.0, preservado. A v1.1 usa estados de metragem explícitos (§ metragem). |
| 23 | C4 (porte) é derivado da área verdadeira, o que é otimista (GPT Anônimo) | 3 | [F] Confirmado (`porte_verdadeiro`). Na v1.1 o porte é H-LAB independente da área real (0,8/1,0/1,3 × referência). |
| 24 | "Limite inferior" para casas de 2 pavimentos não se justifica (Claude Anônimo, Instinct) | 3 | Correção de redação: "não modelado". A escada não entra em nenhum modelo; a 2ª sala não é atribuída ao autor. |
| 25 | "A V3 se afasta de todas as referências a partir de 65 m²" é falso (Claude Anônimo) | 3 | [F] Erro do relatório da v1.0: a V3 fica perto da Maria Brasileira em 65 e 90 m² (razão ≈ 1,03). A V3 continua controle, sem presunção de validade nem de invalidez (D02). |
| 26 | "4 a 8" e "4 a 9" usados para o mesmo número; H2 na família D no catálogo e na família H no relatório (Claude Anônimo) | 3 | Inconsistências de redação da v1.0, registradas. Na v1.1 as contagens vêm de `fronteiras_resumo.csv`. |
| 27 | Reprodutibilidade byte a byte prova determinismo, não correção (Claude Anônimo, GPT Anônimo) | 3 | Concordo. A correção é sustentada pelas âncoras dos textos, testes de propriedade e conferência das contagens. A validade empírica continua **não testada**. |
| 28 | INS02-E é algebricamente um híbrido linear (90 + 1,2m + 1·Q + 40B + 20L); D, E e F formam um contínuo (Claude Anônimo) | 3 | [F] Confere. Registrado como limitação de diversidade dos candidatos. **D02 mantém os seis.** Para a IC04, leitura recomendada como faixa (menor, intermediário, maior). |
| 29 | Todos os candidatos estão ancorados na ponta baixa; subestimação de 30 a 50% não descartada (Claude Anônimo, Perplexity) | 3 | Limitação central: nenhum dado real. A IC04 deve usar o cenário de esforço maior e a V3 como controle pessimista (`ic04/cenarios_esforco.csv`). |
| 30 | A duração observada fica ancorada no bloco vendido e na remuneração (Claude Anônimo, GPT Anônimo) | 3 | Coerente com D05: remuneração integral no término antecipado. Registrado como condição de validade do aprendizado (P-16). |
| 31 | X19–X21 foram escolhidos por estarem perto de 8h, o que infla as contagens (Claude Anônimo) | 3 | Limitação dos cenários; as contagens não são taxas. |
| 32 | Elasticidade de ±20% não toca tabelas de área, faixas e multiplicadores (Claude Anônimo) | 3 | Em parte coberto pelo item 15 e pela sensibilidade de pesada. A dispersão entre candidatos é a melhor medida e está em `cenarios_esforco`. O restante é limitação. |
| 33 | A área típica de 4 quartos vai de 105 a 150 m², sem fonte (Claude Anônimo, Gemini) | 3 | Lacuna. As duas convenções são usadas como estados distintos e rotulados. |
| 34 | Loft e imóveis atípicos são pontos cegos do modelo D (Claude Anônimo, Grok) | 3 | Documentado. O modelo D tem contribuição da área igual a 0 por construção (`metragem_contribuicao_instinct.csv`). |
| 35 | Extras somados à pesada e sobreposições sem matriz de escopo (vários) | 3 | `sobreposicoes_condicoes.csv` sinaliza os casos. A matriz de escopo é decisão de produto e fica pendente. |
| 36 | Viés de seleção ao excluir serviços incompletos (Instinct, GPT Anônimo) | 3 | Mitigado pelo item 12 (incompletos como limite inferior); fica como limitação. |
| 37 | Duas profissionais: a duração depende da maior carga individual; a sobrecarga é desconhecida (GPT Anônimo, Claude Anônimo) | 3 | Hipóteses de 0, 10 e 25%. Sem dado real. |
| 38 | Legislação: LC 150/2015, EC 141/2026, eSocial, Tema 1.291 e NR-17 (Claude Anônimo, GPT Anônimo, Perplexity, Grok) | 3 | Validação jurídica pendente. Nada aqui é parecer jurídico; nenhuma fronteira foi homologada (D04). |
| 39 | Duas células do PPX02-E não reproduzidas à mão (Claude Anônimo) | 3 | Modelo arquivado; pendência sem efeito sobre os candidatos. |
| 40 | Grok G "8h+" registrado como 8h; Perplexity B/C ×1,5 por analogia (Gemini, Instinct) | 3 | Modelos arquivados (D02), com a observação mantida na rastreabilidade. |
| 41 | O arquivo original da IC02 contém links temporários com token (Claude Anônimo) | 3 | Não alterei o original (regra). No pacote não há links autenticados (varredura de formato). |
| 42 | Reduzir a um candidato por família / preferir o GPT02-E (Perplexity, Gemini, Claude Anônimo) | 4 | **D02 prevalece:** seis candidatos e V3 como controle. A equivalência do item 28 fica documentada. |
| 43 | Novas famílias, fator de escala global e histórico do próprio imóvel como modelo (Claude Anônimo, Grok) | 4 | D01/D06: sem famílias novas. O fator de escala é método de calibração futura com dados reais (§8 do comando); fica registrado. |
| 44 | Política de fronteira: faixa de confirmação de 8h a 9h, 9h–10h caso a caso, pesada em 2 dias (Claude Anônimo, GPT Anônimo, Instinct) | 4 | D04: nada homologado; 8h continua referência provisória. As propostas entram só como cenários analíticos. |
| 45 | Desenho de coleta, tamanho de amostra, validação cruzada, gatilhos de segurança (Claude Anônimo, GPT Anônimo, Instinct) | 4 | D05: nenhuma coleta implementada agora. §8 entrega só a informação mínima conceitual. |
| 46 | Tabela B (R$ 220 contra R$ 200), preço por hora e remuneração (Claude Anônimo, GPT Anônimo) | 4 | Preço, remuneração e margem são IC04 e decisão do fundador (D07). |
| 47 | Pesquisa de deslocamento regional e distribuição real da demanda (Perplexity, Grok) | 4 | D06: sem pesquisa ampla nova. Deslocamento e composições ficam como H-LAB. |
| 48 | Corrigir H1/H2 ou definir multiplicadores de pesada para o Instinct (Instinct, Gemini) | 4 | Modelos arquivados; atribuir coeficiente ao Instinct é proibido (§3). Pesada do Instinct permanece AUSENTE. |
| 49 | Declarar o domínio do cálculo automático (≤ 4 quartos, ~200 m², 1 pavimento) e a premissa de produto (escopo integral ou janela priorizada) (Claude Anônimo, GPT Anônimo) | 4 | Decisões de produto do fundador. Registradas como P-15 e pendências; os avisos de domínio já existem no validador. |

### 3. Divergências técnicas relevantes, com justificativa

1. **Número de candidatos.**
   - Três conselheiros sugerem reduzir os candidatos.
   - Mantive seis por D02.
   - A equivalência algébrica INS02-E ≈ híbrido linear é real [F]. Não a trato como defeito: seis candidatos correlacionados ainda delimitam uma faixa útil para a IC04 [I].
2. **"Defeito" de monotonicidade do Instinct.**
   - [F] Nos parâmetros do autor, 0 violações.
   - [F] Sob ±20% há violações.
   - Classifico como **fragilidade hipotética demonstrada por sensibilidade**, não defeito demonstrado no modelo publicado. Não houve modificação silenciosa nem recalibração.
3. **Composição pesada × avulsa.**
   - O motor mantém a composição multiplicativa porque cada fator é do autor.
   - A sensibilidade sem o ×1,2 fica ao lado, com a mesma visibilidade.
   - A escolha é decisão pendente (P-13), não do laboratório.
4. **Metragem.**
   - Grok e Claude Anônimo propõem a área só como correção residual sobre a base por ambientes, com zero quando ausente.
   - Isso coincide com D03 e com a regra m = R do Instinct.
   - Para Claude E e GPT E não há regra do autor sem área: o resultado continua AUSENTE, e a estimativa interna aparece só como estado rotulado.
5. **"Subestimação de 30–50%".** É risco não descartado, não fato. Nada foi recalibrado pela economia (§4, D07).

### 4. Impacto no prazo e no custo

- [F] Custo: US$ 0. Nenhuma API, contratação ou contato.
- [I] Prazo: a leitura e as correções acrescentaram entre 1h30 e 2h30 de trabalho. O tempo real é maior que o relógio do contêiner.

---

<!-- fonte: docs-v1.1/04-HARMONIZACAO-E-METRAGEM.md -->

## IC03-v1.1 — Harmonização de condições e metragem (§3 e §5)

Marcas: [F] fato · [I] inferência · [H] hipótese · [L] lacuna · H-LAB = hipótese do laboratório, não do autor.

### 1. Harmonização (§3)

Arquivos:

- `harmonizacao_original_vs_harmonizado.csv`: 196 linhas. Valor original e harmonizado aparecem lado a lado.
- `regras_condicao_por_modelo.csv`: regras por modelo.
- `sobreposicoes_condicoes.csv`: 42 combinações, cada uma com avisos.

| Modelo | Frequência (regra do autor) | Pesada | Pré-mudança | Condição |
|---|---|---|---|---|
| HIST-V3 (controle) | valor único histórico | coef. 7,5 min/m² | 7,5 min/m² | — |
| CLA02-D / CLA02-E | recorrente ×1,0; avulsa / 1ª visita / >30 dias ×1,2 | ×1,75 (faixa do autor 1,5–2,0), já inclui geladeira, armários e janelas | = pesada | dentro do ×1,2 (o autor mistura frequência e condição) |
| GPT02-E | não é multiplicador automático (§5.1 do autor) | multiplicadores por componente | por componente (imóvel vazio) | leve 0,9 / acumulada 1,25; não somar a desconto de frequência |
| INS02-D/E/F | semanal = avulsa (base avulsa) | **AUSENTE** (o autor não define multiplicador validado) | AUSENTE (T + escopo novo − tarefas dispensadas) | s = 1,25 só na parte variável; condição OU aprofundamento, nunca os dois |

#### Sobreposições identificadas

1. **Claude:** o ×1,2 cobre ao mesmo tempo avulsa, primeira visita e mais de 30 dias sem faxina. Não existe fator de condição separado.
2. **Claude:** geladeira, armários e janelas já estão na pesada; não devem ser somados como extra.
3. **Claude, pesada × avulsa:** o motor aplica 1,75 × 1,2 = 2,1, e o texto não diz se a pesada parte da base recorrente.
   - Sensibilidade em `sensibilidade_pesada_claude_resumo.csv`.
   - Pendência P-13.
4. **GPT:** não aplicar desconto de frequência e ajuste de condição ao mesmo tempo (alerta do autor).
5. **V3:** área (5 min/m²) somada a +45 por banheiro extra. Possível dupla contagem da área sanitária.
6. **Varanda:** já entra na metragem informada, salvo se for lavada ou estiver fora do m².

**Sensibilidade da pesada do Claude** (cenários acima de 8h, de 28):

| Fator | CLA02-D | CLA02-E |
|---|---|---|
| 1,5 | 8 | 13 |
| 1,75 sem ×1,2 | 16 | 19 |
| 1,75 com ×1,2 (motor atual) | 22 | 23 |
| 2,0 | 18 | 22 |

[I] A dúvida sobre a composição pesa tanto quanto a faixa do multiplicador.

### 2. Metragem (§5, D03)

Princípio aplicado (D03): a metragem **nunca** é obrigatória. Cada estado de informação é rotulado e nenhuma estimativa aparece como fato declarado.

Arquivos:

- `metragem_estados.csv`: 1.680 linhas.
- `metragem_resumo.csv`.
- `metragem_contribuicao_instinct.csv`.

| Estado | Como é tratado |
|---|---|
| declarada | m do cenário |
| aproximada ±15% / ±30% | H-LAB: erro da cliente |
| ausente | regra do autor quando existe (Instinct: m = R); senão **AUSENTE** (Claude E, GPT E) |
| estimativa interna | conversão histórica 30/45/60/90/150 (Claude §7 propõe); rotulada "estimativa interna, não declarada" |
| porte compacto / típico / amplo | H-LAB: 0,8 / 1,0 / 1,3 × referência, independente da área real (corrige o otimismo do C4 da v1.0) |

**Diferença absoluta em relação à metragem declarada** (média / máximo, minutos; 28 cenários):

| Modelo | ±15% | −30% | ausente | estimativa interna |
|---|---|---|---|---|
| CLA02-D / INS02-D (só ambientes) | 0 | 0 | 0 | 0 (por construção, não é precisão) |
| INS02-E | 19,6 / 46,8 | 39,1 / 93,6 | 48,8 / 186 (regra m = R) | 41,9 / 132 |
| INS02-F | 12,7 / 23,4 | 29,2 / 46,8 | 36,6 / 111 (regra m = R) | 30,7 / 75 |
| CLA02-E | 23,5 / 56,2 | 46,9 / 112,3 | AUSENTE | 50,3 / 158,4 |
| GPT02-E | 17,9 / 42,9 | 35,9 / 85,8 | AUSENTE | 38,4 / 121 |

#### Leitura

- [F] A contribuição incremental de m sobre a mesma base de ambientes é medida por INS02-E/F − INS02-D. Ela é zero em m = R e cresce com a distância à área de referência.
- [F] O efeito de não ter m é igual a coeficiente × |m − área de referência|. Na matriz, os maiores efeitos estão em imóveis grandes ou atípicos.
- [F] Mudança de classe em 8h: 0 a 3 cenários de 28 por estado.
- [I] Essas diferenças **não são erros reais**: medem divergência entre estados de informação dentro de fórmulas não validadas.
- [I] Errar um banheiro (35–45 min) custa tanto quanto errar 15–30% da área nos híbridos.
- [L] A área de referência de 4 quartos varia de 105 m² (Instinct) a 150 m² (histórica), sem fonte.

#### Ambientes fora da premissa (casas, kitnet sem área de serviço)

`ambientes_fora_da_premissa.csv` mostra, lado a lado, o valor literal do autor e a variante H-LAB que conta cada ambiente. Nenhum minuto de ambiente adicional é atribuído ao autor.

---

<!-- fonte: docs-v1.1/05-FRONTEIRAS.md -->

## IC03-v1.1 — As cinco fronteiras de duração (§6, D04)

Marcas: [F] fato · [I] inferência · [H] hipótese · H-LAB = hipótese do laboratório.

8h continua a referência provisória (D04). 8h30, 9h, 9h30 e 10h são **analíticas**: nenhuma foi homologada.

### 1. Quatro grandezas, separadas

| Grandeza | Onde está |
|---|---|
| Esforço total (horas-profissional) | saída dos modelos: `matriz_consolidada_v1.1.csv` |
| Duração do atendimento | `duas_profissionais_e_dois_dias.csv` (divisão igual e sobrecarga são H-LAB) |
| Trabalho diário individual | idem e `combinacoes_diarias.csv` |
| Tempo total comprometido (trabalho + pausas + deslocamentos) | `combinacoes_diarias.csv` (H-LAB) |

### 2. Cenários acima de cada fronteira (minutos brutos, 28 cenários)

| Modelo | Modalidade, frequência | >8h | >8h30 | >9h | >9h30 | >10h |
|---|---|---|---|---|---|---|
| HIST-V3 (controle) | convencional | 17 | 14 | 13 | 12 | 11 |
| CLA02-D | convencional recorrente | 0 | 0 | 0 | 0 | 0 |
| CLA02-D | convencional avulsa | 1 | 1 | 0 | 0 | 0 |
| CLA02-E | convencional recorrente | 3 | 2 | 2 | 1 | 1 |
| CLA02-E | convencional avulsa | 6 | 6 | 5 | 3 | 3 |
| GPT02-E | convencional | 3 | 2 | 1 | 1 | 0 |
| INS02-D | convencional | 0 | 0 | 0 | 0 | 0 |
| INS02-E | convencional | 2 | 1 | 1 | 1 | 0 |
| INS02-F | convencional | 1 | 1 | 0 | 0 | 0 |
| HIST-V3 | pesada / pré | 23 | 23 | 21 | 20 | 20 |
| CLA02-D | pesada recorrente / avulsa | 16 / 22 | 14 / 18 | 10 / 18 | 7 / 16 | 6 / 14 |
| CLA02-E | pesada recorrente / avulsa | 19 / 23 | 15 / 22 | 13 / 20 | 12 / 20 | 10 / 16 |
| GPT02-E | pesada | 10 | 7 | 6 | 6 | 6 |
| GPT02-E | pré-mudança | 8 | 6 | 6 | 6 | 4 |
| INS02-D/E/F | pesada / pré | AUSENTE | | | | |

Arquivos:

- `fronteiras_resumo.csv`: 210 linhas. Por modelo × modalidade × frequência × fronteira, traz as classes individual / requer divisão / acima de 2L em três versões (bruto, bloco de 30 e hora inteira), a faixa do autor em três estados e as mudanças por arredondamento.
- `fronteiras_matriz_convencional_avulsa.csv`: menor fronteira em que cada cenário cabe para uma profissional.

#### Leitura

- [F] Na convencional, os candidatos quase não tocam as fronteiras: no máximo 6 de 28 cenários, e todos com 150 m² ou mais, ou casas.
- [F] A pesada concentra o efeito. Lá, a escolha do multiplicador e da composição com o ×1,2 pesa tanto quanto mover a fronteira de 8h para 10h.
- [F] Bloco de 30 min: nenhuma mudança de classe. Hora inteira: mudanças só em 8h30 e 9h30 (até 4 por modelo na pesada).
- [F] Faixa do autor em 8h (convencional avulsa), em casos inteiramente abaixo / cruza / inteiramente acima:

  | Modelo | Abaixo | Cruza | Acima |
  |---|---|---|---|
  | CLA02-D | 22 | 6 | 0 |
  | CLA02-E | 18 | 6 | 4 |
  | GPT02-E | 22 | 6 | 0 |
  | INS02-D | 28 | 0 | 0 |
  | INS02-E | 25 | 2 | 1 |
  | INS02-F | 26 | 1 | 1 |

  A faixa do autor não é intervalo estatístico.

### 3. Duas profissionais e dois dias (sem supor metade)

- Duas profissionais no mesmo dia:
  - horas-profissional × (1 + sobrecarga);
  - sobrecarga de 0, 10 ou 25% (H-LAB);
  - duração = maior carga individual; o laboratório supõe divisão igual (H-LAB), e um desequilíbrio aumenta a duração.
- Uma profissional em dois dias: + 15 ou + 30 min por visita adicional (H-LAB; o Instinct usa 15 min fixos por visita).
- Exige uma só pessoa na região e dois acessos ao imóvel.
- [L] Não há dado de eficiência de equipe.

### 4. Combinações diárias (`combinacoes_diarias.csv`, 135 linhas)

Hipóteses H-LAB:

- deslocamento entre atendimentos de 30, 60 ou 90 min;
- pausa de 0, 30 ou 60 min;
- trajeto casa–trabalho (ida e volta) de 0, 60 ou 120 min.

| Combinação | Trabalho | Tempo comprometido (desloc. 30, pausa 30, trajeto 60) | Idem (60/60/120) |
|---|---|---|---|
| 4h + 4h | 8h | 10h | 12h |
| 4h + 4h30 | 8h30 | 10h30 | 12h30 |
| 4h30 + 4h30 | 9h | 11h | 13h |
| 4h + 5h | 9h | 11h | 13h |
| 5h + 5h | 10h | 12h | 14h |

[I] Dois atendimentos comprometem mais tempo que um único atendimento com a mesma carga, e um atraso no primeiro afeta o segundo.

**Encaixe em meio período** (`encaixe_meio_periodo.csv`): cenários com bloco de até 4h, 4h30 ou 5h, por modelo. São contagens sintéticas, não proporção de pedidos.

### 5. Fatores que nenhuma fronteira resolve sozinha

- Autonomia e disponibilidade de cada profissional.
- Deslocamento real e pausas.
- Remuneração (fora do escopo).
- Qualidade em jornadas longas e segurança: a literatura citada pelos conselheiros é de vários setores, não de limpeza residencial.
- Validação jurídica: LC 150/2015, EC 141/2026 e eSocial, citados pelos conselheiros. Nada aqui é parecer jurídico.

---

<!-- fonte: docs-v1.1/06-COMPARACAO-ANTES-DEPOIS.md -->

## IC03 — Comparação v1.0 × v1.1

Arquivo completo: `resultados-v1.1/comparacao_v1.0_v1.1.csv` (1.176 linhas = 7 modelos × 28 cenários × 3 modalidades × 2 leituras).

### 1. Na base original de cada autor (só correções de regra)

Só 15 células mudam; todas se explicam pela regra de ambientes (A1).

| Modelo | Cenário | Modalidade | v1.0 → v1.1 | Motivo |
|---|---|---|---|---|
| CLA02-D | X11 (kitnet sem área de serviço) | conv. / pesada / pré | +20 / +35 / +35 | constante do autor mantém a área de serviço; sinalizado |
| CLA02-D | X17, X18 (2 salas) | conv. / pesada / pré | −35 / −61,2 / −61,2 | 2ª sala não atribuída ao autor; sinalizado |
| INS02-D/E/F | X17, X18 | convencional | −35 | ambiente adicional sem regra do autor; sinalizado |

O valor que conta cada ambiente continua disponível como variante H-LAB em `ambientes_fora_da_premissa.csv`. Exemplos, em avulsa:

| Modelo | Cenário | Literal | Variante H-LAB |
|---|---|---|---|
| CLA02-D | X17 | 426 | 468 |
| INS02-E | X17 | 449 | 484 |
| INS02-E | X18 | 586 | 621 |

### 2. Harmonizado em avulsa / primeira visita

- CLA02-D e CLA02-E: as 84 células de cada modelo × 1,2 (coeficiente do autor).
- Demais modelos: sem ajuste de frequência pelo autor.

### 3. Efeito nas contagens acima da fronteira (convencional, minutos brutos)

| Modelo, leitura | >8h | >8h30 | >9h | >9h30 | >10h |
|---|---|---|---|---|---|
| CLA02-D recorrente: v1.0 = v1.1 | 0 | 0 | 0 | 0 | 0 |
| CLA02-D avulsa: v1.0 → v1.1 | 1 → 1 | 1 → 1 | 1 → 0 | 0 | 0 |
| CLA02-E recorrente: v1.0 = v1.1 | 3 | 2 | 2 | 1 | 1 |
| CLA02-E avulsa: v1.0 = v1.1 | 6 | 6 | 5 | 3 | 3 |
| GPT02-E: v1.0 = v1.1 | 3 | 2 | 1 | 1 | 0 |
| INS02-E: v1.0 → v1.1 | 3 → 2 | 1 | 1 | 1 | 1 → 0 |
| INS02-F: v1.0 → v1.1 | 1 | 1 | 1 → 0 | 0 | 0 |
| HIST-V3: v1.0 = v1.1 | 17 | 14 | 13 | 12 | 11 |

[F] As 65 contagens publicadas pelos conselheiros conferem com a v1.0 do laboratório (`conferencia_contagens_conselho.csv`). As diferenças na v1.1 vêm só de X17/X18.

### 4. O que não mudou

- Fórmulas e coeficientes dos autores.
- Os 12 arquivos de `resultados/` da v1.0, reproduzidos byte a byte.
- Pesada e pré-mudança do Instinct: continuam AUSENTE.

---

<!-- fonte: docs-v1.1/07-BASE-IC04.md -->

## IC03-v1.1 — Base estruturada de premissas para a IC04 (§7, D07)

**A IC04 não foi iniciada.** Este documento só organiza insumos. Não define preço, remuneração, margem, subsídio nem orçamento de piloto.

### 1. Arquivos (`resultados-v1.1/ic04/`)

| Arquivo | Conteúdo |
|---|---|
| `cenarios_esforco.csv` (168) | Por cenário × modalidade × frequência: os seis candidatos; esforço **menor / intermediário / maior** (bruto e bloco de 30); V3 como controle; limite superior das faixas dos autores; classes nas 5 fronteiras |
| `sensibilidade_erro_dimensionamento.csv` (1.372) | Real = estimado × 0,7…1,3 (H-LAB): minutos que faltam ou sobram em relação ao bloco vendido. Nota D05: término antecipado com escopo cumprido preserva a remuneração |
| `composicoes_demanda_hipoteticas.json` + `composicoes_demanda_resultado.csv` (30) | Três composições H-LAB por porte: A compactos predominantes; B equilibrada; C grandes predominantes. Mostram esforço médio ponderado e fração acima de cada fronteira. **Não são demanda real nem probabilidade** |
| `premissas_e_dependencias.csv` (16) | P-01 a P-16 |

### 2. Premissas e dependências

| Id | Tema | Valor ou faixa | Natureza |
|---|---|---|---|
| P-01 | Esforço por modelo | 6 candidatos + V3 controle | hipótese dos autores; nenhuma medição |
| P-02 | Frequência | Claude ×1,2 avulsa; GPT e Instinct neutros; V3 valor único | regra dos autores |
| P-03 | Pesada e pré-mudança | Claude ×1,75; GPT por componente; V3 7,5; Instinct AUSENTE | regra dos autores; nada validado |
| P-04 | Fronteiras | 8h; 8h30; 9h; 9h30; 10h | analíticas (D04); validação jurídica pendente |
| P-05 | Duas profissionais | sobrecarga 0 / 10 / 25% | H-LAB |
| P-06 | Dois dias | +15 / +30 min por visita | H-LAB |
| P-07 | Dia com dois atendimentos | deslocamento 30/60/90; pausa 0/30/60; trajeto 0/60/120 | H-LAB |
| P-08 | Erro de dimensionamento | ×0,7…1,3 | H-LAB |
| P-09 | Composição da demanda | H-MIX-A/B/C | H-LAB |
| P-10 | Faixas de incerteza | camada de cada autor | não estatísticas |
| P-11 | Arredondamento | bloco de 30, piso 3h | regra histórica (comercial) |
| P-12 | Preço, remuneração, margem | **não definidos** | IC04 / fundador |
| P-13 | Pesada × avulsa (Claude) | fator 1,75 ou 2,1; faixa do autor 1,5–2,0 | questão aberta |
| P-14 | Margem implícita do arredondamento | 11–16 min (bloco 30); 25–33 min (hora inteira) | matriz sintética |
| P-15 | Premissa de produto | escopo integral × janela priorizada | decisão do fundador, não tomada |
| P-16 | Remuneração no término antecipado | integral com escopo e qualidade (D05) | deliberação D05 |

### 3. Leituras úteis para a IC04 (hipóteses, não conclusões)

- [I] Use o intervalo **menor → maior** dos candidatos como faixa de esforço, com a V3 como cenário pessimista. Não selecione fórmula por margem (D07).
- [F] Convencional: no máximo 6 de 28 cenários acima de 8h. Pesada: até 23.
- [I] O custo de subdimensionar é maior que o de superdimensionar: qualidade, sobrecarga e escopo incompleto. A `sensibilidade_erro_dimensionamento.csv` mostra a magnitude em minutos.
- [I] Uma ou várias profissionais e as fronteiras mudam o custo de mão de obra de forma não linear: deslocamento, segunda visita e sobrecarga.

### 4. Limitações

- Nenhum dado real de duração, demanda, deslocamento ou eficiência de equipe.
- Os candidatos são correlacionados e podem estar todos na ponta baixa.
- Frequências sintéticas (28 cenários) não são demanda.
- Validação jurídica e decisões de produto pendentes.

---

<!-- fonte: docs-v1.1/08-APRENDIZADO-FUTURO-INFORMACAO-MINIMA.md -->

## IC03-v1.1 — Informação mínima para a comparação retrospectiva futura (§8, D05)

Este documento é **conceitual**. Não implementa coleta, mensagens, fluxos nem sistemas (D05). Nada foi alterado na Marilene.

### 1. Princípio

- [I] Todos os modelos são funções determinísticas das entradas.
- Basta guardar as **entradas**, o **bloco vendido** e o **desfecho**. Com isso, qualquer modelo pode ser recalculado depois, inclusive um ainda inexistente.
- Assim a comparação retrospectiva fica independente da operação. Se o laboratório estiver indisponível, a operação continua (D02).

### 2. Informação mínima por serviço

| Momento | Informação | Observação |
|---|---|---|
| Venda | modalidade; quartos, banheiros, lavabos; salas, cozinhas, área de serviço se diferentes de 1; tipo de imóvel e pavimentos; última faxina ou frequência; extras | já obtida na conversa |
| Venda | metragem e seu **estado**: declarada / aproximada / ausente / estimativa interna / porte | D03: nunca obrigatória; estimativa nunca registrada como declarada |
| Venda | bloco vendido; nº de profissionais; versão da configuração | permite recalcular |
| Atendimento | início e fim; pausas aproximadas | só horários, sem trajeto |
| Atendimento | o imóvel confere com o combinado? | separa erro de entrada de erro de modelo |
| Saída | escopo concluído (sim / não) e o que faltou; sobrou, na medida ou faltou tempo | pergunta neutra; D05: remuneração integral no término antecipado com escopo e qualidade |
| Depois | avaliação da cliente, **separada** do relato da profissional | sem sinalizar desconfiança à diarista (D05) |

### 3. Classificação de cada registro

| Classe | Critério | Uso |
|---|---|---|
| **Completo** | entradas confirmadas; duração efetiva; escopo concluído (sim) | entra em todas as métricas de erro |
| **Incompleto** | duração efetiva presente e escopo **não** concluído, ou escopo alterado | só como limite inferior do tempo necessário. Se real ≥ estimado, a subestimação é certa (`metricas.py`) |
| **Insuficiente** | sem duração efetiva ou sem informação de escopo | fora das métricas; só é contado |

### 4. Cuidados já refletidos no `metricas.py` (sem dados reais)

- Campos em branco não valem zero.
- Cobertura de faixa só com os dois limites.
- Sub- e superdimensionamento na fronteira ficam separados.
- Calcula P90 e disponibilidade do modelo.
- Para medir o valor da metragem, compare a mesma estrutura: INS02-E/F contra INS02-D, ou o mesmo modelo com m real e com m oculta.

### 5. Riscos conhecidos

- A duração tende a igualar o bloco vendido.
- Só um modelo define o bloco, o que ancora os dados.
- Privacidade e LGPD dependem de validação jurídica.
- Tamanho de amostra e desenho de piloto estão fora do escopo agora (D05).
