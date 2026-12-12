# Guia da base para o Claude e para o Conselho

Este arquivo organiza entradas para um laboratório futuro. **Não é laboratório, previsão ou autorização para iniciar implementação.** `07-base-claude.csv` é UTF-8 com BOM, separado por ponto e vírgula, decimal com ponto. IDs conectam fontes e matrizes. Célula vazia é desconhecido/não aplicável; `0` aparece somente quando sustentado pela regra descrita. Não completar a célula usando zero, média do blog ou valor histórico da Marilene.

| Família | Como interpretar |
|---|---|
| `A…` remuneração | Preço da cliente, quando conhecido, e valor da profissional são campos distintos na matriz A. Cada caso histórico preserva data, geografia e remuneração declarada; não trate valor publicado, preferência ou regulamento como amostra contemporânea. |
| `C…` preços | Combinar apenas ofertas comparáveis no mesmo escopo. Nenhuma é preço final confirmado. As linhas `MC…` mantêm a matriz de mercado anterior; `MX…`, os adicionais anteriores. Resultados parciais com `8+` ou piso anunciado não são totais do serviço. |
| `E…` custos | Valores unitários de fontes comerciais, com moeda/denominador. Percorrer notas para variantes, elegibilidade, discretos versus limites e cobranças que não se acumulam. Percentual vem em pontos percentuais (3.99 = 3,99%, não 399%). Valores de promoção e de operação madura não são intercambiáveis. |
| `K…` parâmetros ausentes | Entradas reservadas para coleta e reconciliação. Não imputar. O cálculo econômico precisa guardar denominadores e evitar duplicações, especialmente custos por profissional/mês, por lote e por pedido. |

**Regra de modelagem sugerida, sem executar:** mantenha uma ficha por tentativa, uma por serviço efetivamente concluído, um ledger por pagamento e repasse e uma ficha mensal de estrutura. Discrimine avulsa/recorrente, modalidade, equipe, região, materiais e extras. Compare em paralelo caixa e custo econômico do piloto com operação madura e delegável. Alocar retenção/CAC por coorte e capacidade de trabalho por hora produtiva, registrando cobertura e pausas. Modelar resistência a choque (taxa, contribuição e cancelamento), nunca prever volume com composição sintética. Para custeio em USD, use moeda efetiva de cobrança, câmbio de liquidação ou cenário explícito e spread/impostos em campos separados.

**Prevalência entre insumos:** o `03` sintetiza mercado e guarda notas; os CSVs com prefixo `03a` e `03b` preservam os dados originais da coleta de SP. Para preço por modalidade use a linha específica, não o sumário. Para condições atuais, confira documentos de origem; para rastreio, ver manifesto do pacote e do ZIP anterior. Os comprovantes novos são excertos documentais públicos; os arquivos antigos preservados são o ZIP de mercado e os pareceres recebidos.
