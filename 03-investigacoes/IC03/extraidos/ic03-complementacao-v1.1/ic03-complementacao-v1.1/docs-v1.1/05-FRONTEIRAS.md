# IC03-v1.1 — As cinco fronteiras de duração (§6, D04)

Marcas: [F] fato · [I] inferência · [H] hipótese · H-LAB = hipótese do laboratório.

8h continua a referência provisória (D04). 8h30, 9h, 9h30 e 10h são **analíticas**: nenhuma foi homologada.

## 1. Quatro grandezas, separadas

| Grandeza | Onde está |
|---|---|
| Esforço total (horas-profissional) | saída dos modelos: `matriz_consolidada_v1.1.csv` |
| Duração do atendimento | `duas_profissionais_e_dois_dias.csv` (divisão igual e sobrecarga são H-LAB) |
| Trabalho diário individual | idem e `combinacoes_diarias.csv` |
| Tempo total comprometido (trabalho + pausas + deslocamentos) | `combinacoes_diarias.csv` (H-LAB) |

## 2. Cenários acima de cada fronteira (minutos brutos, 28 cenários)

| Modelo | Modalidade, frequência | >8h | >8h30 | >9h | >9h30 | >10h |
|---|---|---|---|---|---|---|
| HIST-V3 (controle) | convencional | 17 | 14 | 13 | 12 | 11 |
| CLA02-D | convencional recorrente | 0 | 0 | 0 | 0 | 0 |
| CLA02-D | convencional avulsa | 1 | 1 | 0 | 0 | 0 |
| CLA02-E | convencional recorrente | 3 | 2 | 2 | 1 | 1 |
| CLA02-E | convencional avulsa | 6 | 6 | 5 | 3 | 3 |
| GPT02-E | convencional | 3 | 2 | 1 | 1 | 0 |
| INS02-D | convencional | 0 | 0 | 0 | 0 | 0 |
| INS02-E | convencional | 2 | 1 | 1 | 1 | 0 |
| INS02-F | convencional | 1 | 1 | 0 | 0 | 0 |
| HIST-V3 | pesada / pré | 23 | 23 | 21 | 20 | 20 |
| CLA02-D | pesada recorrente / avulsa | 16 / 22 | 14 / 18 | 10 / 18 | 7 / 16 | 6 / 14 |
| CLA02-E | pesada recorrente / avulsa | 19 / 23 | 15 / 22 | 13 / 20 | 12 / 20 | 10 / 16 |
| GPT02-E | pesada | 10 | 7 | 6 | 6 | 6 |
| GPT02-E | pré-mudança | 8 | 6 | 6 | 6 | 4 |
| INS02-D/E/F | pesada / pré | AUSENTE | | | | |

Arquivos:

- `fronteiras_resumo.csv`: 210 linhas. Por modelo × modalidade × frequência × fronteira, traz as classes individual / requer divisão / acima de 2L em três versões (bruto, bloco de 30 e hora inteira), a faixa do autor em três estados e as mudanças por arredondamento.
- `fronteiras_matriz_convencional_avulsa.csv`: menor fronteira em que cada cenário cabe para uma profissional.

### Leitura

- [F] Na convencional, os candidatos quase não tocam as fronteiras: no máximo 6 de 28 cenários, e todos com 150 m² ou mais, ou casas.
- [F] A pesada concentra o efeito. Lá, a escolha do multiplicador e da composição com o ×1,2 pesa tanto quanto mover a fronteira de 8h para 10h.
- [F] Bloco de 30 min: nenhuma mudança de classe. Hora inteira: mudanças só em 8h30 e 9h30 (até 4 por modelo na pesada).
- [F] Faixa do autor em 8h (convencional avulsa), em casos inteiramente abaixo / cruza / inteiramente acima:

  | Modelo | Abaixo | Cruza | Acima |
  |---|---|---|---|
  | CLA02-D | 22 | 6 | 0 |
  | CLA02-E | 18 | 6 | 4 |
  | GPT02-E | 22 | 6 | 0 |
  | INS02-D | 28 | 0 | 0 |
  | INS02-E | 25 | 2 | 1 |
  | INS02-F | 26 | 1 | 1 |

  A faixa do autor não é intervalo estatístico.

## 3. Duas profissionais e dois dias (sem supor metade)

- Duas profissionais no mesmo dia:
  - horas-profissional × (1 + sobrecarga);
  - sobrecarga de 0, 10 ou 25% (H-LAB);
  - duração = maior carga individual; o laboratório supõe divisão igual (H-LAB), e um desequilíbrio aumenta a duração.
- Uma profissional em dois dias: + 15 ou + 30 min por visita adicional (H-LAB; o Instinct usa 15 min fixos por visita).
- Exige uma só pessoa na região e dois acessos ao imóvel.
- [L] Não há dado de eficiência de equipe.

## 4. Combinações diárias (`combinacoes_diarias.csv`, 135 linhas)

Hipóteses H-LAB:

- deslocamento entre atendimentos de 30, 60 ou 90 min;
- pausa de 0, 30 ou 60 min;
- trajeto casa–trabalho (ida e volta) de 0, 60 ou 120 min.

| Combinação | Trabalho | Tempo comprometido (desloc. 30, pausa 30, trajeto 60) | Idem (60/60/120) |
|---|---|---|---|
| 4h + 4h | 8h | 10h | 12h |
| 4h + 4h30 | 8h30 | 10h30 | 12h30 |
| 4h30 + 4h30 | 9h | 11h | 13h |
| 4h + 5h | 9h | 11h | 13h |
| 5h + 5h | 10h | 12h | 14h |

[I] Dois atendimentos comprometem mais tempo que um único atendimento com a mesma carga, e um atraso no primeiro afeta o segundo.

**Encaixe em meio período** (`encaixe_meio_periodo.csv`): cenários com bloco de até 4h, 4h30 ou 5h, por modelo. São contagens sintéticas, não proporção de pedidos.

## 5. Fatores que nenhuma fronteira resolve sozinha

- Autonomia e disponibilidade de cada profissional.
- Deslocamento real e pausas.
- Remuneração (fora do escopo).
- Qualidade em jornadas longas e segurança: a literatura citada pelos conselheiros é de vários setores, não de limpeza residencial.
- Validação jurídica: LC 150/2015, EC 141/2026 e eSocial, citados pelos conselheiros. Nada aqui é parecer jurídico.
