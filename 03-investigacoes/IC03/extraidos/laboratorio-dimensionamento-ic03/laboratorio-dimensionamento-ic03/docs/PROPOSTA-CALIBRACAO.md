# Proposta de calibração futura — IC03

Esta é **somente uma proposta. Nada foi implementado, coletado ou alterado.** Nenhum dado foi inventado e não há aprendizado automático.

## 1. Parâmetros versionados e configuráveis

- **Onde ficam:** todos os parâmetros estão em `config/modelos-v1.json` (versão `IC03-v1.0`). O código (`lab/dimlab.py`) não contém números de negócio.
- **Como versionar:** uma nova calibração gera um arquivo `modelos-v1.1.json` (ou `v2`) com:
  - campo `versao`;
  - data;
  - origem de cada parâmetro alterado: aprovado pelo fundador, medido em N atendimentos, ou hipótese;
  - referência ao conjunto de dados usado.
- **O que nunca se faz:** sobrescrever a versão anterior; ajustar parâmetros com o mesmo conjunto usado para avaliá-los.

## 2. Dados mínimos por atendimento piloto

Formato: `dados/modelo_observacoes.csv` (modelo vazio, sem dados).

O modelo já traz colunas de exemplo para LAB03-H1 e CLA02-D. Para cada modelo comparado, acrescente `estimado_<ID>_min`, `faixa_inf_<ID>_min` e `faixa_sup_<ID>_min`.

| Grupo | Campos |
|---|---|
| Identificação | id fictício ou anonimizado, data, cidade |
| Imóvel | m² informado (exato / aproximado / desconhecido), quartos, banheiros, lavabos, salas, cozinhas, áreas de serviço, varandas, pavimentos, tipo de piso, condição percebida, obstáculos e pets |
| Serviço | modalidade, frequência, extras contratados |
| Planejamento | modelo usado, minutos estimados, bloco vendido, número de profissionais, faixa de incerteza |
| Execução | horário de início e de fim por profissional, pausas, deslocamento |
| Escopo | itens contratados × itens concluídos |
| Desfecho | extensão (sim/não, minutos), término antecipado (minutos), encaminhamento ideal em retrospecto (1 / 2 / 2 dias), satisfação do cliente e da profissional (opcional) |

## 3. Métricas

Implementadas em `lab/metricas.py` e testadas **somente com 3 linhas fictícias**:

| Métrica | Definição |
|---|---|
| Erro absoluto | média e mediana de \|estimado − observado\| |
| Viés | média de (estimado − observado); % de subestimação |
| Escopo incompleto | % de atendimentos com itens não concluídos |
| Extensões e términos antecipados | frequência e minutos |
| Erro de encaminhamento de 8h | estimado ≤ 480 e observado > 480, e o caso inverso |
| Cobertura da faixa | % de observados dentro da faixa de incerteza |
| Valor da metragem | erro do modelo com m² informado × erro do mesmo modelo com m² convertido de quartos |

## 4. Protocolo sugerido [H]

- **Separação de conjuntos:** dividir as observações em calibração e teste antes de olhar os resultados.
- **Modelos comparados:**
  - pelo menos um modelo de cômodos (família D);
  - um híbrido linear (família E);
  - um residual monótono (Instinct E ou F, ou H1 corrigido);
  - a V3, como referência histórica.
- **Simplicidade:** se os erros forem equivalentes, fica o modelo mais simples (diretriz aprovada).
- **Tamanho da amostra:**
  - [H] cerca de 30 atendimentos por faixa de porte permitem detectar viés de cerca de 30 min;
  - [H] menos de 15 dão só indicação qualitativa.
  - O número exato depende da variabilidade observada, que hoje é desconhecida.
- **Escopo concluído:** a duração só vale como observação de "tempo necessário" se o escopo foi concluído. Caso contrário, deve ser marcada à parte.
- **Duas profissionais:** registrar a duração e as horas de cada uma. Não supor que a duração cai pela metade.

## 5. Decisões do fundador necessárias antes da coleta [P]

1. Quais modelos entram no piloto: recomendação em `RELATORIO-EXECUTIVO.md`.
2. Se a metragem será perguntada (recomendação: registrar quando o cliente souber, sem exigir).
3. Quem registra os horários e como.
4. Que consentimento e que anonimização se aplicam às profissionais e aos clientes. Depende de validação jurídica.
