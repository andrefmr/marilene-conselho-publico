# IC03-v1.1 — Inconsistências encontradas e correções

Marcas: [F] fato verificado · [I] inferência · [H] hipótese · [L] lacuna.

## Regras desta revisão

- A v1.0 está preservada: `config/modelos-v1.json`, `resultados/`, `auditoria/` e `docs/`.
- `executar.py` com a configuração v1.0 reproduz os 12 arquivos de `resultados/` byte a byte; isso é testado.
- Nenhuma mudança silenciosa: todo comportamento novo é ligado por campo explícito em `config/modelos-v1.1.json` e aparece nas sinalizações de cada linha.
- Nenhum coeficiente foi recalibrado nem atribuído a um autor.
- "Defeito demonstrado" significa reproduzido pelo laboratório. "Hipotético" significa possível, mas não observado com os parâmetros do autor.

## A. Defeitos demonstrados, corrigidos na v1.1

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

## B. Fragilidades hipotéticas ou demonstradas por sensibilidade (documentadas, sem mudança de fórmula)

| # | Item | Evidência |
|---|---|---|
| B1 | Monotonicidade do Instinct E/F depende de 25 ≥ 1,2 × 20 (margem de 1 min por quarto). | [F] Com os parâmetros do autor, 0 violações. Com ±20%: violações em Q de até −4,0 min; na combinação adversa, −14,6 (`auditoria_monotonicidade_sob_variacao.csv`). Claude, GPT e INS02-D: nenhuma. |
| B2 | Estúdio no Instinct: R usa 1 quarto (convenção do laboratório). | [F] Com R literal de 25 m², X11 fica +24 min; o bloco não muda (piso de 3h). |
| B3 | Composição pesada × avulsa do Claude (1,75 × 1,2 = 2,1). | [F] CLA02-E acima de 8h: 19 (sem ×1,2) contra 23 (com). Faixa do autor 1,5–2,0: 13 a 22 em base recorrente. Pendência P-13. |
| B4 | Margem implícita do arredondamento. | [F] 11 a 16 min no bloco de 30; 25 a 33 min na hora inteira (`margem_arredondamento.csv`). |
| B5 | INS02-E é algebricamente um híbrido linear: 90 + 1,2m + 1·Q + 40B + 20L, quando m > 20Q − 25. | [F] Confere. Os candidatos são correlacionados. |
| B6 | Piso de 3h decide o resultado em imóveis pequenos. | [F] Até 3 de 28 cenários por modelo. O piso é regra comercial, não esforço. |

## C. Erros de documentação da v1.0 (preservados; corrigidos aqui por errata)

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

## D. Itens sem correção possível nesta etapa (pendências)

- Validade empírica de qualquer coeficiente: nenhuma medição real.
- Pesada e pré-mudança do Instinct: o autor não definiu (AUSENTE).
- Sobrecarga de duas profissionais e deslocamento real: H-LAB.
- Área típica de 4 quartos (105 contra 150 m²): sem fonte.
- Matriz de escopo pesada × extras: decisão de produto.
- Validação jurídica das fronteiras (LC 150/2015, EC 141/2026 e outras): pendente.
- Duas células do PPX02-E (modelo arquivado) não reproduzidas por um conselheiro.

## E. Situação dos testes

- [F] `tests/test_v11.py`: 46 verificações, `FALHAS: 0`. Inclui âncoras dos textos originais, propriedades, domínio, métricas fictícias, reprodutibilidade da v1.1 e da v1.0, e um meta-teste de falha (código de saída 1).
- [F] `tests/test_lab.py` (v1.0): 15 verificações, `FALHAS: 0`.
- Nenhum teste falhou na versão entregue.
- Durante o trabalho, um teste falhou de forma legítima: a âncora do kitnet estava errada no teste (120). O valor correto é 140 = 15 + 35 + 50 + 40. Corrigi a âncora do teste, não o motor.
