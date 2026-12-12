# Matriz experimental — IC03

Arquivo: `dados/cenarios.csv`, com 28 cenários: os 7 originais do comando (P01–P07) e 21 ampliações (X01–X21).

Resultados completos estão em `resultados/resultados_modelos.csv`: 2688 linhas = 32 modelos × 28 cenários × 3 modalidades.

O resumo legível dos 7 originais está em `resultados/MATRIZ-ORIGINAIS-CONVENCIONAL.md`, em horas brutas.

## Por que cada grupo existe

| Grupo | Cenários | Pergunta que isola |
|---|---|---|
| Originais | P01–P07 | Reprodução dos números dos pareceres. P03 tem a configuração do Caso 002 (BH). |
| Mesma área, configuração diferente | X01–X04 (90 m²) | Quanto pesa cada cômodo quando a área não muda. Expõe o defeito de monotonicidade dos residuais por quartos. |
| Mesma configuração, área diferente | X05–X07 (2q/1b/1L, 50–100 m²); X08–X10 (3q/2b, 70–130 m²) | Quanto pesa a área quando os cômodos não mudam. Separa os modelos "por cômodos" dos modelos "por área". |
| Compactos | X11 (kitnet 22 m², Q = 0), X12 | Piso de 3h e tratamento de quarto = 0. |
| Grande com poucos ambientes | X13 (loft 120 m², 1q), X14 | Onde a área deveria importar mais que os cômodos. |
| Pequeno com muitos banheiros | X15, X16 | Peso dos sanitários; risco de dupla contagem com a área. |
| Casas de 2 pavimentos | X17, X18 | Domínio fora do testado pelos autores. Escada e segunda sala **não modeladas**: os resultados são limite inferior. |
| Fronteira de 8h | X19–X21 | Casos próximos de 480 min em vários modelos e acima de 200 m². |

## Variáveis por cenário

Cada cenário registra:
- m², quartos, banheiros, lavabos;
- salas, cozinhas, áreas de serviço, pavimentos;
- justificativa.

Salas, cozinhas, áreas de serviço e pavimentos são registrados, mas **nenhum modelo dos pareceres usa essas variáveis**. Ficam como lacuna de escopo, ver §7 do relatório consolidado.

## Modalidades e condições aplicadas

**Modalidades:** convencional, pesada, pré-mudança. Cada autor tem a sua regra. Quando o autor não definiu a modalidade, o resultado é AUSENTE, e não zero.

**Frequência:** relativa à base de cada autor, informada no campo `base_frequencia` da configuração.

**Extras** (`resultados/extras.csv`, 960 linhas):
- geladeira, fogão/forno, armários, janelas, varanda;
- passadoria pequena e grande;
- combinações.

Os tempos dos extras são os históricos. As faixas do conselho também estão registradas em `config/modelos-v1.json` → `extras_min`.

## Limitações da matriz

- Os cenários são **sintéticos**. Nenhum corresponde a um atendimento medido, exceto a configuração de P03, que coincide com o Caso 002.
- O Caso 002 foi usado por vários autores para calibrar. Por isso não é teste independente.
- Condição do imóvel, pisos, obstáculos, pets e objetos não têm escala definida em nenhum parecer. A condição aparece apenas como multiplicador nos modelos que a definiram.
