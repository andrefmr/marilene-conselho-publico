# IC03-v1.1 — Informação mínima para a comparação retrospectiva futura (§8, D05)

Este documento é **conceitual**. Não implementa coleta, mensagens, fluxos nem sistemas (D05). Nada foi alterado na Marilene.

## 1. Princípio

- [I] Todos os modelos são funções determinísticas das entradas.
- Basta guardar as **entradas**, o **bloco vendido** e o **desfecho**. Com isso, qualquer modelo pode ser recalculado depois, inclusive um ainda inexistente.
- Assim a comparação retrospectiva fica independente da operação. Se o laboratório estiver indisponível, a operação continua (D02).

## 2. Informação mínima por serviço

| Momento | Informação | Observação |
|---|---|---|
| Venda | modalidade; quartos, banheiros, lavabos; salas, cozinhas, área de serviço se diferentes de 1; tipo de imóvel e pavimentos; última faxina ou frequência; extras | já obtida na conversa |
| Venda | metragem e seu **estado**: declarada / aproximada / ausente / estimativa interna / porte | D03: nunca obrigatória; estimativa nunca registrada como declarada |
| Venda | bloco vendido; nº de profissionais; versão da configuração | permite recalcular |
| Atendimento | início e fim; pausas aproximadas | só horários, sem trajeto |
| Atendimento | o imóvel confere com o combinado? | separa erro de entrada de erro de modelo |
| Saída | escopo concluído (sim / não) e o que faltou; sobrou, na medida ou faltou tempo | pergunta neutra; D05: remuneração integral no término antecipado com escopo e qualidade |
| Depois | avaliação da cliente, **separada** do relato da profissional | sem sinalizar desconfiança à diarista (D05) |

## 3. Classificação de cada registro

| Classe | Critério | Uso |
|---|---|---|
| **Completo** | entradas confirmadas; duração efetiva; escopo concluído (sim) | entra em todas as métricas de erro |
| **Incompleto** | duração efetiva presente e escopo **não** concluído, ou escopo alterado | só como limite inferior do tempo necessário. Se real ≥ estimado, a subestimação é certa (`metricas.py`) |
| **Insuficiente** | sem duração efetiva ou sem informação de escopo | fora das métricas; só é contado |

## 4. Cuidados já refletidos no `metricas.py` (sem dados reais)

- Campos em branco não valem zero.
- Cobertura de faixa só com os dois limites.
- Sub- e superdimensionamento na fronteira ficam separados.
- Calcula P90 e disponibilidade do modelo.
- Para medir o valor da metragem, compare a mesma estrutura: INS02-E/F contra INS02-D, ou o mesmo modelo com m real e com m oculta.

## 5. Riscos conhecidos

- A duração tende a igualar o bloco vendido.
- Só um modelo define o bloco, o que ancora os dados.
- Privacidade e LGPD dependem de validação jurídica.
- Tamanho de amostra e desenho de piloto estão fora do escopo agora (D05).
