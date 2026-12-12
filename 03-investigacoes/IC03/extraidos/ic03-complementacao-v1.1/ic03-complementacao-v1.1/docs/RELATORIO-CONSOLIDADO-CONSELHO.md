# Relatório consolidado para o conselho: Investigação Comercial 03

**Laboratório independente de dimensionamento**

Data: 2026-12-11 · Configuração IC03-v1.0 · Custo: US$ 0.

Legenda: [F] fato verificado · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

> Princípio desta investigação: coerência matemática, proximidade com concorrentes ou consenso entre inteligências **não equivalem** a validação empírica.
>
> Nenhum número deste relatório é medição de tempo real de limpeza.

## 1. Objetivo e diretrizes aplicadas

Construir um laboratório local e reproduzível para investigar, comparar e auditar os modelos de dimensionamento e, no futuro, calibrá-los. O laboratório não é solução de produção.

Diretrizes aprovadas e aplicadas:
- cômodos/tarefas como base, m² como complemento;
- o modelo mais simples, quando o desempenho for equivalente;
- fronteira de 8h mantida provisoriamente;
- dimensionamento separado de agenda, remuneração e preço;
- comissão histórica de 5% não usada como restrição;
- o cliente não precisa saber o m².

## 2. Materiais e método

**Materiais**
- Pareceres da IC02: arquivo enviado, SHA `bacb6f3f…3062`. O texto não está incluído no pacote, porque contém URLs temporárias com token, redigidas como [URL-REDIGIDA].
- Pesquisa histórica e comando 021: referências de mercado e Casos 001 e 002.
- Regras históricas V3 e V0.

**Método**
1. Transcrever as fórmulas e parâmetros de cada autor para `config/modelos-v1.json`, sem correção silenciosa.
2. Reconstruir (-R), separadamente, o que não tinha fórmula fechada.
3. Recalcular as matrizes e afirmações dos autores (`lab/auditoria.py`).
4. Aplicar todos os modelos a uma matriz ampliada.
5. Medir sensibilidade, informação incompleta, fronteira de 8h e comparação com o mercado.
6. Propor a calibração.

## 3. Auditoria dos pareceres (§4)

Detalhe completo em `AUDITORIA-PARECERES.md`.

[F] **Matrizes:** 273 comparações, 22 divergências. Grok 20 (V3 errada a partir de 120 m²; faixas D, E e F incompatíveis com os próprios parâmetros) e GPT 2 (≤10 min).

[F] **Afirmações:** 102, com 6 divergências:
- Claude: premissa de banheiros inconsistente num exemplo;
- GPT: 2 arredondamentos;
- Gemini: conversão quartos→m² sem fonte;
- Grok: diagnóstico da V3 sem o termo de banheiro;
- Perplexity: "4 a 7 perfis", quando o correto é 4.

[F] As condições-base diferem entre os autores (Claude recorrente; Instinct avulsa; Gemini G com K_estado). **Os números dos autores não são diretamente comparáveis sem essa correção.**

## 4. Famílias de modelos (§5)

Catálogo completo em `CATALOGO-MODELOS.md`.

| Família IC03 | Modelos no laboratório |
|---|---|
| A: V3 histórica | HIST-V3 |
| B: V0 histórica | HIST-V0 |
| C: metragem recalibrada | CLA02-C, GPT02-C, GEM02-C, GRK02-C-R, PPX02-B, PPX02-C, INS02-C |
| D: ambientes | CLA02-D, GPT02-D, GEM02-D, GRK02-D-R, PPX02-D, INS02-D |
| E: híbrido linear | CLA02-E, GPT02-E, GEM02-E |
| F: híbrido residual | GRK02-E-R, PPX02-E, INS02-E, LAB03-H1 |
| G: não linear | CLA02-F, GPT02-F, GEM02-F, GRK02-F-R, PPX02-F, INS02-F |
| H: outras | CLA02-G (quartos com limite e blocos), GEM02-G (K_estado), GRK02-G-R (blocos por quartos), LAB03-H2 (porte categórico) |
| Faixas de incerteza (camada separada) | U-GPT02 ±20%; U-PPX02 0,85–1,25; U-CLA02 ±15% (pesada ±25%); U-INS02 ±30 min (±60 sem área; piso de 15 min) |

**Hipóteses novas do laboratório**
- **LAB03-H1:** residual com medianas do conselho, 117,5 + 30Q + 43,75B + 15,5L + max(−60, m − Aref).
- **LAB03-H2:** a mesma base multiplicada por um fator de porte.

[F] **As duas têm o defeito de monotonicidade descrito na §8.** Ficam registradas como hipóteses **reprovadas na forma atual.**

## 5. Componentes (§7)

Tempo em minutos por componente, convencional, na base de cada autor. "—" = ausente; "fixo" = embutido no termo fixo.

