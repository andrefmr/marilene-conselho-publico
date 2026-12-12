# Auditoria dos seis pareceres da Investigação 02 — IC03

Fonte: arquivo enviado pelo fundador, "Marilene_Pareceres_Investigacao_02.md".
- SHA-256 `bacb6f3f7dba2046737bb0fba5ead45d3d4464876d913afd9efa8fd15f693062`
- 2449 linhas
- O arquivo foi lido em pasta isolada e não foi alterado.

O texto original dos pareceres **não está incluído** neste pacote. Dois motivos:
1. A seção da Perplexity contém endereços temporários de armazenamento com token de acesso; aqui eles aparecem como [URL-REDIGIDA].
2. O original pertence aos autores.

Os valores declarados foram transcritos em `lab/auditoria.py` (estrutura `DECL`), com o formato de cada número.

**Como verificar:** `python3 -I lab/auditoria.py . auditoria` gera três arquivos:
- `auditoria/auditoria_matrizes.csv`: 273 comparações;
- `auditoria/auditoria_afirmacoes.csv`: 102 afirmações;
- `auditoria/grok_faixas_dos_parametros.csv`.

**Convenções**
- Nada foi corrigido em silêncio.
- A fórmula original de cada autor fica no ID `XXX02-*`.
- Onde o autor não deu fórmula fechada, o laboratório fez uma reconstrução. Ela recebe o sufixo `-R` e um campo `reconstrucao` que explica o que foi suposto.
- As letras usadas pelos autores (C, D, E...) **não** coincidem com as famílias do comando IC03. A correspondência está em `docs/CATALOGO-MODELOS.md`.

## Resumo

| Autor | Matrizes: confere / diverge / não comparável | Afirmações: confere / diverge | Natureza das divergências |
|---|---|---|---|
| Claude | 49 / 0 / 0 | 40 / 1 | Um exemplo usa premissas de banheiro inconsistentes |
| GPT Anônimo | 40 / 2 / 0 | 22 / 2 | Arredondamento ou erro aritmético pequeno (≤10 min) |
| Gemini | 49 / 0 / 0 | 5 / 1 | Conversão quartos→m² nova, sem fonte |
| Grok | 19 / 20 / 3 | 0 / 1 | Matriz A errada a partir de 120 m²; faixas D/E/F incompatíveis com os próprios parâmetros |
| Perplexity | 49 / 0 / 0 | 11 / 1 | Contagem "4 a 7 perfis" (o correto é 4 de 7) |
| Instinct | 42 / 0 / 0 | 18 / 0 | — |

[F] **Total: 22 divergências em 273 comparações de matriz e 6 em 102 afirmações.**

[F] As contagens de perfis acima de 8h declaradas por cada autor conferem com o recálculo.

[I] Coerência aritmética não é validação empírica. Os pareceres que conferem 100% continuam sendo hipóteses.

## Diferenças de condição-base (afetam qualquer comparação direta)

| Autor | Condição em que os números são dados |
|---|---|
| Claude | Limpeza **recorrente**. Avulsa vale ×1,2; pesada e pré-mudança ×1,75. |
| Instinct | Base **avulsa**. Pesada e pré-mudança não têm regra numérica definida (modalidade "indefinido"). |
| Gemini G | Fator K_estado mistura frequência e condição. A matriz original confere quando a base é tratada como avulsa (K = 1); com base recorrente surgiram 6 falsas divergências, que foram corrigidas na configuração. |
| Perplexity | Pesada ×1,5 (variante ×1,75), condição 0,9 / 1 / 1,2, recorrente 0,9. |
| GPT | O modelo E tem multiplicadores por componente. Em C, D e F a modalidade não foi definida. |
| Gemini | Em C, D, E e F a modalidade não foi definida. |
| Histórico | V3 com coeficiente interno por modalidade. V0 sem regra de pré-mudança. |

## Por autor

### Claude (CLA02-C, D, E, F, G)

**Fórmulas**
- C: linear em m² mais banheiros.
- D: apenas ambientes.
- E: fixo + quartos + banheiros + lavabos + área.
- F: faixas de área (piecewise), família G.
- G: regra de quartos com limite e blocos, família H.

Os parâmetros completos estão no catálogo.

**Origem dos parâmetros:** julgamento do autor. Nenhum foi medido.

**Escopo:** limpeza convencional recorrente; multiplicadores globais por modalidade.

**Resultados:** todos os 49 valores de matriz conferem.

**Divergência:** no exemplo "4 quartos em 90 m²", B = 8h só confere com 1 banheiro, enquanto G = 6,5h e F = 5,5h só conferem com 2 banheiros. O mesmo exemplo usa premissas diferentes.

**Ambiguidade**
- Pesada ×1,75 aplicada sobre o total, inclusive o termo fixo.
- Risco de somar extras que já estão incluídos na pesada.

**Limitações**
- O modelo G tem degraus de +30 min.
- Em C e F há coeficiente de área ≥ 3 min/m² somado a termo de banheiro, com provável dupla contagem da área sanitária.

### GPT Anônimo (GPT02-C, D, E, F)

**Fórmulas**
- C: área com expoente reduzido.
- D: ambientes.
- E: componentes com multiplicadores por componente na modalidade.
- F: potência de área mais ambientes.

**Resultados:** 40 de 42 conferem.

