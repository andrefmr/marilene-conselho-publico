# IC04-B · Lacunas, variáveis potencialmente dominantes e contrapontos (Bloco 1)

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

## 1. Lacunas remanescentes

O registro completo, com 43 itens, está em `resultados/registro_lacunas.csv`.
- **Nenhuma lacuna impede a modelagem em papel. Todas impedem homologar preço, repasse, taxa ou viabilidade.**
- O registro reúne:
  - A01 a A07 (comando);
  - K01 a K13 (IC04-A, não imputados, cada um ligado a uma faixa H só para sensibilidade);
  - L01 a L09 (IC04-A);
  - decisões pendentes da IC03 (P-13, P-15, pesada × extras, jurídico das fronteiras, cálculo automático);
  - nove lacunas novas do Bloco 1 (LB-01 a LB-09), entre elas câmbio e IOF, DAS-MEI, prazo do cartão, APIs de identidade, encargos CLT, split do Asaas, estrutura fixa do preço de tela, imagens não inspecionadas e equivalência de escopo.

Lacunas mais decisivas:
1. [L] Remuneração efetiva e hora líquida comprometida (A01, K01 a K03).
2. [L] Natureza jurídica e base tributária (A04, K10). Na triagem, mudam o sinal do resultado.
3. [L] Retenção, recorrência e CAC (A07, K07).
4. [L] Horas humanas por serviço e por exceção (K08, K09).
5. [L] Preço final realmente pago e equivalência de escopo (K05, L04, L09).

## 2. Variáveis potencialmente dominantes (triagem preliminar)

Fonte: `resultados/triagem_dominantes.csv`.
- **Teste de estrutura** em um ponto ilustrativo H: convencional de 4h, repasse de R$30/h, transporte reembolsado, taxa de 20% sobre o total, T-A, CAC de R$80, 4 serviços por cliente e 100 serviços por mês.
- **Não é resultado econômico** e o ponto não é proposta.

**Por contribuição por serviço (após aquisição):**

| Posição | Variável (faixa do registro) | Efeito na contribuição |
|---|---|---|
| 1 | Serviços por cliente, K-RET1 (1 a 20) | −R$73,87 a +R$2,13, **muda o sinal** |
| 2 | CAC da cliente, K-CAC1 (R$20 a R$250) | +R$1,13 a −R$56,37, **muda o sinal** |
| 3 | Taxa percentual, M01 (10% a 30%) | −R$30,62 a +R$7,68, **muda o sinal** |
| 4 | Preço fechado, posicionamento B (R$190 a R$230) | +R$0,52 a +R$35,30 |
| 5 | Erro de dimensionamento sob preço fechado, T07 (×0,7 a ×1,3) | +R$13,57 a −R$18,56, **muda o sinal** |
| 6 | Minutos de suporte por serviço, O03 (10 a 60) | amplitude de R$20,39 |
| 7 | Repasse por hora, R08 (R$25 a R$45) | amplitude de R$15,55 |
| 8 | Base tributária T-A → T-B | −R$15,26 |
| 9 e 10 | Perda e incidência de exceção, O01 e O02 | amplitudes de R$12,00 e R$9,40 |

- **Pouco dominantes por serviço:**
  - IA e mensagens: tokens até R$3,19, mensagens até R$1,03;
  - câmbio: até R$0,77;
  - mix Pix/cartão: até R$2,62.
  - [I] O custo de tecnologia por serviço vale centavos a poucos reais. A diferença decisiva está em preço, taxa, retenção, aquisição, horas humanas e tributação.
- **Por resultado mensal:** as horas fixas de gestão e supervisão da conta delegável (P07, 20 a 160 h/mês) ficam em 2º lugar, depois da retenção e antes do CAC. Manutenção técnica (G11) e custo da hora de gestão (P06) vêm em 4º e 5º.
  - [I] Delegar tem custo fixo alto em relação à contribuição por serviço.
  - Ponto ilustrativo com preço de R$205: equilíbrio delegável perto de **400 serviços por mês**. É ordem de grandeza H, **não meta nem previsão de demanda**.

**Fronteiras ilustrativas no mesmo ponto H** (para mostrar o método, não para decidir):
- preço fechado de R$205: repasse máximo de cerca de **R$33,80/h** antes de a contribuição após aquisição zerar;
- repasse de R$30/h: preço mínimo de cerca de **R$189,40** por visita de 4h;
- CAC máximo suportável com 4 serviços por cliente: cerca de **R$134**.

## 3. Contrapontos

1. **Estrutura do preço (achado do Bloco 1)** [I]:
   - no mercado, a hora adicional custa à cliente de R$12,50 a R$28,84, com parte fixa por visita de R$55 a R$170;
   - repasse por hora mais preço "de mercado" comprimem a contribuição nos serviços longos;
   - proposta para o Bloco 2: modelar preço e repasse como **componente por visita + componente por hora**, mantendo a remuneração atrativa (4.1).
2. **Percentual sobre reembolsos** [I]:
   - uma taxa percentual sobre o total encarece o transporte reembolsado sem gerar valor;
   - o Bloco 2 compara a taxa sobre o serviço (sem reembolsos) com a taxa fixa.
3. **Retenção antes de aquisição** [I]:
   - com 1 serviço por cliente, nenhum CAC positivo se paga no ponto ilustrativo;
   - sugere medir recorrência antes de investir em aquisição paga (Bloco 4).
4. **Base tributária antes de preço** [I]:
   - T-B pode anular a contribuição;
   - a verificação jurídico-tributária (item A) tem valor de informação alto e baixo custo relativo;
   - candidata a primeira evidência no Bloco 4.
5. **Hora comprometida** [I]:
   - no ponto ilustrativo, o líquido cai de R$24,12/h trabalhada para R$15,44/h comprometida (2h de deslocamento por dia);
   - compatibilidade geográfica (4.3) mexe na atratividade tanto quanto o repasse.
6. **Subdimensionamento custa à Marilene** [F/I]:
   - pela regra de não transferir o erro, ×1,3 de erro inverte o sinal da contribuição no preço fechado;
   - coerente com a IC03: subdimensionar custa mais que superdimensionar.
7. **Circularidade** [I]:
   - CLA02-D é a fórmula da Donamaid, e a Donamaid entra nos preços de tela;
   - a concordância de tempos com ela não valida a IC03.
8. **LC 150** [F/I]:
   - recorrência acima de 2 dias por semana na mesma residência é sinalizada (R15), sem conclusão jurídica.
9. **Delegabilidade** [I]:
   - a substituição integral (atendimento, gestão, supervisão, manutenção e exceções) pesa como custo fixo;
   - a menor escala delegável pode ficar na casa das centenas de serviços por mês. O Bloco 3 testa com rigor, incluindo a alternativa de operação pequena com papéis acumulados.
