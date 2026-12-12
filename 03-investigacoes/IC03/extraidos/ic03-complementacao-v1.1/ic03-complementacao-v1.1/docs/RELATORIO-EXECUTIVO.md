# Investigação Comercial 03: Laboratório independente de dimensionamento
## Relatório executivo

Data: 2026-12-11. Versão da configuração: IC03-v1.0. Custo: US$ 0. Nenhuma API ou serviço externo foi usado.

Legenda: [F] fato verificado no laboratório · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

### O que foi feito

Montei um laboratório local reproduzível, em Python, só com a biblioteca padrão. Ele reúne 32 modelos:
- V3 e V0 históricas;
- 28 propostas dos seis pareceres da IC02 (5 delas reconstruções do Grok);
- 2 hipóteses novas do laboratório.

Os modelos foram aplicados a 28 cenários × 3 modalidades, com auditoria automática de 375 números e afirmações dos pareceres. Tudo é regenerável com três comandos, e um teste confere a reprodutibilidade byte a byte.

### Principais resultados

1. **[F] Auditoria.** Claude, Gemini, Perplexity e Instinct reproduzem 100% das matrizes. O GPT tem 2 desvios pequenos (≤10 min). O Grok tem 20 divergências:
   - a V3 está errada a partir de 120 m² (−60 a −120 min);
   - as faixas dos modelos D, E e F são incompatíveis com os próprios parâmetros dele.

   Nas afirmações há 6 divergências, todas documentadas.
2. **[F] Defeito estrutural.** Nos modelos "residuais por quartos" (PPX02-F, PPX02-E, GRK02-E-R e as duas hipóteses do próprio laboratório, H1 e H2), **acrescentar um quarto na mesma metragem pode reduzir o tempo**, em até 75 min. O Instinct E/F é o único residual que evita o problema.
3. **[F] Fronteira de 8h.** O modelo escolhido determina quantos imóveis exigem 2 profissionais. Nos 28 cenários convencionais:

   | Modelo | Cenários acima de 8h |
   |---|---|
   | V3 | 17 |
   | Híbridos | 1 a 6 |
   | Modelos de cômodos (D) | 0 |

   O arredondamento para bloco de 30 min nunca muda o encaminhamento. A faixa de incerteza (±20%) cruza as 8h em 4 a 8 cenários nos híbridos.
4. **[F] Metragem.** Nos híbridos, não saber a metragem desloca a estimativa em 25 a 45 min, em média. O bloco de 30 min muda em cerca de 70% dos casos, mas o encaminhamento muda em 1 a 3 de 28. Errar o número de banheiros custa o mesmo ou mais (35 a 45 min). Na V3, um erro de 20% na metragem custa até 200 min.
5. **[F] Mercado.** A V3 chega a 2,7× a referência Donamaid em 200 m². Híbridos e modelos de cômodos ficam entre 0,87× e 1,25×. **Essa proximidade é parcialmente circular:** vários pareceres calibraram com a Donamaid e o Caso 002. Ela **não** demonstra acerto.
6. **[L] Lacuna central.** Não existe nenhuma medição de tempo real de atendimento. Coerência matemática, proximidade com concorrentes e consenso entre IAs **não são validação empírica**.

### Recomendação: modelos que merecem validação prática

Não há vencedor. Recomendo levar **quatro** ao piloto de registro, todos calculados lado a lado em cada atendimento:

| # | Modelo | Por quê | Confiança na recomendação |
|---|---|---|---|
| 1 | **Família D (cômodos)**, representada por CLA02-D (GPT02-D e INS02-D são quase idênticos) | O mais simples. Não depende de m². É coerente com a diretriz "cômodos como base". Risco: ignora a área em lofts e casas grandes. | média |
| 2 | **Híbrido linear E** (CLA02-E ou GPT02-E) | Contínuo, monótono, aditivo e fácil de explicar. A área entra como complemento. | média |
| 3 | **Residual monótono** (INS02-E; INS02-F como variante) | Usa a área só como desvio da área típica. Único residual sem o defeito de monotonicidade. | média-baixa: tem mais parâmetros arbitrários (s = 1,25, limiar) |
| 4 | **HIST-V3**, só como referência histórica | Permite medir o quanto a regra atual erra. **Não** recomendada para operação. | alta, quanto a não usá-la como base: diverge de todas as referências e é dominada por um único coeficiente de área |

**Não recomendados agora**
- V0, que tem degraus de 1h.
- Reconstruções do Grok, que não têm fórmula original.
- PPX02-F, LAB03-H1 e LAB03-H2, por não serem monótonos. Só voltam após a correção wQ ≥ c·ΔAref.
- Família C (metragem pura), muito sensível a um coeficiente não medido.

### Decisões do fundador [P]

1. Aprovar ou não o piloto de registro e os 4 modelos acima.
2. Registrar a metragem quando o cliente souber, sem exigir (recomendado), ou exigi-la, ou dispensá-la.
3. Definir a regra para casos cuja faixa cruza as 8h: confirmação humana, 2 profissionais ou 2 dias.
4. Definir quem registra os horários, e com que consentimento e anonimização.
5. Autorizar a IC04 (agenda, remuneração e preço), que usaria as saídas deste laboratório.

### O que não foi feito

- Nenhuma alteração em produção, n8n, WhatsApp, Supabase, Railway, repositórios, tabelas, regras ou fórmulas operacionais.
- Nenhum commit, contato, contratação ou gasto.
- IC04 não executada.
- Simuladores de concorrentes não acessados: a rede da sessão bloqueia esses sites e não foi alterada.

**A Marilene operacional não foi alterada.**