| Modelo | Fixo | Quarto | Banheiro | Lavabo | Sala / cozinha / serviço | Área | Modalidade | Condição | Frequência |
|---|---|---|---|---|---|---|---|---|---|
| HIST-V3 | — | — | +45 por banheiro extra | +45 (como banheiro) | — | 5,0/m² | coeficiente 7,5 na pesada e pré-mudança | — | — |
| HIST-V0 | tabela por quartos | tabela | +45 extra | +45 | — | +60 a cada 20 m² acima do limite | pesada por tabela; pré-mudança indefinida | — | — |
| CLA02-D | — | 30 | 45 | 15 | 35 / 60 / 20 | — | ×1,75 (1,5–2,0) | — | avulsa ×1,2 |
| CLA02-E | 75 | 15 | 40 | 15 | fixo | 1,2/m² | ×1,75 | — | avulsa ×1,2 |
| GPT02-D | 20 (preparação) | 30 | 40 | 15 | 35 / 50 / 15 | — | indefinida | ×0,9 / 1 / 1,25 | — |
| GPT02-E | 90 | 15 | 35 | 15 | fixo | 1,1/m² | multiplicador por componente (banheiro 1,6) | ×0,9 / 1 / 1,25 | — |
| GEM02-F/G | 55 | 15 | 35 | 15 | fixo | faixas 2,0 / 1,4 / 1,0 por m² | G: ×1,4 / 1,3 | G: K_estado | G: recorrente 0,9 |
| PPX02-D/E | 115 | 30 | 45 | 20 | fixo | E: só acima da área esperada | ×1,5 (1,75) | ×0,9 / 1 / 1,2 | recorrente 0,9 |
| INS02-D/E/F | 15 | 25 | 40 | 20 | 35 / 50 / 20 | E/F: residual 1,2/m², mínimo −60 | indefinida | acumulada ×1,25 | — |
| LAB03-H1 | 117,5 | 30 | 43,75 | 15,5 | fixo | residual 1,0/m², mínimo −60 | ×1,5 (1,4–1,75) | — | — |

[F] **Componentes que nenhum parecer quantifica:** varandas (só como extra), tipo de piso, obstáculos, pets, quantidade de objetos, escadas e pavimentos, segunda sala, segunda cozinha. São lacunas para o piloto [L].

**Riscos de dupla contagem** (`resultados/sobreposicao.csv`):
1. Área ≥ 3 min/m² somada a termo de banheiro (V3, família C).
2. Lavabo como banheiro completo (V3, V0, PPX B/C).
3. Pesada como multiplicador global somada a extras que a pesada já inclui.
4. Frequência e condição como multiplicadores independentes (PPX).

**Modalidades:** pesada e pré-mudança são, na maioria, multiplicadores **não medidos** (1,3 a 1,75). Em 12 modelos estão indefinidas e aparecem como AUSENTE.

## 6. Matriz experimental (§8)

Ver `MATRIZ-EXPERIMENTAL.md`: 7 perfis originais e 21 cenários justificados.

Horas brutas dos 7 originais, convencional (resumo; todos os modelos em `resultados/MATRIZ-ORIGINAIS-CONVENCIONAL.md`):

| Modelo | 30 m² | 45 | 65 | 90 | 120 | 150 | 200 |
|---|---|---|---|---|---|---|---|
| HIST-V3 | 2,50 | 3,75 | 6,17 | 8,25 | 11,50 | 14,75 | 18,92 |
| HIST-V0 | 4,00 | 4,00 | 5,75 | 6,75 | 8,50 | 11,25 | 14,25 |
| CLA02-D | 3,17 | 3,17 | 3,92 | 4,92 | 5,17 | 5,92 | 6,42 |
| CLA02-E | 2,77 | 3,07 | 3,97 | 5,13 | 5,98 | 7,25 | 8,50 |
| GPT02-E | 2,88 | 3,16 | 4,03 | 5,07 | 5,87 | 7,00 | 8,17 |
| INS02-E | 2,78 | 3,08 | 3,83 | 4,68 | 5,62 | 6,88 | 7,90 |
| PPX02-E | 3,17 | 3,17 | 4,08 | 4,92 | 5,75 | 7,00 | 7,33 |
| Donamaid (referência) | 3,17 | 3,17 | 4,42 | 4,92 | 5,67 | 6,42 | 6,92 |

## 7. Sensibilidade (§9)

Ver `ANALISE-SENSIBILIDADE.md`.

- [F] V0 e CLA02-G têm degraus de 60 e 30 min a cada 20 m²; LAB03-H2 tem saltos de 35 a 58 min nos cortes de porte.
- [F] PPX02-E/F têm inclinação zero abaixo da área esperada.
- [F] Na V3 e na família C, o coeficiente de área sozinho move o resultado em 30 a 37% (±20% no parâmetro). Nos modelos D e residuais, nenhum parâmetro passa de cerca de 15%.
- [F] Errar 20% da metragem custa 25 a 30 min nos híbridos e 125 min, em média, na V3. Errar um banheiro custa 35 a 45 min em todos.
- [F] O Caso 002 (BH) não foi usado como prova.

## 8. Monotonicidade: achado transversal

[F] Ao acrescentar um quarto mantendo a metragem e os banheiros, o tempo diminui em:
- PPX02-F: até −75 min;
- LAB03-H2: até −51 min;
- PPX02-E, LAB03-H1: −30 min;
- GRK02-E-R: até −17,5 min.