**Divergências na matriz F**
- P02: declarado 3h10, recalculado 3h15 (+4,6 min).
- P07: declarado 7h27, recalculado 7h17 (−9,7 min).

**Divergências em afirmações**
- Pré-mudança P03: declarado 5h23, recalculado 5h24,8.
- Pesada P06: declarado 10h06, recalculado 10h04,5.

[I] As diferenças parecem vir de arredondamento intermediário. Nenhuma muda bloco de 30 min de forma relevante, nem encaminhamento.

**Ambiguidade:** a modalidade não foi definida para C, D e F; o laboratório marca esses casos como AUSENTE em pesada.

### Gemini (GEM02-C, D, E, F, G)

**Resultados:** todos os 49 valores conferem, depois de ajustar a base de frequência do modelo G.

**Divergência:** propõe inferir a metragem pelos quartos (1q 45, 2q 65, 3q 95, 4q 150 m²) como se fosse regra automática. É conversão nova, diferente da histórica (2q 60, 3q 90), e não tem fonte. No laboratório ela é a condição C2b, tratada como hipótese.

**Limitação:** F e G têm a mesma curva base. G acrescenta só o fator K_estado, que mistura frequência e condição.

### Grok (reconstruções GRK02-C-R, D-R, E-R, F-R, G-R)

O Grok deu faixas e componentes, mas não deu fórmulas fechadas. Todas as versões do laboratório são reconstruções (`-R`).

**Divergências reais (independentes da reconstrução)**
- **Matriz A (V3 histórica):** declarou 10,5h, 13h e 17h para 120, 150 e 200 m². O correto é 11,5h, 15h (bruto 14,75) e 19h (bruto 18,92).
  - Diferença de +60 a +120 min por perfil.
  - O diagnóstico "150 ≈ 12,5h, 200 ≈ 16,7h" corresponde apenas à parcela de área (m × 5), sem o termo de banheiro que o próprio autor declara.
- **Aproximação da V0:** declarou 8–10h em P06 e 10–12h em P07. O correto é 11,25h e 14,25h.
- **Faixas D e E da tabela:** são incompatíveis com os componentes declarados pelo próprio autor. Exemplo: D em 200 m² aparece como 9–11h, mas o máximo possível com os parâmetros dele é 7,58h (`grok_faixas_dos_parametros.csv`).

**Divergências da reconstrução**

A reconstrução de F cai fora das faixas declaradas:
- P01: −30 min;
- P05: +42 min;
- P06: +97 min;
- P07: +140 min.

O modelo C não tem regra acima de 100 m²; P05–P07 ficam AUSENTE.

[I] As faixas do Grok não derivam dos parâmetros do Grok. Não devem ser usadas como números de referência.

### Perplexity (PPX02-B, C, D, E, F)

**Resultados:** todos os 49 valores conferem.

**Divergência:** "a V3 manda de 4 a 7 perfis para 2 diaristas". O correto é 4 de 7: três entre 8h e 16h e um acima de 16h (manual).

**Afirmação conferida:** a afirmação sobre E em 65 m² (245/270) confere. Ela foi sinalizada por engano numa primeira execução e corrigida para comparação com tolerância.

**Limitações**
- F não é monótono em Q: P06 = 7,75h é maior que P07 = 7,51h, e acrescentar um quarto na mesma área reduz o tempo em até 75 min.
- E tem inclinação zero abaixo da área esperada.
- Frequência e condição entram como multiplicadores independentes, com risco de duplicar o mesmo benefício.

### Instinct (INS02-C, D, E, F)

**Fórmulas (E e F)**
- Residual com área de referência: R = 45 + 20(q−1).
- Parte variável com s = 1,25.
- U = max(teto, inclinação · d).
- F acrescenta um limiar e uma segunda inclinação.

**Resultados:** todos os 42 valores e as 18 afirmações conferem.

[F] É o único residual por quartos que **não** reduz o tempo quando se acrescenta um quarto na mesma área. Atende à condição wQ ≥ c·ΔAref (25 ≥ 1,2 × 20).

**Ambiguidade:** base avulsa; pesada e pré-mudança não definidas.

## Achado estrutural transversal (não é divergência de autor)

Em modelos residuais por quartos, a área de referência cresce com o número de quartos. Se o peso do quarto for menor que o coeficiente de área vezes o salto da área de referência, **acrescentar um quarto na mesma metragem reduz o tempo.**

Recalculado com `lab/dimlab.py`, mesma área e mesmos banheiros:

| Modelo | 90 m²: 2q→3q | 120 m²: 3q→4q | 150 m²: 3q→4q |
|---|---|---|---|
| PPX02-F | −29,6 | −18,7 | −74,8 |
| PPX02-E | 0 | 0 | −30 |
| GRK02-E-R | −5 | −17,5 | −17,5 |
| LAB03-H1 (proposta do laboratório) | 0 | −30 | −30 |
| LAB03-H2 (proposta do laboratório) | −9,8 | −50,7 | −23,2 |
| INS02-E | +1 | +1 | +1 |
| CLA02-E / GPT02-E / GEM02-F | +15 | +15 | +15 |

[F] As duas hipóteses criadas pelo próprio laboratório (H1 e H2) **têm esse defeito.** Não devem seguir para validação prática sem a correção wQ ≥ c·ΔAref.
