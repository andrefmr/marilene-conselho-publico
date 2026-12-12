# IC03 — Complementação final do laboratório de dimensionamento (v1.1)

Relatório executivo, 11/12/2026. Marcas: [F] fato · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

## 1. O que foi feito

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

## 2. Principais resultados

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

## 3. Critérios de encerramento (§10)

| Critério | Situação |
|---|---|
| Inconsistências relevantes dos candidatos corrigidas ou documentadas | Cumprido (docs 02 e 03) |
| Condições harmonizadas | Cumprido (doc 04) |
| Cinco fronteiras simuladas | Cumprido (doc 05) |
| Reprodutível | Cumprido: dois comandos, testes com 0 falhas, manifesto SHA-256 |
| Premissas da IC04 organizadas | Cumprido (doc 07; P-01 a P-16) |
| Limitações explícitas | Cumprido. Nenhuma validação empírica foi exigida ou feita |

## 4. Limitações principais

- [L] Nenhum dado real: os resultados descrevem fórmulas, não tempo de trabalho.
- [I] Os candidatos são correlacionados (o INS02-E é algebricamente um híbrido linear) e podem estar todos na ponta baixa.
- [L] Pesada e pré-mudança: o Instinct não define; o Claude tem composição pendente.
- [L] Duas profissionais, deslocamento e composições de demanda são hipóteses do laboratório.
- [L] Validação jurídica das fronteiras pendente.

## 5. Decisões que dependem do fundador [P]

1. Composição pesada × avulsa do Claude (P-13).
2. Premissa de produto: escopo integral ou janela priorizada (P-15).
3. Matriz de escopo pesada × extras.
4. Encomenda de validação jurídica antes de qualquer mudança de fronteira.
5. Domínio do cálculo automático (avisos já existem no validador).
6. Quando iniciar a IC04.

## 6. Não realizado, por restrição

- Nenhuma alteração em produção, n8n, bancos, regras comerciais, fluxos, preços ou arquitetura.
- Nenhum commit, push, contato ou despesa.
- IC04 não iniciada.
- Custo: US$ 0.
