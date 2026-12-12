# IC04-B · Bloco 1.1: resposta ao parecer do ponto de controle

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

**Preservação.** O Bloco 1 original não foi reescrito nem apagado: commits `8140eb4` e `1c69343`, arquivos `lab/fluxos.py`, `config/parametros.csv` e `resultados/*.csv`. O Bloco 1.1 acrescenta:
- registro: `config/parametros-v1.1.csv`, com 121 parâmetros, e o log `config/reclassificacoes-v1.1.csv`;
- código: `lab/registro11.py`, `motor.py`, `pagamentos.py`, `fronteiras.py`, `caixa.py` e `executar_bloco11.py`;
- testes: `testes/test_bloco11.py`;
- resultados: `resultados/bloco1.1/`.

A partir do Bloco 2, o motor oficial é `lab/motor.py`. O antigo `fluxos.py` fica só para reprodução do Bloco 1.

**Testes:** 88 de 88 aprovados (34 do Bloco 1 + 54 do Bloco 1.1), em `resultados/testes_bloco11.txt`.

| Apontamento | Avaliação | Correção ou contraponto | Testes |
|---|---|---|---|
| **01 Remuneração e preços** | Procedente | R05 vira conversão ilustrativa, sem base e proibida como âncora. A CCT só é comparada em BRL/dia (R01). R08 é grade de exploração. As fronteiras usam domínio próprio (ex.: repasse de 0 a 150), não a faixa H. C09 foi separado por duração: 250/4h, 280/6h (C09b), 330/8h (C09c). B é diretriz [P]; A e C são comparadores. Comparação só com mesma duração e escopo (Bloco 2, B02). | P01 (4) |
| **02 Monetização** | Procedente | Seis regras com denominador explícito: comissão sobre preço total, comissão sobre preço sem reembolsos, acréscimo sobre repasse, taxa fixa, híbrido e preço fechado. O motor publica comissão efetiva sobre preço, sobre serviço e sobre repasse, separadas da margem de contribuição. O desconto financiado pela Marilene preserva o repasse; financiamento pela profissional só passa com `contrafactual=True`. | P02 (9) |
| **03 Pagamentos** | Procedente | Catálogo por produto (`stripe_connect_plataforma`, `asaas_split`): o nome do produto determina todos os componentes (cobrança Pix e cartão, split, conta ativa, repasse por lote com franquia, estorno). Não há como misturar. Lacunas explícitas: F13 split Asaas, F15 transferência após franquia, F17 antecipação. Os substitutos H (F14, F16) saem marcados como "não verificados". | P03 (6) |
| **04 Registro único** | Procedente | `Cenario` não tem valores padrão e é montado só a partir do registro v1.1. Os literais 0,67 e 0,49 viraram F07b e F05b. O valor 40 virou K-RET2. A coluna `base_origem` distingue publicado, ponto médio, escolha H, derivado e regra. IDs duplicados e parâmetros substituídos geram erro. Um teste de AST impede literais econômicos no código. | P04 (8) |
| **05 Horas e dimensionamento** | Procedente | O motor separa esforço estimado, contratadas, trabalhadas, remuneradas, cobradas e comprometidas. Regras: remuneradas = max(contratadas, trabalhadas) (D05 e erro da Marilene); cobradas = contratadas, salvo ampliação de escopo pela cliente. O excesso absorvido pela Marilene é publicado. | P05 (6) |
| **06 Caixa e aquisição** | Procedente | CAC amortizado só na economia unitária. No caixa diário, a aquisição sai quando a cliente ou a profissional entra. K-CAC2 foi redefinido sem verificação (S01) nem entrevista (S03), e a qualificação soma uma vez. Cinco cenários de pico: base, cartão 100% com repasse diário, crescimento, crescimento máximo com repasse diário e choque de estorno. | P06 (3) |
| **07 Fronteiras** | Procedente: **a alegação de linearidade do Bloco 1 estava errada** para a comissão sobre o total, (1 − t) no denominador, e para os trechos (tributo ≥ 0, mínimo garantido, degraus de FTE) | Varredura do domínio mais bisseção, com todas as raízes e status (única, múltiplas, sem raiz). Domínio validado e precisão conferida. Fronteiras antes e depois da aquisição. Equilíbrio mensal inteiro com degraus e capacidade, ou "inexistente" se a contribuição for ≤ 0 ou não houver solução até o limite. | P07 (8) |
| **08 Custos e delegabilidade** | Procedente | IA e mensageria (variáveis) separadas de infraestrutura, manutenção (G11) e evolução (G15, nova). Cinco funções humanas com executor fundador, contratado ou terceiro, inclusive mistas. O caixa usa degraus de FTE para contratado e hora com fator (P13) para terceiro. Perdas em quatro categorias exclusivas (O11 a O14), com O01 e O02 substituídos; fraude e contestação (F09) são categoria própria. | P08 (5) |
| **09 Testes adicionais** | Procedente | Premissas inválidas (8 casos), inversão de sinal (4 alavancas), mínimo garantido, visita + hora, duas profissionais, tributo não negativo, mais os testes de 01 a 08. | P09 (6) |

