# IC03-v1.1 — Harmonização de condições e metragem (§3 e §5)

Marcas: [F] fato · [I] inferência · [H] hipótese · [L] lacuna · H-LAB = hipótese do laboratório, não do autor.

## 1. Harmonização (§3)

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

### Sobreposições identificadas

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

## 2. Metragem (§5, D03)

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

### Leitura

- [F] A contribuição incremental de m sobre a mesma base de ambientes é medida por INS02-E/F − INS02-D. Ela é zero em m = R e cresce com a distância à área de referência.
- [F] O efeito de não ter m é igual a coeficiente × |m − área de referência|. Na matriz, os maiores efeitos estão em imóveis grandes ou atípicos.
- [F] Mudança de classe em 8h: 0 a 3 cenários de 28 por estado.
- [I] Essas diferenças **não são erros reais**: medem divergência entre estados de informação dentro de fórmulas não validadas.
- [I] Errar um banheiro (35–45 min) custa tanto quanto errar 15–30% da área nos híbridos.
- [L] A área de referência de 4 quartos varia de 105 m² (Instinct) a 150 m² (histórica), sem fonte.

### Ambientes fora da premissa (casas, kitnet sem área de serviço)

`ambientes_fora_da_premissa.csv` mostra, lado a lado, o valor literal do autor e a variante H-LAB que conta cada ambiente. Nenhum minuto de ambiente adicional é atribuído ao autor.
