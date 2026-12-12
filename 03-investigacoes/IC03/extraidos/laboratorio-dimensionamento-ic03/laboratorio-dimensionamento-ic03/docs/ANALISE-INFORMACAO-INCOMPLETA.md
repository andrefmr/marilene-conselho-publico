# Informação incompleta e metragem desconhecida — IC03

Arquivos:
- `resultados/informacao_incompleta.csv`: 6272 linhas;
- `resultados/informacao_incompleta_resumo.csv`: 224 linhas.

A referência é C1 (tudo conhecido). O "erro" de cada condição é a **diferença em relação ao próprio modelo com informação completa**. Não é erro em relação à realidade, que é desconhecida.

Nenhum fluxo conversacional novo foi criado.

## Condições simuladas

| Código | Condição do comando | Como foi simulada |
|---|---|---|
| C1 | m² e configuração | referência |
| C2a | configuração sem m² | m² estimado pela conversão histórica (2q 60, 3q 90...) |
| C2b | idem | conversão do Gemini (1q 45, 2q 65, 3q 95, 4q 150), que é hipótese sem fonte |
| C2c | idem | m² desconhecido entre 0,7× e 1,4× do real; resultado no ponto médio |
| C3a | m² com configuração parcial | banheiros por padrão: 1 se Q ≤ 2, senão 2; lavabo 0 |
| C3b | idem | faixa de banheiros |
| C4 | descrição informal | quartos e porte (pequeno, médio, grande), com banheiros padrão |

## Resultados (28 cenários, convencional)

| Modelo | C2a: erro médio / máximo (min) | % muda bloco 30 | C3a: erro médio | C4: erro médio | Muda encaminhamento em C2a |
|---|---|---|---|---|---|
| HIST-V3 | 174,6 / 550 | 82% | 40,2 | 144,7 | 10 de 28 |
| CLA02-C | 111,8 / 352 | 75% | 19,8 | 86,7 | 5 |
| CLA02-E | 41,9 / 132 | 75% | 24,1 | 49,2 | 2 |
| GPT02-E | 38,4 / 121 | 75% | 22,0 | 45,0 | 3 |
| GEM02-F | 43,9 / 114 | 71% | 22,0 | 47,2 | 3 |
| PPX02-E | 30,0 / 110 | 57% | 28,6 | 47,5 | 1 |
| INS02-E | 41,9 / 132 | 68% | 26,4 | 51,5 | 2 |
| INS02-F | 30,7 / 75 | 71% | 26,4 | 43,0 | 1 |
| LAB03-H1 | 34,9 / 110 | 68% | 25,9 | 46,8 | 1 |
| LAB03-H2 | 28,5 / 64 | 68% | 28,5 | 28,5 | 1 |
| CLA02-D (sem m²) | 0 (por construção) | 0% | 26,2 | 26,2 | 0 |

## Leitura

1. **[F] Nos modelos só de cômodos, o "erro sem m²" é zero porque eles não usam m². Isso não é evidência de precisão.** Se a área real importa, esses modelos erram sempre, com ou sem a pergunta.
2. **[F] Nos híbridos, não saber a metragem desloca o resultado em 25 a 45 minutos, em média, e muda o bloco de 30 min em 57% a 79% dos casos.** O encaminhamento (1 profissional / 2 profissionais / manual) quase nunca muda: 1 a 3 casos em 28.
3. **[F] Não saber os banheiros (C3a) custa cerca de 20 a 28 minutos, tanto quanto não saber a metragem nos híbridos.** No H1: 25,9 contra 34,9.
4. **[F] Nos modelos dominados por área (V3 e família C), a metragem é indispensável.** Sem ela, o erro passa de 100 a 175 min e muda o encaminhamento em até 10 de 28 cenários.
5. **[I] Saber a metragem justifica a pergunta extra se o modelo escolhido for dominado por área.** Num híbrido, o ganho de perguntar a metragem tem a mesma ordem de grandeza que o de perguntar os banheiros com precisão.
6. **[H] O valor real da metragem só pode ser medido com dados de campo.** Seria preciso registrar m² e cômodos em cada atendimento piloto e comparar o erro dos modelos com e sem m² em relação ao tempo observado. A métrica correspondente é `valor_da_metragem` em `lab/metricas.py`.

## Recomendação para o piloto (sem alterar fluxos)

Registrar, quando o cliente souber, **as duas informações**: cômodos e metragem.

A metragem deve ser registrada como "informada pelo cliente", e não como medida. O registro deve indicar se ela é exata, aproximada ou desconhecida.

A decisão de exigir ou dispensar a metragem é do fundador [P] e deve esperar os dados.
