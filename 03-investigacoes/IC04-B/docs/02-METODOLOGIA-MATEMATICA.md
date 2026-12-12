# IC04-B · Metodologia matemática (Bloco 1)

Classes: [F] fato · [D] declaração · [I] inferência · [H] hipótese de simulação · [L] lacuna · [P] decisão do fundador.

Nada aqui é preço, repasse, taxa, margem ou fórmula de dimensionamento homologados. As fórmulas descrevem **como** o laboratório vai calcular. Os valores entram pelo registro único `config/parametros.csv`.

## 1. Princípios

1. **Determinístico.** Sem probabilidades sem base empírica. Faixas mínimo/base/máximo não são intervalos estatísticos.
2. **Registro único.** Todo parâmetro tem id, unidade, mínimo, base, máximo, classe, tipo, origem, justificativa, contexto e limitações. Toda reclassificação fica em `config/reclassificacoes.csv`.
3. **Vazio ≠ zero.** Célula vazia é desconhecida. Lacuna (L) não recebe valor; quando o cálculo precisa de um número, cria-se um parâmetro H separado, e a lacuna original continua L.
4. **Dinheiro em `Decimal`**, arredondado a centavos só na saída.
5. **Duas contas** (regra do autor da IC04-A):
   - **caixa do piloto:** só desembolsos. As horas do fundador entram como memória econômica, sem saída de caixa;
   - **economia delegável:** todas as horas são precificadas como substituição, e as horas do fundador ficam em zero.
   - As horas humanas são as mesmas nas duas contas. Nunca se soma fundador e substituto na mesma tarefa.
6. **Uma variável por vez** na sensibilidade, quatro cenários nomeados no Bloco 3, sem fatorial completo.

## 2. Cadeia de valores de um serviço

Notação por serviço concluído (BRL). Percentuais em pontos (20 = 20%).

| Símbolo | Significado | Parâmetros |
|---|---|---|
| `Hp` | horas-profissional pagas (bloco contratado) | T01, T03, T05 |
| `n` | profissionais no serviço | — |
| `r` | repasse por hora | R08 |
| `a` | parte fixa por visita e por profissional, se houver | — |
| `Vp = r·Hp + a·n` | valor devido à profissional | — |
| `Rb` | reembolsos pagos pela cliente (ex.: transporte × n) | R09 |
| `P` | preço de lista | C07 a C09, M01, M02 |
| `d`, `φ` | desconto (%) e fração financiada pela Marilene | M03 |
| `G` | gorjeta | — |

**Regras de preço (monetização):**
- percentual sobre o total: `P = (Vp + Rb) / (1 − t)`;
- percentual sobre o serviço: `P = Vp·(1 + t) + Rb`;
- taxa fixa: `P = Vp + Rb + f`;
- preço fechado: `P` dado, e a receita é o resíduo.

**Ledger:**
- desconto `Dsc = d·P`, com `Dm = φ·Dsc` (Marilene) e `Dp = (1 − φ)·Dsc` (profissional);
- cliente paga `C = P − Dsc + G`;
- repasse `R = Vp − Dp`;
- receita econômica da Marilene `Rm = P − Vp − Rb − Dm`.

**Conservação (testada):** `C = R + Rb + G + Rm`, exata.

## 3. Custos variáveis por serviço

| Componente | Fórmula | Regra contra dupla contagem |
|---|---|---|
| Processamento | `π·c_pix(C) + (1 − π)·(C·k_cartão + fixo)` | uma vez por cobrança, sobre `C` |
| Repasse | `(R + Rb + G)·k_rep + n·fixo_lote / serviços_por_lote + n·conta_mês / serviços_prof_mês` | por lote e por conta ativa, nunca por serviço |
| Contestação e fraude | `C·k_perda` | perda líquida, um rótulo por evento |
| Mensageria | `msgs·USD·câmbio·(1 + spread)·(1 + IOF)` | câmbio, spread e IOF em campos separados |
| IA | `(tokens_ent·p_ent + tokens_saída·p_saída)/10⁶ ·` conversão | inclui conversas sem conversão |
| Exceções | `inc·perda_líquida` | cada evento pago ou recuperado uma vez |
| Horas humanas | `(min_suporte + inc·min_exceção)/60 · custo_h` | mesmas horas nas duas contas |
| Tributos | `alíquota · base`, com `base = Rm` (T-A) ou `C − G` (T-B) | o split não define a base (item A) |

- **Contribuição econômica:** `CE = Rm − Σ custos variáveis`.
- **Contribuição de caixa do piloto:** `CC = CE + custo humano executado pelo fundador`.
- **Contribuição após aquisição (nível 2):** `CA = CE − CAC_cliente / serviços_por_cliente − n·CAC_prof / serviços_na_vida_da_prof`.

**Teste de dois caminhos:** `CE = C − R − Rb − G − Σ custos`, igual a `Rm − Σ custos`. Isso garante que o repasse não é subtraído duas vezes.

## 4. Profissional: bruto, líquido e horas