## Contrapontos fundamentados

1. **Generalização sobre tecnologia (08).** O Bloco 1 disse "IA, mensagens e câmbio pesam pouco por serviço". A frase vale **só para o custo variável**. No ponto ilustrativo, o custo tecnológico fixo (infraestrutura, manutenção e evolução) é de cerca de R$2.988 por mês. É cerca de 17 vezes o custo variável de IA e mensagens de 100 serviços (R$1,70 por serviço). A afirmação fica restrita ao variável (teste `test_tecnologia_separada`).
2. **Ampliação de escopo sob preço fechado (05).** Quando a cliente amplia o escopo, o motor calcula as horas cobráveis. O preço fechado não muda sozinho: exige novo orçamento, e o laboratório não cobra automaticamente. Ver `resultados/bloco1.1/horas_e_dimensionamento.csv`.
3. **Economia delegável sem degraus × caixa com degraus.** A conta econômica precifica a hora de substituição de forma contínua. O caixa da operação delegada, com executores contratados, usa degraus de FTE. As duas leituras são publicadas porque respondem a perguntas diferentes.

## Resultados ilustrativos do Bloco 1.1 (ponto H, não proposta)

Preço fechado de R$205 por 4h, repasse de R$30/h, registro base:
- Repasse máximo: R$40,49/h antes da aquisição e **R$33,73/h** depois dela.
- Preço mínimo com R$30/h: R$161,92 antes e **R$189,67** depois da aquisição.
- Comissão mínima sobre o preço sem reembolsos: 16,2% antes e 29,8% depois da aquisição. Sobre o preço total: 26,8% depois.
- CAC máximo da cliente: R$133.
- **Equilíbrio mensal**, em serviços por mês, sempre "se existisse essa demanda":
  - 46, com o fundador executando tudo (caixa);
  - 75, com a tecnologia terceirizada;
  - 337, com atendimento e gestão contratados em degraus de FTE;
  - **544** na conta econômica delegável.
- **Pico de caixa** com 100 serviços por mês: de R$3,9 mil (Pix 80%, repasse semanal) a R$19,7 mil (cartão 100%, repasse diário). Com choque de estorno de 10%: R$6,0 mil.

## Lacunas novas ou decisões estratégicas

[F] Nenhuma lacuna impeditiva nova e nenhuma decisão estratégica necessária para iniciar o Bloco 2. Pela autorização, a continuidade para o Bloco 2 é automática.

[L] Seguem abertas e são tratadas por sensibilidade:
- F13, F15 e F17 (custos de pagamento não verificados);
- a escolha do produto de pagamento, que não é homologada.
