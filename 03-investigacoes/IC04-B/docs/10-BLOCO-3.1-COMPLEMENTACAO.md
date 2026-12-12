# IC04-B · Bloco 3.1: complementação do terceiro ponto de controle

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

**Natureza de toda conclusão: "sob hipóteses H; não comprovado".** Nada fica homologado.

- Código: `lab/bloco31.py`; registro `config/parametros-v3.1.csv`, com 149 parâmetros (os 12 novos estão listados no item 5).
- Saídas: `resultados/bloco3.1/`.
- Testes: **149 de 149** (`resultados/testes_bloco31.txt`). Execução determinística conferida.
- Buscas: 0 (acumulado 10 de 40). Custo: US$ 0.

**Preservação:** nenhum resultado publicado foi sobrescrito. A única mudança em código compartilhado foi o campo `dias_por_servico` no motor. Ao regenerar os Blocos 1.1 e 3 com o motor alterado, os CSVs saem byte a byte idênticos aos publicados (sha256 conferido), porque o valor padrão é 1 dia.

## 1. Posicionamento comercial e comparabilidade

**Revisão de conclusão anterior.** O Bloco 3 escreveu "a faixa B sustenta…" e "exige preço acima de B", tratando B como limite. Isso não procede: **B é uma faixa de exploração tirada de uma amostra de conveniência, não representativa e sem escopo equivalente comprovado.** O correto é dizer "acima do maior preço regular da amostra", sem inferir aceitação ou rejeição pelas clientes.

**Preço necessário** (`item1_precos_necessarios.csv`) para entregar ao mesmo tempo:
- líquido à profissional por hora comprometida de R$15, 20, 25 ou 30 (R23);
- contribuição após aquisição de R$0, 10 ou 20 por serviço (CA-ALVO).

Exemplo com contribuição de R$10:

| Líquido/h comprometida | 3h | 4h | 6h | 8h |
|---|---|---|---|---|
| R$15 | R$178 | R$194 (0,86 × maior da amostra) | R$224 (0,91) | R$255 (0,92) |
| R$20 | R$205 | R$226 (1,00) | R$267 (1,09) | R$308 (1,11) |
| R$25 | R$232 | R$258 (1,15) | R$309 (1,26) | R$360 (1,30) |
| R$30 | R$259 | R$290 (1,29) | R$351 (1,43) | R$413 (1,49) |

- [I] O preço necessário depende só do total pago à profissional. Por hora ou visita + hora dão o mesmo preço para o mesmo líquido; a estrutura muda só a distribuição entre durações.
- [I] **Não se recomenda excluir 6h e 8h.** Com a meta de R$20/h comprometida, o preço necessário fica 9% a 11% acima do maior preço regular da amostra. Se as clientes aceitariam esse preço é uma lacuna (L), não uma conclusão.
- [I] No teste de robustez (item 6), 6h com R$30/h fica positiva no cenário favorável. A conclusão "6h e 8h negativas" **depende dos parâmetros**.

## 2. Eficiência geográfica e ocupação

Saídas: `item2_eficiencia_dia.csv` (7 combinações × 2 estruturas × deslocamento inicial, entre serviços e pausa) e `item2_ocupacao_mes.csv`.

Visita + hora, 2h de ida e volta, 60 min entre serviços e 30 min de pausa:

| Dia | Comprometido | Líquido do dia | Líquido/h comprometida | Contribuição da Marilene no dia | Sinais |
|---|---|---|---|---|---|
| 4h | 6h15 | R$106 | R$17,02 | +R$13,81 | — |
| 6h | 8h15 | R$156 | R$18,96 | −R$8,91 | — |
| 8h | 10h15 | R$206 | R$20,14 | −R$31,89 | acima de 10h comprometidas |
| 4h + 4h | 12h | R$237 | R$19,76 | **+R$27,61** | acima de 10h comprometidas |
| 3h + 4h | 11h | R$212 | R$19,29 | −R$4,74 | acima de 10h comprometidas |
| 4h + 6h | 14h | R$287 | R$20,51 | +R$4,90 | acima de 8h de trabalho e de 10h comprometidas |

