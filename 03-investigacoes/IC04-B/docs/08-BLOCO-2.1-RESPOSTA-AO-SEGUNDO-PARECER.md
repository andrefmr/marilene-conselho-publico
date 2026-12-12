# IC04-B · Bloco 2.1: resposta ao segundo parecer (itens 1 a 5)

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

**Preservação.** Os commits e resultados anteriores não foram reescritos. `resultados/bloco2/` continua igual ao commit `a783f78`.

O Bloco 2.1 acrescenta:
- registro: `config/parametros-v2.1.csv`, com 137 parâmetros;
- código: `lab/bloco21.py`, mais funções novas em `motor.py` (`mensal_v2`, `humano_por_funcao`), em `fronteiras.py` (descontinuidades, tangências, limites) e em `caixa.py` (teto de rampa);
- testes: `testes/test_bloco21.py`;
- resultados: `resultados/bloco2.1/`.

**Testes:** 121 de 121 aprovados (`resultados/testes_bloco21.txt`). **Buscas:** 0 nesta etapa.

| Item | Avaliação | Correção | Testes |
|---|---|---|---|
| **1 Comparabilidade** | Procedente | Cada oferta é classificada como regular, promocional (preço extraído do texto, ex.: SOS R$144, 184,50 e 220,50) ou condição especial (fim de semana Maria Brasileira, +R$20). As faixas usam só preços regulares. Cada oferta informa que tem a mesma duração, mas escopo não verificado: em 4h, os escopos declarados vão de "até 40 m²" a 2 quartos e 1 banheiro (65 m²). A mediana passou a se chamar "mediana da amostra", marcada **"NÃO representativa"** (amostra de conveniência de tela, n ≤ 5). A faixa B é faixa de exploração da diretriz, não preço de mercado. | 4 |
| **2 Fluxo de caixa** | Procedente: **errata.** No `mensal` anterior, "resultado_caixa_piloto" usava CAC amortizado. Era resultado econômico com o fundador não remunerado, não caixa. | `mensal_v2` separa quatro leituras: (a) resultado econômico estabilizado (CAC amortizado, substituição contínua); (b) resultado econômico do piloto com o fundador não remunerado; (c) desembolso efetivo e caixa operacional do mês, com a aquisição paga quando ocorre e pessoas em degraus; (d) operação estabilizada, em que a reposição de clientes = serviços ÷ serviços por cliente. Necessidade de capital na aquisição inicial e na rampa: `caixa_rampa_inicial.csv`, com teto de volume no fim da rampa. | 5 |
| **3 Registro** | Procedente | Antes literais no código, agora no registro: R19 repasse por visita, R20 hora no visita + hora, R21 mínimo garantido, W04 amortização (24 meses), V02 grade de volume (50/100/300), grade de repasse derivada de R08. Novos para o Bloco 3: R22 grade de atratividade, W05 rampa, K-FREQ, MIX4/6/8, EX1t/EX1p. Teste de AST impede a volta dos literais em `bloco2.py`. Rodar o Bloco 2 com o v2.1 reproduz os números (só a nota de amortização e a cópia do registro mudam). | 3 |
| **4 Fronteiras** | Procedente | Limitações documentadas (`fronteiras.LIMITACOES`). Saltos com troca de sinal viram **descontinuidade, não raiz**. Mínimos de \|f\| perto de zero sem troca de sinal viram **tangência suspeita**. Raiz no limite do domínio é marcada: a fronteira pode estar fora dele. Demonstração em `fronteiras_limitacoes.csv`. | 5 |
| **5 Delegabilidade** | Procedente: **errata.** No Bloco 2, o degrau de FTE usava o custo de atendente (SAC) para todas as funções, o que subestimava gestão e tecnologia no caixa | `humano_por_funcao` reconcilia função a função o custo econômico contínuo (horas × custo/h) com o desembolso em degraus. O FTE custa custo/h × horas produtivas; o terceiro paga P13. A diferença é publicada como "capacidade ociosa ou prêmio", com utilização %. Papéis podem ser acumulados (gerente-operador). | 4 |

## Resultados do Bloco 2.1 (ponto H: 4h, preço de exploração B médio R$210,83, R$30/h)

**Delegação: dois resultados distintos** (`delegacao_reconciliacao.csv` e `caixa_leituras_mensais.csv`), com atendimento, gestão e conciliação contratados e tecnologia terceirizada:

| Serviços/mês | Resultado econômico estabilizado (contínuo) | Caixa, papéis separados (3 FTE) | Caixa, papel acumulado | Capacidade ociosa (acumulado) |
|---|---|---|---|---|
| 50 | −R$6.099 | −R$20.552 | −R$10.149 (1 FTE) | R$4.050 |
| 100 | −R$4.937 | −R$18.898 | −R$8.495 (1 FTE) | R$3.557 |
| 300 | −R$291 | −R$12.283 | −R$9.129 (2 FTE) | R$8.838 |

- [I] **O custo contínuo subestima o caixa da delegação.** Contratar papéis separados (gestão de 60 h/mês e conciliação de 10 h/mês, cada um num FTE) gera ociosidade de 59% a 93%. Acumular papéis reduz a perda, mas paga a hora de gestão também no atendimento. Na hipótese base, nenhuma das leituras fica positiva até 300 serviços/mês.
- [I] **Aquisição inicial:** pagar a aquisição no ato, com todas as clientes novas, piora o caixa do mês. Com 300 serviços/mês, vai de −R$9.129 para −R$18.842. O resultado econômico não muda.
- [I] **Rampa com o fundador executando:** de 10 serviços/mês até 100 ou 300 em 1 a 6 meses, a necessidade de caixa fica entre **R$4,6 mil e R$7,8 mil**. É H, não previsão.

## Impedimentos e decisões

- [F] Nenhum impedimento metodológico.
- [F] Nenhuma decisão estratégica nova é necessária para executar o Bloco 3, que trata as alternativas como cenários.
- [P] Ficam sinalizadas: organização da delegação (papéis separados × acumulados × terceirização) e escala mínima.
