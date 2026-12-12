# Registro financeiro das APIs (atualizado em 2026-12-10)

Legenda: [F] fato · [I] inferência · [H] hipótese · [L] lacuna.

Para cada valor, distingue-se:
- **Estimado:** calculado por esta sessão a partir dos tokens informados em cada resposta e dos preços oficiais.
- **Registrado:** informado pelo fundador a partir dos painéis oficiais de faturamento.

## 1. Projetos de faturamento confirmados pelo fundador [F]

| Provedor | Projeto | Identificação |
|---|---|---|
| OpenAI | Marilene-Auditoria | painel platform.openai.com (captura em `execucao-replica-gpt-012/evidencias/`) |
| Google Cloud (Gemini) | marilene-auditoria | número do projeto 1051472134828, vinculado à conta de faturamento do fundador |

- A pendência "associação da credencial Gemini à conta de faturamento" do comando 011 está **resolvida**.
- [I] A associação é coerente com a chamada ao `gemini-4-carbon`, que não tem nível gratuito: ela funcionou, o que exige projeto pago.

## 2. OpenAI

| Chamada | Data/hora (UTC) | Tokens (entrada + saída) | Estimado | Registrado no painel |
|---|---|---|---|---|
| 011 — LOTE-01, GPT | 2026-12-10 15:42 | 10 995 + 7 592 = **18 587** | US$ 0,39164 | **US$ 0,41** (1 solicitação, 18 587 tokens) |
| 012 — réplica GPT | 2026-12-10 16:09 | 10 995 + 7 911 = 18 906 | US$ 0,4044 | **ainda não aparece** no painel consultado [L] |
| **Total** | | 37 493 | **US$ 0,79604** | US$ 0,41 (só a chamada 011) |

- [F] Os tokens do painel coincidem exatamente com a chamada 011.
- [F] A diferença entre o estimado e o registrado para a chamada 011 é de **US$ 0,018 (+4,7%)**.
- [H] A causa não é identificável pelos dados disponíveis. Possibilidades:
  - arredondamento do painel;
  - forma de cobrança diferente do raciocínio ou da saída;
  - algum componente não refletido no campo de uso.
- Recomendação: na fase 2, somar uma margem de **≥ 5%** às estimativas e reconferir o painel ao final.
- [L] O registro da chamada 012 deve ser reconferido no painel mais tarde. Valor esperado ≈ US$ 0,40–0,43.

## 3. Google (Gemini)

| Origem | Chamadas | Estimado (US$) | Observação |
|---|---|---|---|
| AUT2 / E1-R / D2X2, razão acumulada do canal | 1 678 | 1,5412 | `execucao-d2x2-001/RELATORIO-EXECUCAO-D2X2-001.md` [I: canal Gemini]; datas dentro ou fora de 1–10 dez. [L] |
| 357 — teste de conectividade (`gemini-3.1-flash-lite`) | 1 | 0,00000575 | 2026-12-09 |
| 010 — verificação da credencial (`gemini-4-carbon`) | 1 | 0,000196 | 2026-12-10 15:39 |
| 011 — LOTE-01, Gemini (`gemini-4-carbon`) | 1 | 0,83004 | 2026-12-10 15:43 |
| **Total estimado** | | **≈ 2,3714** | |

- **Registrado no painel [F]:** projeto marilene-auditoria, **R$ 9,90** acumulados entre 1 e 10 de dezembro.
- [L] O valor **não discrimina** as chamadas, então não dá para isolar o custo efetivo da chamada do 011.
- [L] A conversão R$ ↔ US$ e o eventual faturamento com impostos não foram conferidos. Não se sabe quais chamadas da AUT2 caíram dentro do período.
- [I] Comparação só de ordem de grandeza: R$ 9,90 é compatível com alguns dólares de uso. Não há base para afirmar concordância nem divergência com o estimado.
- Recomendação: para medir a diferença entre estimado e efetivo no Gemini, usar o relatório de faturamento do Google Cloud por **SKU e por dia**, após a consolidação dos dados (costuma levar até 24–48 h [H]). Os dias 9 e 10 concentram as chamadas de 357, 010 e 011.

## 4. Totais das etapas 010–012 (somente estimado)

| Etapa | Provedor | Estimado (US$) | Registrado |
|---|---|---|---|
| 010 — verificação Gemini | Google | 0,000196 | não discriminado |
| 011 — fase 1 | OpenAI + Google | 1,22168 (0,39164 + 0,83004) | OpenAI US$ 0,41 · Google não discriminado |
| 012 — réplica GPT | OpenAI | 0,4044 | ainda não exibido |
| **Total** | | **1,62628** | parcial |