- bruto `= (R + Rb + G)/n`;
- custos próprios `=` transporte do dia rateado por visita `+` alimentação/visitas `+` materiais `+` tributo próprio mensal ÷ serviços no mês;
- líquido `=` bruto − custos próprios.
- hora trabalhada `= Hp/n`, isto é, o bloco contratado. Pela D05, o término antecipado com escopo e qualidade não reduz o pagamento.
- hora comprometida `= Hp/n + (deslocamento_dia/visitas + administrativo)/60`, sempre ≥ hora trabalhada.
- Indicadores: **líquido/h trabalhada** e **líquido/h comprometida**.

Comparação com outros regimes, sem igualá-los:
- emprego formal: piso, 13º, férias, FGTS e estabilidade;
- plataformas: taxas e penalidades.

O piso convertido em hora (R04 = R$9,83/h) é só um comparador.

## 5. Mês, equilíbrio e caixa

- fixos econômicos `=` tecnologia (USD convertido) `+` contabilidade `+` jurídico `+` seguro `+ h_manut·c_téc + h_gestão·c_gestão`;
- fixos de caixa do piloto: os mesmos, sem as horas executadas pelo fundador;
- resultado `= N·CA − fixos`;
- **volume de equilíbrio** `N* = fixos / CA`, definido só se `CA > 0`. Com `CA ≤ 0`, o equilíbrio não existe e a escala piora o resultado. Ambos os casos são testados.
- **capital de giro** `≈ (N/30)·(R + Rb + G)·max(0, prazo_recebimento − prazo_médio_repasse)`, em que:
  - `prazo_recebimento = π·dias_pix + (1 − π)·dias_cartão`;
  - `prazo_médio_repasse ≈ 30/(2·repasses_mês)`.
  - Reserva de contingência: W01 meses de fixos.

## 6. Fronteiras algébricas (Bloco 3)

`CE` é linear em `r`, `P`, `t`, `f`, minutos de suporte, incidência e perda, desde que a base tributária fique positiva. Por isso, cada fronteira sai de uma raiz linear, com a linearidade verificada no ponto médio e a raiz conferida (`fronteira_linear`):
- **repasse máximo por hora:** `r*` tal que `CE(r*) = 0`, dado `P`;
- **preço mínimo:** `P*` tal que `CE(P*) = 0`, dado `r`;
- **volume de equilíbrio:** `N* = fixos / CA`;
- **aquisição máxima suportável:** `CAC_max = (CE − aquisição da profissional amortizada) × serviços_por_cliente`. Esse número substitui a estimativa de CAC, que não tem base (E26a, L);
- **delegabilidade:** contribuição mensal necessária = custo das horas de substituição (atendimento, gestão, supervisão, manutenção tecnológica e exceções), donde `N_deleg = (fixos_econômicos) / CA`. Os fixos econômicos já precificam a substituição integral (item B), sem somar as horas do fundador.

Quando um piso (tributo ≥ 0) quebra a linearidade, a função sinaliza e a fronteira é recalculada por trecho.

## 7. Ponte entre o esforço da IC03 e a IC04-A

- Esforço menor, intermediário e maior (IC03, H) para os perfis P01 a P07, que coincidem em m² com os perfis de tela da IC04-A.
- Comparação com as horas-profissional de tela de cada fornecedor e com o preço por hora-profissional de tela [I] (`resultados/ponte_esforco_duracao.csv`).
- **Estrutura do preço de tela:** ajuste `preço = fixo + marginal × horas` por fornecedor, com resíduo publicado (`resultados/estrutura_preco_tela.csv`).
- A Donamaid é usada com aviso de **circularidade**, porque o CLA02-D é a fórmula dela.

## 8. Sensibilidade e cenários (Blocos 2 e 3)

- **Triagem do Bloco 1:** uma variável por vez, do mínimo ao máximo do registro, em torno de um ponto ilustrativo H. A saída é a amplitude da contribuição por serviço e do resultado mensal (`resultados/triagem_dominantes.csv`). É teste de estrutura, não resultado.
- **Bloco 3:** ranking das dominantes refeito com os parâmetros revisados no Bloco 2, depois quatro cenários nomeados (favorável, base, adverso, severo), cada um com uma combinação explícita e justificada.
- Em cada bloco, uma seção **"onde não funciona"** com o mesmo destaque das condições favoráveis.

## 9. Testes de consistência

34 testes em `testes/test_bloco1.py`, todos aprovados. Cobrem:
- registro: classes, faixas, vazio ≠ zero, lacunas sem valor, validador;
- conservação: cada real com um destino, desconto financiado uma vez, contribuição por dois caminhos, duas contas sem dupla contagem do fundador, processamento uma vez por cobrança, repasse por lote;
- sinais e unidades: hora comprometida ≥ trabalhada, monotonicidade, D05, duas profissionais não dividem o tempo, equilíbrio indefinido com contribuição ≤ 0, equilíbrio que zera o resultado, fronteiras lineares, casos extremos, conversão USD em três campos, arredondamento só na saída;
- harmonização: leitura de durações, ajuste preço × horas;
- inventário: hashes do manifesto, manifestos internos, contagens 390 = 34 + 19 + 51 + 263 + 13 + 10, classes originais preservadas, K vazios, origens do registro existentes na base.
