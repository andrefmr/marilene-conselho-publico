# IC04-B · Mapa dos fluxos financeiros (Bloco 1)

Tabela completa com 18 fluxos em `resultados/mapa_fluxos.csv`. Fórmulas em `02-METODOLOGIA-MATEMATICA.md`.

## Diagrama

```mermaid
flowchart LR
  CL[Cliente] -->|"C = P − desconto + gorjeta"| CP[Conta de pagamento]
  CP -->|"processamento: 1× por cobrança"| PR[Processador]
  CP -->|"repasse R, por lote"| PF[Profissional]
  CP -->|"reembolsos + gorjeta, sem taxa"| PF
  CP -->|"receita econômica Rm"| MA[Marilene]
  MA -->|"desconto financiado φ"| CL
  MA -->|"custo de repasse: lote + conta ativa"| PR
  MA -->|"tributos: base T-A ou T-B"| FI[Fisco]
  MA -->|"mensagens, IA, câmbio"| TE[Tecnologia]
  MA -->|"perdas por exceção e contestação"| EX[Cliente ou profissional]
  MA -->|"horas humanas"| EQ[Equipe ou fundador]
  MA -->|"aquisição: CAC"| CA[Canais]
  MA -->|"fixos"| FX[Fornecedores e gestão]
```

## Sequência e conservação

1. **Preço de lista (P).** Sai da regra de monetização (percentual, fixa ou preço fechado).
2. **Desconto.** Quem financia fica explícito:
   - fração φ da Marilene, que reduz a receita dela;
   - fração 1 − φ da profissional, que reduz o repasse.
   - Base φ = 1 [H, decisão do fundador]: por 4.1, a atratividade não deve ser comprimida por promoção.
3. **Cliente paga C.** Prazo de liquidação: Pix até T+2 [F], cartão até 30 dias [H, a verificar].
4. **Destinos de C**, cada real exatamente uma vez, com `C = R + Rb + G + Rm`:
   - repasse R;
   - reembolsos Rb;
   - gorjeta G;
   - receita econômica da Marilene Rm.
5. **Custos variáveis da Marilene:**
   - processamento, uma vez por cobrança;
   - repasse, por lote e por conta ativa;
   - contestação;
   - mensagens e IA, com câmbio, spread e IOF separados;
   - perdas por exceção;
   - horas humanas;
   - tributos.
6. **Contribuição por serviço**, em duas versões:
   - **econômica:** todas as horas precificadas;
   - **caixa do piloto:** horas do fundador sem desembolso, registradas como memória.
7. **Aquisição amortizada:** CAC da cliente ÷ serviços por cliente, mais CAC da profissional ÷ serviços dela na relação.
8. **Fixos:** tecnologia, contabilidade, jurídico, seguro, gestão e manutenção.
   - Na conta delegável, a substituição integral do fundador está nos fixos (item B).
   - No caixa do piloto, essas horas viram memória econômica.
9. **Resultado** `= N × (contribuição − aquisição) − fixos`.
10. **Caixa:**
    - capital de giro quando a profissional recebe antes da Marilene;
    - reserva de contingência (W01).

## Duas estruturas jurídicas possíveis, mesmo fluxo de caixa (item A)

| | Intermediação (split) | Prestação ou revenda pela Marilene |
|---|---|---|
| Fluxo financeiro | Cliente paga; split envia R à profissional e Rm à Marilene | Cliente paga à Marilene; Marilene paga a profissional |
| Receita contábil da Marilene | Rm | C − G (com R e Rb como custo) |
| Base tributária plausível | T-A (Rm) | T-B (C − G) |
| Responsabilidade contratual | a definir: quem responde por falha, dano, estorno | Marilene responde pela execução |

[I] O split organiza o fluxo, mas **não determina sozinho** a natureza jurídica nem a base tributária. A natureza depende do contrato, da conduta e da interpretação fiscal. Por isso o laboratório roda T-A e T-B como cenários e não escolhe regime [L K10, X01].

## Pontos de dupla contagem bloqueados por teste

- repasse subtraído de novo de uma receita que já é líquida dele;
- tarifa de transferência cobrada por serviço quando o repasse é agrupado;
- processamento cobrado por item (gorjeta, extra) em vez de por cobrança;
- mesmo evento contado como fraude e como garantia;
- reembolso contado como ganho da profissional sem a despesa correspondente (aparece nos dois lados);
- horas do fundador e do substituto somadas na mesma tarefa;
- desconto financiado ao mesmo tempo pela Marilene e pela profissional.