Nenhuma chamada foi feita em razão desta atualização.

## 5. Comando 013 — fase 2, lotes 02–10 (atualizado em 2026-12-10 ~18:45 UTC)

Teto US$ 20; margem de segurança de 10% aplicada nas estimativas da guarda; 28 de 30 chamadas.

| Provedor | Chamadas | Estimado com resposta (US$) | Presumido (US$) | Registrado no painel |
|---|---|---|---|---|
| OpenAI (gpt-6.2-astra) | 9 válidas | 3,711376 | — | não conferido [L] |
| Google (gemini-4-carbon) | 19: 9 válidas, 4 falhas de conexão, 1 corte pelo reinício do contêiner, 5 recusas 403 | 8,146508 | 4,103388 (3 tentativas sem resposta, pior caso) | não discriminado [L] |
| **Total** | 28 | **11,857884** | **4,103388** | — |

- [F] Notificação oficial do Google: o projeto marilene-auditoria foi **pausado por atingir 100% do limite mensal de R$ 30** às 17:28 UTC (5 HTTP 403 "Spend cap breached"). O fundador elevou o limite para **R$ 150**.
  - Esse é o único valor do Google "registrado" no 013: um limite atingido, não uma fatura.
- [I] O Gemini estimado no mês soma cerca de US$ 6,1 (US$ 2,37 antes do 013 e US$ 3,75 até o LOTE-05). [H] Isso daria cerca de R$ 32–36, coerente com o bloqueio aos R$ 30 e sugerindo que as tentativas cortadas foram cobradas parcialmente ou nada.
- [F] Até o fim do 013, o Gemini estimado no mês soma ≈ US$ 2,37 + 8,15 = **US$ 10,52**, mais até US$ 4,10 se as tentativas cortadas tiverem sido cobradas. [H] Isso daria cerca de R$ 56–85, abaixo do novo limite de R$ 150.
- [F] Duas tentativas com HTTP 502 do proxy foram contadas como sem custo, por não haver dados de uso. [L] Podem ter sido cobradas.
- [P] Conciliar depois pelos painéis: OpenAI por dia; Google por SKU e por dia. Por decisão do fundador, a conciliação não bloqueia a execução.

### Total estimado 010–013
| Etapa | Estimado (US$) |
|---|---|
| 010–012 | 1,626276 |
| 013, com resposta | 11,857884 |
| **Subtotal** | **13,484160** |
| 013, presumido (pior caso, sem resposta) | até 4,103388 |

## Comando 014 e Comando 015 (2026-12-10)
- Execução somente local. **Nenhuma chamada de API, custo US$ 0.**

## Comandos 016, 017 e 018 (2026-12-10 a 2026-12-11)
- Execução somente documental e local. **Nenhuma chamada paga de API; custo US$ 0.**
- 018: buscas na web pela ferramenta do ambiente para verificar referências; não são chamadas de API do projeto e não geram custo nas contas OpenAI ou Google.

## Comando 019 (2026-12-11)
- Execução somente documental e local (reconstrução do escopo).
- **Nenhuma chamada de API, nenhuma busca na web; custo US$ 0.**

## Comando 020 (2026-12-11)
- Execução somente documental e local (consolidação cruzada do conhecimento institucional).
- Um subagente fez a extração só leitura dos apêndices A7–A13; é processamento interno do ambiente, não chamada de API do projeto.
- **Nenhuma chamada paga de API, nenhuma busca na web, nenhum link externo aberto; custo US$ 0.**

## Comando 021 (2026-12-11)
- 15 consultas pela ferramenta de busca web do ambiente (sem custo para a conta do projeto); nenhuma página aberta diretamente; nenhuma API paga; nenhuma conta criada.
- **Custo do projeto: US$ 0.**

## Investigação Comercial 03 (2026-12-11)
- Execução somente local (laboratório Python). Nenhuma API, nenhuma busca na web, nenhum link externo aberto.
- **Custo do projeto: US$ 0.**

## IC03 — Complementação final (IC03-v1.1, 2026-12-11)
- Execução somente local (Python). Leitura do arquivo de pareceres enviado pelo fundador. Nenhuma API, nenhuma busca na web, nenhum link aberto.
- **Custo do projeto: US$ 0.**
