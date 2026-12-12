# IC04-B · Auditoria matemática e metodológica (comando, §8)

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

Escopo: todo o laboratório (Blocos 1 a 4). Duas partes:
1. **automática** (`lab/auditoria.py` → `resultados/bloco4/auditoria_par8.csv`, 37 verificações; testada em `testes/test_bloco4.py`);
2. **metodológica**, por revisão do código, dos registros e dos relatórios (abaixo).

Regra: nenhum resultado publicado foi sobrescrito. Achados são corrigidos daqui em diante ou documentados como contraponto, com o impacto.

## 1. Verificações automáticas por item do §8

| Item do §8 | O que foi verificado | Resultado |
|---|---|---|
| Fórmulas | Os 96 preços necessários do Bloco 3.1, recalculados pelo motor, entregam os dois alvos (líquido/h e contribuição) | ok (desvio máximo R$0,035, arredondamento a centavos) |
| Unidades | Percentuais em [0, 100]; dinheiro, minutos, horas e meses não negativos; todo parâmetro com unidade; USD→BRL = câmbio × (1 + spread) × (1 + IOF), aplicado uma vez | ok (169 parâmetros) |
| Sinais | Preço ↑ → contribuição ↑; repasse ↑ → contribuição ↓ e líquido ↑; CAC ↑ → ↓; retenção ↑ → ↑; alíquota ↑ → ↓; deslocamento ↑ → líquido/h ↓; T07 > 1 reduz a contribuição sem cobrar da cliente; T07 < 1 não reduz o repasse (D05) | ok (9 verificações) |
| Arredondamentos | Cálculo em Decimal; centavos só na gravação; desembolso líquido publicado recompõe-se pelos componentes publicados | ok (diferença 0) |
| Consistência entre tabelas | Caixa estável do B4 × caixa com degraus do 3.1; equilíbrio por varredura inteira (127) dentro do passo da grade de 10 (130); IDs comuns entre registros v2.1 → v3.1 → v4 sem mudança; CAC máximo do mix × CAC máximo da cliente de 4h; 47 CSVs publicados intactos | ok, **com o achado A2** |
| Dupla contagem | Conservação do dinheiro em 432 combinações (cenário × duração × estrutura × 6 modos de monetização × 1–2 profissionais × com/sem desconto); fundador e substituto com as mesmas horas totais (A0 × A1) | ok (diferença máxima < R$0,01) |
| Casos extremos | Zero dias, zero profissionais e retenção zero são recusados; volume zero = só custos fixos; lacuna (L) gera erro ao ser lida como número | ok |
| Comportamentos esperados | Adverso piora com o volume; desconto financiado pela Marilene preserva o repasse; duas profissionais em 8h custam mais; variável fora do ranking que muda o sinal | ok, **com o achado A5** |
| Metodologia (automatizável) | K da IC04-A não imputados; toda classe em F/D/I/H/L; nenhuma probabilidade nos resultados; toda saída do B07/B08 marcada "não comprovado" | ok |

## 2. Achados

| ID | Achado | Gravidade | Tratamento | Impacto |
|---|---|---|---|---|
| A1 | **Reprodutibilidade parcial a partir do HEAD:** 45 de 47 CSVs se regeneram idênticos; `bloco2/b04_custos.csv` (texto de uma nota) e `bloco2/registro_parametros_v2.csv` (cópia do registro v2.1) diferem porque o Bloco 2.1 moveu literais do `bloco2.py` para o registro v2.1. | baixa | Já documentado na passagem (§6). Os dois arquivos se reproduzem exatamente no commit `a783f78`. Confirmado de novo nesta sessão. | nenhum valor numérico muda |
| A2 | **Classificação da entrevista da profissional (S03) feita pelo fundador.** O motor (aquisição amortizada, `qualificacao_por_profissional`) e a simulação de caixa dos Blocos 1.1 a 3.1 contam essa entrevista como caixa, a R$50/h (P06). As coortes do 3.1 a contam como trabalho não remunerado do fundador. | média | Resultados publicados preservados. O Bloco 4 adota a classificação das coortes (trabalho do fundador), salvo quando a gestão é contratada (A4/A5), em que é caixa. Reconciliação testada: caixa B4 = caixa 3.1 + entrevista. | R$1,25 por serviço. Equilíbrio de caixa A0 no base: **127/mês (3.1) → 111/mês** com a classificação do B4. A leitura dos blocos anteriores era conservadora; nenhuma conclusão qualitativa muda. |
| A3 | Capital de giro do B4 usa o cenário de 4h como representativo dos prazos (Pix, cartão, repasse) e horizonte de 90 dias com repasse semanal, ambos fixados no código. | baixa | Documentado como limite em `docs/11`. | ordem de grandeza de R$0,6 a 31 mil por etapa; não muda o sinal de nenhuma etapa |
| A4 | Possível sobreposição entre S04 (adequação de dados e jurídico) e EVD-JUR (parecer sobre relação e jornada). | baixa | Somados por cautela. Se se sobrepuserem por inteiro, a necessidade de caixa de I1 a I5 cai em até R$3 mil (EVD-JUR base). | ≤ R$3 mil |
| A5 | **Mix de durações fora da sensibilidade.** O Bloco 3 fixou o mix em 50/35/15 (H) e não o variou. No base, a contribuição após aquisição por serviço é +R$13,81 (4h), −R$8,91 (6h) e −R$31,89 (8h); o mix registrado dá −R$1,00. A amplitude (R$13,7 mil/mês em 300 serviços) o colocaria em 4º no ranking. | **alta** | Incluído no B08 como M15 (operação real). O ranking do Bloco 3 fica preservado e passa a ser lido com esta ressalva. | muda o sinal no base |
| A6 | Cenários favorável e adverso combinam vários extremos ao mesmo tempo (retenção, CAC, perdas, deslocamento). São cantos do espaço de hipóteses, não cenários prováveis; nenhuma probabilidade lhes é atribuída. | informativa | Já declarado nos Blocos 3 e 3.1; reforçado aqui. | leitura |
| A7 | Sensibilidade uma variável por vez não capta interações (por exemplo, retenção × CAC). Os cenários nomeados cobrem parte. | informativa | Fronteiras do B08 dão os valores de troca de sinal por variável. | leitura |
| A8 | O teste de "sem literais materiais" só inspeciona chamadas `D(constante)`. Outros números operacionais (dias de simulação, intervalo semanal de repasse, domínios de busca) seguem no código. | baixa | Listados aqui; nenhum é parâmetro econômico central. | nenhum |