- [I] Duas visitas de 4h são a combinação mais favorável às duas partes. Ainda assim, **ultrapassam 10h comprometidas** com deslocamentos realistas, o que esbarra em descanso, qualidade e autonomia.
- [I] Com trecho curto (30 min) e sem pausa, ficam abaixo de 10h, mas isso exige eficiência geográfica **não demonstrada**.
- [I] Nada aqui pressupõe aceite: a segunda visita depende de escolha voluntária.
- [I] Ocupação: de 4 a 20 dias com serviço por mês, o líquido mensal varia de 5 vezes. A ocupação real é desconhecida (A07). O piso doméstico de R$1.874 é emprego formal com direitos e não se iguala.

## 3. Delegabilidade progressiva

Saídas: `item3_delegacao_progressiva_resumo.csv` e `item3_delegacao_envelope.csv`. Varredura inteira de 1 a 3.000 serviços/mês, com todos os intervalos sustentáveis.

| Alternativa (todas hipóteses, nenhuma verificada operacionalmente) | Horas do fundador/mês (300 serviços) |
|---|---|
| A0 fundador executa tudo | 221–247 |
| A1 tecnologia por demanda | 199–225 |
| A2 = A1 + atendimento por demanda | 70 |
| A3 = A2 + financeiro terceirizado | 60 |
| A4 papel acumulado contratado (gerente-operador) | 0 |
| A5 contratação integral separada | 0 |

**Três contas reconciliadas para cada alternativa:**
- (a) econômica de referência: horas pela substituição CLT equivalente;
- (b) econômica da alternativa, contínua: inclui o multiplicador da terceirização P13 e as horas restantes do fundador;
- (c) caixa com degraus de FTE e P13.

Teste: sem contratados, (c) = (b) + horas do fundador.

| Primeiro equilíbrio (caixa com degraus) | Favorável | Base | Adverso |
|---|---|---|---|
| A0 (fundador sem remuneração) | 27 | 127 | nenhum |
| A1 | 109 | 515 | nenhum |
| A2 | 121 | 1.122 | nenhum |
| A3 | 138 | 1.282 | nenhum |
| A4 | 281 | nenhum até 3.000 | nenhum |
| A5 | 529 | nenhum até 3.000 | nenhum |

- [I] **Retornos ao prejuízo depois dos degraus:** nenhum na grade de 1 a 3.000 sob estas hipóteses. Cada FTE de atendimento na operação madura cobre cerca de 850 serviços (cerca de 10 min por serviço), e a contribuição desse volume paga o degrau. Com o suporte do piloto (25 min/serviço), os degraus ficariam mais próximos. Isso fica como sensibilidade a medir (O03/O04).
- [I] **Envelope** com o tempo do fundador precificado e o desembolso real do restante: a melhor alternativa passa de A0 (até ~100/mês) para **A2, tecnologia e atendimento por demanda,** a partir de ~200/mês, em todos os cenários. A contratação em degraus (A4/A5) nunca é a melhor na grade.
  - No base, o resultado com o fundador precificado só fica positivo perto de 2.000/mês.
  - **Ressalva:** a disponibilidade e o preço de atendimento "por demanda" não foram verificados. P13 é hipótese.

## 4. Aquisição, retenção e caixa

Saída: `item4_coortes.csv`. Coortes determinísticas, sem probabilidades: cada cliente faz K-FREQ visitas/mês até completar K-RET1 serviços e sai. Rampa de 10 a 100 serviços/mês em 3 meses; horizonte de 18 meses. O fundador executa.

| Variante | Caixa no regime estável (fundador sem remuneração) | Necessidade de caixa até o mês 18 | Resultado econômico/mês (fundador precificado) |
|---|---|---|---|
| Sem desconto, 4 serviços por cliente | +R$632 a +R$977/mês | R$4,6 mil | −R$6,1 a −6,6 mil |
| Desconto C05 11%, mesma retenção | −R$1,3 a −1,7 mil/mês | **R$43,6 mil e crescendo** | −R$8,5 a −9,0 mil |
| Sem desconto, 20 serviços por cliente | +R$977 a +R$1.832/mês | R$2,2 mil | −R$5,4 a −6,1 mil |
| Desconto 11%, 20 serviços por cliente | −R$0,5 a −1,3 mil/mês | R$16,8 mil | −R$7,8 a −8,5 mil |

