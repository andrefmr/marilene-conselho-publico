# IC04-B · Inventário e harmonização dos materiais (Bloco 1)

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

## 1. Integridade dos pacotes de entrada

- [F] Os três pacotes conferem com `04-investigacoes/MANIFESTO.sha256`. Foram extraídos fora do repositório, em diretórios isolados, com Python `-I`. Nenhum original foi alterado.

| Pacote | Arquivos | Manifesto interno |
|---|---|---|
| IC03 original | 38 + manifesto | 38/38 conferem |
| IC03 v1.1 | 79 + manifesto | 79/79 conferem |
| IC04-A | 47 + manifesto | 47/47 conferem |
| Zip de mercado aninhado (IC04-A) | 104 + manifesto | 104/104 conferem |

- [F] Nenhum caminho perigoso, link ou dispositivo nos pacotes (`resultados/inventario_arquivos.csv`).
- [L] As 91 imagens do zip aninhado estão marcadas como não inspecionadas. 88 delas nunca foram vistas individualmente. Não se declara ausência absoluta de dados sensíveis nelas.

## 2. Base da IC04-A (`07-base-claude.csv`)

- [F] 390 linhas: A 34 · C 19 · D 10 · E 51 · K 13 · M 263.
- As classes originais estão preservadas linha a linha em `resultados/inventario_base_ic04a.csv` (testado).

| Família | F | D | I | L |
|---|---|---|---|---|
| A remuneração | 15 | 12 | 2 | 5 |
| C preços | 7 | 7 | 3 | 2 |
| D monetização | 5 | 1 | 3 | 1 |
| E custos | 33 | 2 | 1 | 15 |
| K ausentes | — | — | — | 13 |
| M mercado | 108 | — | — | 155 |

- [F] 77 linhas da IC04-A alimentam o registro da IC04-B, com a ligação na coluna `parametros_ic04b`.
- [F] Os 13 K continuam vazios (não imputados), e as 155 linhas M sem valor continuam L.
- [F] As URLs de origem não foram copiadas, porque anúncios individuais podem identificar pessoas. A rastreabilidade fica pelo id no pacote original. Nenhuma URL tinha padrão de URL assinada (coluna `fonte_parece_assinada`).

## 3. Insumos da IC03 v1.1

- [H] Esforço menor, intermediário e maior de 28 cenários × 3 modalidades × 2 frequências (168 linhas). São resultados de modelos dos autores, não medições.
- [F] Premissas P-01 a P-16 inventariadas (`resultados/inventario_premissas_ic03.csv`).
- **Decisões pendentes, sem decisão tomada aqui:** P-13, P-15, matriz pesada × extras, validação jurídica das fronteiras e domínio do cálculo automático [P].
- [F] Decisões aprovadas e respeitadas:
  - D05: o término antecipado com escopo e qualidade não reduz a remuneração;
  - D07: não escolher fórmula por margem;
  - a comissão histórica de 5% não é restrição.

## 4. Registro único de parâmetros

`config/parametros.csv` tem 91 parâmetros:

| Classe | Quantidade | Tipo | Quantidade |
|---|---|---|---|
| F | 24 | dado_fonte | 25 |
| D | 2 | derivado | 6 |
| I | 6 | regra | 6 |
| H | 56 | faixa_hipotetica | 51 |
| L | 3 | lacuna_sem_valor | 3 |

- Reclassificações e transformações registradas em `config/reclassificacoes.csv`. Exemplo: R06 e R07 passam de D para I, porque a hora sai de uma divisão sobre um valor declarado.

## 5. Harmonização de unidades

Tabela em `resultados/unidades_harmonizadas.csv`:
- hora trabalhada (bloco contratado, D05) e hora comprometida, sempre maior ou igual à trabalhada;
- bloco de 30 min;
- horas-profissional (duas profissionais não dividem o tempo, T05);
- serviço concluído ≠ tentativa;
- mês = 52/12 semanas;
- profissional ativa;
- repasse = lote;
- mensagem faturável;
- tokens por milhão;
- USD → BRL em três campos;
- % em pontos.

## 6. Ponte entre o esforço da IC03 e as durações e preços da IC04-A

`resultados/ponte_esforco_duracao.csv` (60 linhas) cobre os perfis P01 a P07. As configurações de cômodos coincidem com os perfis de tela.

- [I] **Convencional compacta (P01 e P02, 30 a 45 m²):**
  - quase todos os blocos de tela são de 4h, acima do esforço maior da IC03 (3,8h);
  - a Contrataly vende 3h, dentro da faixa no P01 e abaixo dela no P02;
  - o bloco vendido no imóvel pequeno carrega folga, ou a IC03 está na ponta baixa. Os dados não separam as duas explicações.
- [I] **Convencional média e grande (P04 a P07, 90 a 200 m²):**
  - Contrataly e Donamaid ficam dentro da faixa da IC03;
  - Maria Brasileira, SOS e Diarista Estrela vendem 8h, ou 16h-profissional com duas pessoas, acima da faixa.
- [I] **Pesada e pré-mudança:**
  - as horas de tela da Contrataly (7,5h a 14h-profissional) ficam acima da faixa da IC03;
  - a Donamaid trava em 8h e não dá o total. Continua L.
- [I] **Preço por hora-profissional de tela, convencional:** de R$30,62 (SOS, 8h) a R$56,19 (Maria Brasileira, 4h). Cai com a duração, o que leva ao achado do item 7.
- Circularidade: CLA02-D é a fórmula da Donamaid, então coincidências com ela não validam a IC03.

## 7. Achado estrutural: o preço de tela tem parte fixa por visita

Ajuste `preço = fixo + marginal × horas` por fornecedor (convencional, uma profissional, `resultados/estrutura_preco_tela.csv`). Tudo [I]:

| Fornecedor | Fixo implícito | Marginal por hora | Resíduo máximo |
|---|---|---|---|
| Donamaid | R$104,90 | R$23,00 | R$0,00 (exato também em 1h e 2h) |
| Contrataly | R$55,50 | R$28,84 | R$1,87 |
| SOS Diaristas | R$75,83 | R$21,25 | R$1,67 |
| Maria Brasileira | R$170,50 | R$13,12 | R$3,50 |
| Diarista Estrela | R$148,33 | R$12,50 | R$3,33 |

- [I] **A hora adicional custa à cliente entre R$12,50 e R$28,84** em todos os fornecedores. É menos que a faixa de repasse por hora em análise (R08: R$25 a R$45) somada a taxas e custos.
- [I] Consequência para o Bloco 2: **remunerar por hora e cobrar como o mercado comprime a contribuição justamente nos serviços longos.** Isso ocorre se a parte fixa por visita (transporte, taxa, risco) não for tratada à parte.
- [H] Preço e repasse precisam ser modelados como componente por visita mais componente por hora, e não como valor proporcional.
- [L] São preços de tela, poucas observações, não preço final nem custo.