## 3. Revisão metodológica (por item exigido no comando e nos pareceres)

| Requisito | Situação | Evidência |
|---|---|---|
| Classificação F/D/I/H/L explícita; originais preservados; reclassificações registradas | atendido | registros v1.1–v4; `config/reclassificacoes*.csv`; teste de classes |
| Unidade, origem, justificativa, contexto e limitação por parâmetro | atendido | validação do `registro11` (campos obrigatórios) |
| Sem probabilidades sem fundamento | atendido | verificação automática; coortes e etapas determinísticas |
| Cenários determinísticos, sensibilidade, fronteiras, adversos, dominantes | atendido, com A5 e A7 | Blocos 3, 3.1 e 4 |
| Sem combinações excessivas | atendido | grades pequenas e nomeadas; nenhum fatorial completo |
| Lacunas explícitas; ausência não vira precisão | atendido | 43 lacunas; vazio ≠ zero testado; K não imputados |
| Hipótese ≠ previsão; inviabilidade sob hipótese ≠ comprovada | atendido | marca "sob hipóteses H; não comprovado" em todas as saídas do B07/B08 |
| Custos desconhecidos ≠ zero | atendido | faixas H para S02, F13, F15, F17, pareceres e testes de canal |
| Desembolso do piloto × custo integral delegável | atendido | B04 (duas contas), 2.1 (quatro leituras), 3.1 (três contas), B07 (seis componentes) |
| Fundador × substituto sem dupla contagem (item B da autorização) | atendido | teste A0 × A1; memória separada do caixa |
| Split ≠ base tributária (item A) | atendido | T-A × T-B em todos os blocos; M01 no B08 |
| Regimes não igualados (CLT, doméstico, plataformas) | atendido | comparadores marcados; piso doméstico não igualado |
| B não é teto; não homologar | atendido | 3.1 item 1; consolidação; nenhum valor homologado |
| D05 e responsabilidade da Marilene pelos próprios erros | atendido | testes de sinal (T07 > 1 e < 1) |
| Valor investido não justifica continuar | atendido | regra explícita no B07 e no B08 |
| Reprodutibilidade | atendido, com A1 | 178 testes, 0 pulados; determinismo conferido; manifesto |

## 4. Contrapontos à própria investigação (para o Conselho)

1. **A amostra de preços é de conveniência.** Toda leitura de "acima/abaixo da amostra" é posição relativa, não mercado.
2. **O ponto base está na fronteira** (retenção 5% abaixo e CAC 5% acima do necessário): o sinal do resultado base não é informativo por si; só as medições reais decidem.
3. **As alternativas de delegação não existem verificadas.** A2 é a melhor entre as simuladas, não uma opção disponível.
4. **O tempo do fundador domina o investimento na validação** e é tratado como memória, não desembolso. Se o fundador não puder dedicar ~100 a 160 h/mês, as etapas E1–E3 mudam de natureza [P].
5. **O mix de durações (A5) e a classificação da entrevista (A2)** mostram que escolhas de modelagem pequenas movem o equilíbrio em 10% a 15%. Os números devem ser lidos como ordem de grandeza.

## 5. Conclusão da auditoria

[I] Não há erro matemático que inverta conclusões publicadas. Há dois achados com efeito quantitativo (A2, conservador; A5, variável dominante não ranqueada), tratados no Bloco 4 sem sobrescrever resultados anteriores. Os demais são limitações de leitura, já declaradas.