Causa: a área de referência sobe mais rápido que o peso do quarto.

Condição necessária: wQ ≥ c·ΔAref. O Instinct E/F atende (25 ≥ 1,2 × 20).

[I] Qualquer modelo residual levado a piloto deve passar nesse teste.

## 9. Informação incompleta e metragem (§6)

Ver `ANALISE-INFORMACAO-INCOMPLETA.md`.

| Condição | V3 | Híbridos (E/F) | Cômodos (D) |
|---|---|---|---|
| C2: sem m² | erro médio 168–175 min; muda encaminhamento em até 10 de 28 | 25–45 min; bloco muda em 57–79%; encaminhamento em 1–3 de 28 | 0 (por construção, não é precisão) |
| C3: banheiros padrão | 40 | 20–28 | 26 |
| C4: descrição informal | 145 | 28–52 | 26 |

[I] **A pergunta da metragem só é indispensável se o modelo for dominado por área.** Nos híbridos, a metragem vale tanto quanto acertar os banheiros.

[H] O valor real da metragem só aparece com dados de campo. Recomendo registrar a metragem quando o cliente souber, sem exigir.

## 10. Fronteira de 8h (§10)

Ver `ANALISE-FRONTEIRA-8H.md`.

[F] Cenários acima de 8h, entre os 28 convencionais:

| Modelo | Acima de 8h |
|---|---|
| V3 | 17 (4 acima de 16h) |
| V0 | 11 |
| Família C | 0–12 |
| Híbridos | 1–6 |
| Família D | 0 |

[F] O arredondamento muda o encaminhamento em 0 casos. A faixa de incerteza cruza 8h em 4 a 8 cenários nos híbridos.

[L] A duração com 2 profissionais, as pausas e o deslocamento não estão modelados, porque não há dados. **O laboratório não supõe que 2 profissionais cortem a duração pela metade.**

## 11. Mercado (§11)

Ver `COMPARACAO-MERCADO.md`.

[F] A V3 chega a 2,73× a Donamaid em 200 m². Híbridos e modelos D ficam entre 0,87× e 1,25×.

[I] A proximidade é em parte circular, porque houve calibração com a Donamaid e o Caso 002. As referências misturam duração sugerida, duração vendida e um único caso observado; nenhuma informa o escopo concluído.

## 12. Calibração futura (§12)

Ver `PROPOSTA-CALIBRACAO.md`.

- Parâmetros versionados em JSON.
- Modelo de registro vazio.
- Métricas implementadas e testadas apenas com dados fictícios.
- Separação entre conjunto de calibração e de teste.
- Sem aprendizado automático e sem dados inventados.

## 13. Recomendação e confiança

Não há vencedor. Merecem validação prática, lado a lado:
1. **Família D** (CLA02-D), pela simplicidade.
2. **Híbrido linear E** (CLA02-E ou GPT02-E).
3. **Residual monótono** (INS02-E, com F como variante).
4. **V3**, apenas como referência histórica.

**Confiança**
- Alta nos achados matemáticos e estruturais.
- Média na escolha dos candidatos.
- **Baixa ou nula** em qualquer afirmação sobre qual modelo acerta o tempo real.

## 14. Atendimento aos critérios de conclusão (§15)

| Critério | Situação |
|---|---|
| Fórmulas reproduzidas ou lacunas explícitas | ✔ 32 modelos. As 5 do Grok são reconstruções explícitas (-R). GRK02-C-R fica sem domínio acima de 100 m². |
| Divergências documentadas | ✔ 22 nas matrizes e 6 nas afirmações |
| Resultados reproduzíveis | ✔ `tests/test_lab.py`: 0 falhas; reprodutibilidade byte a byte de 12 arquivos |
| Com e sem m² comparados | ✔ 7 condições × 32 modelos × 28 cenários |
| Impactos de agenda quantificados | ✔ em horas-profissional e encaminhamento. ✖ duração com 2 profissionais (falta dado) |
| Limitações declaradas | ✔ §15 |
| Recomendação de validação prática | ✔ §13 |

## 15. Limitações

1. Nenhum dado de execução real.
2. Os parâmetros são todos opinião ou regra histórica.
3. Cenários sintéticos.
4. O Caso 002 não é independente.
5. Simuladores de concorrentes inacessíveis nesta rede (registrado no 021).
6. Escada, pisos, pets e obstáculos não estão modelados.
7. A duração com 2 profissionais não é calculada.
8. A transcrição manual dos valores dos pareceres pode conter erro; ela é conferível em `lab/auditoria.py`.
9. As reconstruções do Grok dependem de premissas do laboratório.

## 16. Execução e restrições

**Executado:** laboratório, auditoria, matriz, análises, relatórios, testes e o arquivo CONTINUIDADE-MARILENE.md.

**Não executado:**
- IC04;
- piloto e coleta de dados;
- acesso a simuladores;
- qualquer alteração operacional.

**A Marilene operacional permanece inalterada.** Não houve alteração em:
- produção, n8n, workflows, WhatsApp, Supabase, Railway ou repositórios;
- regras, fórmulas ou tabelas.

Também não houve commit, push, contratação, contato ou gasto.
