# IC03 — Comparação v1.0 × v1.1

Arquivo completo: `resultados-v1.1/comparacao_v1.0_v1.1.csv` (1.176 linhas = 7 modelos × 28 cenários × 3 modalidades × 2 leituras).

## 1. Na base original de cada autor (só correções de regra)

Só 15 células mudam; todas se explicam pela regra de ambientes (A1).

| Modelo | Cenário | Modalidade | v1.0 → v1.1 | Motivo |
|---|---|---|---|---|
| CLA02-D | X11 (kitnet sem área de serviço) | conv. / pesada / pré | +20 / +35 / +35 | constante do autor mantém a área de serviço; sinalizado |
| CLA02-D | X17, X18 (2 salas) | conv. / pesada / pré | −35 / −61,2 / −61,2 | 2ª sala não atribuída ao autor; sinalizado |
| INS02-D/E/F | X17, X18 | convencional | −35 | ambiente adicional sem regra do autor; sinalizado |

O valor que conta cada ambiente continua disponível como variante H-LAB em `ambientes_fora_da_premissa.csv`. Exemplos, em avulsa:

| Modelo | Cenário | Literal | Variante H-LAB |
|---|---|---|---|
| CLA02-D | X17 | 426 | 468 |
| INS02-E | X17 | 449 | 484 |
| INS02-E | X18 | 586 | 621 |

## 2. Harmonizado em avulsa / primeira visita

- CLA02-D e CLA02-E: as 84 células de cada modelo × 1,2 (coeficiente do autor).
- Demais modelos: sem ajuste de frequência pelo autor.

## 3. Efeito nas contagens acima da fronteira (convencional, minutos brutos)

| Modelo, leitura | >8h | >8h30 | >9h | >9h30 | >10h |
|---|---|---|---|---|---|
| CLA02-D recorrente: v1.0 = v1.1 | 0 | 0 | 0 | 0 | 0 |
| CLA02-D avulsa: v1.0 → v1.1 | 1 → 1 | 1 → 1 | 1 → 0 | 0 | 0 |
| CLA02-E recorrente: v1.0 = v1.1 | 3 | 2 | 2 | 1 | 1 |
| CLA02-E avulsa: v1.0 = v1.1 | 6 | 6 | 5 | 3 | 3 |
| GPT02-E: v1.0 = v1.1 | 3 | 2 | 1 | 1 | 0 |
| INS02-E: v1.0 → v1.1 | 3 → 2 | 1 | 1 | 1 | 1 → 0 |
| INS02-F: v1.0 → v1.1 | 1 | 1 | 1 → 0 | 0 | 0 |
| HIST-V3: v1.0 = v1.1 | 17 | 14 | 13 | 12 | 11 |

[F] As 65 contagens publicadas pelos conselheiros conferem com a v1.0 do laboratório (`conferencia_contagens_conselho.csv`). As diferenças na v1.1 vêm só de X17/X18.

## 4. O que não mudou

- Fórmulas e coeficientes dos autores.
- Os 12 arquivos de `resultados/` da v1.0, reproduzidos byte a byte.
- Pesada e pré-mudança do Instinct: continuam AUSENTE.
