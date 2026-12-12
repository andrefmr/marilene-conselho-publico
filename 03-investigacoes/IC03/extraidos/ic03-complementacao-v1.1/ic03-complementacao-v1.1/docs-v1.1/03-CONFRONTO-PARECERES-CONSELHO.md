# IC03-v1.1 — Confronto entre os seis pareceres do Conselho e a complementação

Marcas: [F] fato verificado no laboratório · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

## 1. Acesso e regra de precedência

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

## 2. Classificação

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

## 3. Divergências técnicas relevantes, com justificativa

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

## 4. Impacto no prazo e no custo

- [F] Custo: US$ 0. Nenhuma API, contratação ou contato.
- [I] Prazo: a leitura e as correções acrescentaram entre 1h30 e 2h30 de trabalho. O tempo real é maior que o relógio do contêiner.
