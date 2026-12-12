# Análise de sensibilidade — IC03

Todos os números saem de `lab/executar.py`. Os arquivos estão em `resultados/`.

**Importante:** sensibilidade mostra como cada fórmula **se comporta**. Não mostra se ela **acerta**.

## 1. Continuidade (`continuidade.csv`)

A metragem varia de 20 a 300 m², de 1 em 1 m², em 3 configurações.

| Comportamento | Modelos |
|---|---|
| Degraus de +60 min a cada 20 m² (10 descontinuidades) | HIST-V0 |
| Degraus de +30 min a cada 20 m² | CLA02-G |
| Saltos de ~35–58 min nos cortes de porte (77 e 113 m² em 3q2b) | LAB03-H2 |
| Inclinação zero abaixo da área esperada | PPX02-E, PPX02-F |
| Contínuos | Os demais. Inclinação de 1,0 a 1,2 min/m² nos híbridos; 2,5 a 5 min/m² nos de metragem. |

[F] **A V3 acrescenta 5 min por m² em qualquer faixa.** Entre 20 e 300 m² ela troca de bloco de 30 min 46 vezes.

## 2. Efeitos marginais (`sensibilidade_marginal.csv`)

Variações aplicadas a partir de P03 a P07: +10 m², +1 quarto, +1 banheiro, +1 lavabo e outras.

| Modelo | +10 m² | +1 banheiro |
|---|---|---|
| V3 | +50 min | +45 min |
| CLA02-E / INS02-E | +12 min | +40 min |
| LAB03-H1 | +10 min | +43,75 min |

**+1 quarto na mesma área:** pode ser **negativo** nos residuais por quartos. Ver a tabela em `AUDITORIA-PARECERES.md`.

## 3. Erro de entrada do cliente (`erro_informacao.csv`)

Média do erro absoluto em minutos, em P03 a P07.

| Erro | V3 | CLA02-E | GPT02-E | INS02-E | PPX02-E | LAB03-H1 | CLA02-D (sem m²) |
|---|---|---|---|---|---|---|---|
| m ±10% | 62,5 | 15 | 13,8 | 15 | 12,5 | 12,5 | 0 |
| m ±20% | 125 | 30 | 27,5 | 30 | 25 | 25 | 0 |
| banheiro ±1 | 45 | 40 | 35 | 40 | 45 | 43,8 | 45 |
| lavabo declarado como banheiro | 0 | 25 | 20 | 20 | 25 | 28,2 | 30 |
| lavabo omitido | 45 | 15 | 15 | 20 | 20 | 15,5 | 15 |

[I] **Nos híbridos, errar 20% da metragem custa menos que errar um banheiro.**

[I] **Na V3 ocorre o contrário: errar 20% da metragem custa até 200 min e muda o encaminhamento em 2 de 5 perfis.**

## 4. Elasticidade dos parâmetros (`elasticidade_parametros.csv`)

Cada parâmetro foi variado em ±20%, isoladamente. A tabela mostra a amplitude em P05 do parâmetro mais influente.

| Tipo | Parâmetro dominante | Amplitude (% da base) |
|---|---|---|
| V3, PPX02-B/C | coeficiente de área | 32–35% |
| Metragem (CLA/GPT/GEM/INS C) | m | 27–37% |
| Híbridos lineares (CLA/GPT/GEM E) | m | 15–21% |
| Ambientes (D) | quartos, fixo ou banheiro | 11–15% |
| Residuais (PPX E/F, LAB H1/H2) | termo fixo | 13–15% |
| Residuais Instinct (E/F) | banheiro | ~10% |

[I] **Quanto mais o modelo depende de área, mais o resultado depende de um único coeficiente que ninguém mediu.**

[I] **Nos modelos por cômodos, a incerteza se espalha entre vários parâmetros menores.**

## 5. Sobreposição e dupla contagem (`sobreposicao.csv`)

Os sinais foram detectados por regra automática, de forma conservadora:
- **Coeficiente de área ≥ 3 min/m² somado a um termo de banheiro:** provável dupla contagem da área sanitária. Ocorre em V3, CLA02-C/F, GRK C/F e PPX B/C.
- **Lavabo contado como banheiro completo (+45):** V3, V0, PPX B/C.
- **Modalidade como multiplicador global:** extras que já fazem parte da pesada não devem ser somados de novo. Isso não está resolvido em nenhum parecer.
- **Frequência e condição como multiplicadores independentes:** risco de aplicar duas vezes o mesmo benefício (PPX D/E).
- **Gemini G:** K_estado mistura frequência e condição.

## 6. Parâmetros arbitrários

Todos os parâmetros são arbitrários no sentido estrito: nenhum foi medido. Alguns pesam mais que os outros:
- os cortes de área de referência por quartos (45/60/90/150);
- o multiplicador de pesada (1,5 a 1,75);
- o desconto de recorrência (0,8 a 0,9);
- o fator s do Instinct (1,25).

## 7. Com e sem metragem

Esta comparação está em `ANALISE-INFORMACAO-INCOMPLETA.md`.

## 8. Relatório de BH (Caso 002)

O Caso 002 serviu para calibrar vários modelos. Por isso **não pode servir também como prova**.

O laboratório não usa esse caso como evidência de acerto.