- [I] O modelo separa aquisição inicial (rampa), reposição (saídas) e crescimento da base. O desembolso de aquisição e qualificação é monetário. O trabalho do fundador aparece à parte, em horas e em R$ não remunerados: cerca de 140 h/mês com 100 serviços/mês.
- [I] **Desconto de recorrência pago pela Marilene piora o caixa mesmo que a retenção suba de 4 para 20 serviços** (hipótese). A recorrência vale pelo CAC diluído, não pelo desconto.
- [I] Com retenção de 4 serviços e frequência quinzenal, a coorte dura 2 meses. As entradas alternam (35 e 15 clientes) por construção determinística; a média de reposição é de 25 clientes/mês.
- Coortes simplificadas foram suficientes. Um modelo probabilístico exigiria dados que não existem.

## 5. Revisão matemática e operacional (`item5_revisao_matematica.csv`)

| Verificação | Avaliação | Correção ou contraponto | Impacto |
|---|---|---|---|
| Horas humanas ponderadas pelo mix | Procedente como risco | O Bloco 3 usava o cenário de 4h para as horas. A ponderação explícita (`humano_ponderado`) passa a ser usada. | Zero hoje, porque os minutos de suporte e exceção não dependem da duração no registro |
| Granularidade e limites da busca de equilíbrio | Procedente | Grade de 10 e "primeiro ponto" trocados por varredura inteira de 1 a LIM-N, com todos os intervalos. "Inexistente até o limite" não prova inexistência acima. | Ver item 3 |
| Serviço em dois dias | **Procedente: errata** | O Bloco 3 contava um deslocamento e uma alimentação para dois dias. O novo campo `dias_por_servico` conta deslocamento, alimentação e administrativo por dia. | Líquido/h comprometida de 8h em dois dias: **R$21,32 → R$16,38**. A Marilene não muda (o reembolso já era dobrado). |
| Duas profissionais | Sem erro | Transporte, deslocamento e qualificação já eram por profissional | Nenhum |
| Parâmetros materiais no código | Procedente | Os literais do adverso, da pesada, da rampa e do limite de busca agora estão no registro (CEN-ADV-RET, CEN-ADV-CAC, PES-P, PES-HP, PES-ESF, W06, W07, LIM-N), com valores iguais. Teste de AST no código novo. | Nenhum nos valores |

## 6. Priorização da validação

**Robustez** (`item6_robustez.csv`). Cada conclusão foi testada com as demais hipóteses no extremo favorável:

| Conclusão | Classificação |
|---|---|
| Cliente avulsa com CAC de R$80 não se paga, mesmo com o maior preço da amostra | **robusta** (−R$20 a −85) |
| Cliente avulsa com CAC de R$20 | dependente (positiva em 4h e 6h) |
| 6h e 8h com R$30/h e preço da amostra são negativas | **dependente** (6h positiva no favorável) |
| Duas profissionais em 8h custam mais que uma, mesmo sem sobrecarga | **robusta** (estrutural) |
| IA e mensageria pesam pouco | **dependente:** com Sonnet e tokens no máximo, R$17,27 por serviço = 24% da receita da Marilene. Revê a frase dos Blocos 1 e 2. |
| Subdimensionamento reduz a contribuição da Marilene | robusta (regra D05) |

**Maior valor da medição real** (`item6_valor_da_medicao.csv`), em ordem:
1. Retenção e frequência de clientes.
2. CAC por canal.
3. Líquido real por hora comprometida e aceite das profissionais.
4. Duração real × estimada.
5. Base tributária, que só precisa de parecer.
6. Exceções.
7. Aceitação de preço acima da amostra.
8. Horas humanas por serviço.
9. Deslocamentos reais.

## 7. Limites

- Nenhuma alternativa de delegação foi verificada operacionalmente. "Por demanda" e P13 são hipóteses.
- Coortes determinísticas não representam variabilidade.
- A amostra de preços não é representativa.
- Os limites de jornada (8h e 10h) são fronteiras analíticas da IC03, sem validação jurídica.
- Sem dados reais de operação, nenhuma conclusão passa de "sob hipótese".

## Decisões sinalizadas [P] (nenhuma tomada)

- Meta de atratividade a validar com profissionais e preço necessário para 6h e 8h.
- Política para duas visitas por dia: limites de jornada, pausa e trecho.
- Caminho de delegação (A0 → A2 → …).
- Desconto de recorrência.
- Ordem das medições do item 6.

**Parado antes do Bloco 4, aguardando deliberação expressa do fundador.**
