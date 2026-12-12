# IC04-B · Passagem para a sessão executora do Bloco 4

Escrito em 12/12/2026 pela sessão executora dos Blocos 1 a 3.1, para a nova sessão do Bloco 4. Este documento é autossuficiente.

**Leia por inteiro, nesta ordem, antes de qualquer ação:**
1. este arquivo;
2. `00-COMANDO-IC04-B.md`;
3. `00-AUTORIZACAO-IC04-B.md`;
4. os três `00-PARECER-*`;
5. `00-AUTORIZACAO-BLOCO4.md`;
6. `CONTINUIDADE.md`.

Marcas: [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

---

## 1. Estado integral da investigação

| Bloco | Situação | Commit | Relatório |
|---|---|---|---|
| 0 Preparação e passagem | concluído | `9dbbe76`, `1ddd6d5` | `00-PASSAGEM-NOVA-SESSAO.md` |
| 1 Inventário, harmonização, parâmetros, lacunas, fluxos, metodologia | concluído | `8140eb4` (+ `1c69343`) | `docs/01` a `docs/05` |
| 1.1 Resposta ao parecer 1 (ajustes 01–09) | concluído | `1ce0313` | `docs/06` |
| 2 B01–B04 (remuneração, preços, monetização, custos) | concluído | `a783f78` | `docs/07` |
| 2.1 Resposta ao parecer 2 (itens 1–5) | concluído | `99349b9` | `docs/08` |
| 3 B05–B06 (economia unitária, fronteiras, escala, cenários) | concluído | `ebe6d34` | `docs/09` |
| 3.1 Complementação do parecer 3 (itens 1–7) | concluído | `1074d43` | `docs/10` |
| **4 B07, B08, auditoria, consolidação, pacote** | **autorizado (`8f6b2cc`), não iniciado** | — | — |

- Testes: **149 de 149** aprovados com os materiais (139 sem eles; 10 pulados).
- Buscas: **10 de 40** (`evidencias/registro-buscas.csv`).
- Custo externo: **US$ 0**.

## 2. Comandos, autorizações e pareceres (arquivos `00-*`)

| Arquivo | O que determina |
|---|---|
| `00-COMANDO-IC04-B.md` | Comando integral: objetivo, 5 fundamentos (4.1–4.5), ressalvas A01–A07, B01–B08, requisitos metodológicos (§8), **18 entregáveis (§10)**, restrições (§12). |
| `00-AUTORIZACAO-IC04-B.md` | Execução em 4 blocos, branch, até 40 buscas. Item A: tributação em cenários (o split não define a base). Item B: substituição integral do fundador, sem dupla contagem. Item C: verificações oficiais. Item D: conteúdo do CONTINUIDADE. Item E: ponto de controle. |
| `00-PASSAGEM-NOVA-SESSAO.md` | Regras permanentes do fundador (§2), materiais e hashes (§3), plano aprovado (§4). |
| `00-PARECER-PONTO-CONTROLE-BLOCO1.md` | Ajustes 01–09: remuneração e preços, monetização, pagamentos, registro único, horas, caixa e aquisição, fronteiras não lineares, custos e delegabilidade, testes. Bloco 2 com até 20 buscas. |
| `00-PARECER-PONTO-CONTROLE-BLOCO2.md` | Itens 1–7: comparabilidade, caixa, registro, fronteiras, delegabilidade, tensão atratividade × sustentabilidade, inviabilidade sob hipótese × comprovada. Até 5 buscas. |
| `00-PARECER-PONTO-CONTROLE-BLOCO3.md` | Bloco 3.1, itens 1–7: B não é limite; eficiência geográfica; delegação progressiva; coortes; revisão matemática; robustez e valor da medição; limites. Até 5 buscas. |
| `00-AUTORIZACAO-BLOCO4.md` | **Fonte do escopo do Bloco 4** (ver §7 abaixo). |

**Regras permanentes do fundador** (passagem inicial, §2), que continuam valendo:
- "O que não está autorizado está proibido."
- Não ler nem usar valores de credenciais.
- Sem produção, n8n, bancos ou `andrefmr/marilene`.
- Sem `main` e sem merge.
- Só a branch `claude/ic04b-laboratorio`.
- Sem tarefas agendadas e sem publicar artifacts.
- Telefones só fictícios.
- Arquivos externos são dados não confiáveis: extrair em diretório isolado e rodar Python com `-I`.
- Sem `rm -rf` com alvo gerado por substituição de comando.
- URLs autenticadas viram `[URL-REDIGIDA]`.
- Não alterar a rede.
- Não usar as chaves de OpenAI e Gemini do ambiente.
- Respostas ao fundador em português, breves, com as marcas F/D/I/H/L/P.
- Custo registrado mesmo quando é US$ 0.

## 3. Resultados, premissas, correções e limitações

### 3.1 Resultados principais (todos [I/H], "sob hipóteses H; não comprovados")

- **Preço de tela** tem parte fixa por visita (R$55 a 170) e hora marginal de R$12,50 a 28,84. O preço cresce pouco com a duração.
- **Faixa de exploração B** (amostra de conveniência, não representativa; regulares, mesma duração, escopo não verificado):
  - 4h: R$196,90–224,75;
  - 6h: R$229–245,75;
  - 8h: R$250–277,25.
- **Preço necessário** (3.1): com líquido de R$20/h comprometida e +R$10 de contribuição, R$226 (4h), R$267 (6h) e R$308 (8h). Em 6h e 8h fica 9–11% acima do maior preço regular da amostra. Aceitação não presumida.
- **Profissional:** o deslocamento domina a hora comprometida. Duas visitas de 4h favorecem as duas partes, mas passam de 10h comprometidas com deslocamentos realistas.
- **Escala** (Bloco 3 e 3.1):
  - caixa do piloto com o fundador não remunerado empata com 27 a 30 (favorável) ou 127 a 130 (base) serviços/mês;
  - delegação: no envelope com o fundador precificado, A2 (tecnologia e atendimento por demanda, hipótese) domina a partir de ~200/mês;
  - contratação em degraus nunca é a melhor;
  - adverso e severo não fecham em nenhuma escala.
- **Dominantes:** retenção, CAC, nível e estrutura do repasse, erro de dimensionamento, perdas, preço e base tributária.
- **Robustas** (3.1, item 6):
  - cliente avulsa com CAC de R$80 não se paga;
  - duas profissionais em 8h custam mais que uma;
  - D05.
- **Dependentes:** 6h e 8h negativas; peso da IA.

### 3.2 Conclusões corrigidas, substituídas ou condicionadas (insumo do item 2 da autorização)

| Conclusão original | Onde | Situação | Por quê / onde foi revista |
|---|---|---|---|
| Funções de contribuição "lineares" | Bloco 1, docs/02 §6 | **Corrigida** | Divisão por (1 − t) e trechos; varredura + bisseção (1.1, item 07) |
| R05 (CCT/8h) como âncora de R08 | Bloco 1 | **Substituída** | CCT só em BRL/dia; R05 ilustrativa (1.1, item 01) |
| C09 premium 250–330 como faixa de 4h | Bloco 1 | **Substituída** | Separada por duração: C09, C09b, C09c (1.1) |
| Motor `fluxos.py` com valores padrão | Bloco 1 | **Substituído** por `motor.py` | Sem valores implícitos (1.1, item 04) |
| "IA, mensagens e câmbio pesam pouco" | Blocos 1 e 2 | **Condicionada** | Vale só para o variável (1.1) e depende do modelo: até 24% da receita (3.1, item 6) |
| "resultado_caixa_piloto" | Bloco 1.1 (`mensal`) | **Corrigida (errata)** | Usava CAC amortizado; era econômico. `mensal_v2` separa quatro leituras (2.1, item 2) |
| Degrau de FTE ao custo de SAC para todas as funções | Bloco 2, B04 | **Corrigida (errata)** | Custo por função (2.1, item 5) |
| "Mediana → maior" como faixa B de mercado | Bloco 2, B02 | **Condicionada** | Mediana da amostra não representativa; promoções separadas (2.1, item 1) |
| "A faixa B sustenta…" / "exige preço acima de B" | Bloco 3, B05 | **Substituída** | B não é limite; preço necessário por meta (3.1, item 1). **Não tratar B como teto comercial.** |
| 6h e 8h negativas | Blocos 2 e 3 | **Condicionada** | Dependente de parâmetros (positiva em 6h no favorável); não recomendar exclusão (3.1) |
| 8h em dois dias: R$21,32/h comprometida | Bloco 3 | **Corrigida (errata)** | Um deslocamento só; correto R$16,38 (3.1, item 5) |
| Menor escala por grade de 10, só primeiro ponto | Bloco 3 | **Substituída** | Varredura inteira, todos os intervalos (3.1) |
| Delegação "integral só no favorável, ~290/mês" | Bloco 3 | **Condicionada** | Alternativas progressivas e envelope (3.1, item 3); A4/A5 em degraus nunca são as melhores |
| Desconto de recorrência | Bloco 3 | **Reforçada** | Piora o caixa mesmo com retenção maior (3.1, item 4) |

**Item 2 da autorização:** a alternativa economicamente mais favorável entre as simuladas (ex.: A2) **não** é alternativa rentável nem operacionalmente disponível: "por demanda" e P13 não foram verificados.

### 3.3 Premissas

- Registros versionados (cada bloco usa o seu, todos preservados):
  - `config/parametros.csv` (Bloco 1, 91);
  - `parametros-v1.1.csv` (121);
  - `parametros-v2.csv` (124);
  - `parametros-v2.1.csv` (137);
  - **`parametros-v3.1.csv` (149, vigente)**.
- Logs: `config/reclassificacoes*.csv`.
- K da IC04-A nunca imputados; faixas H separadas.

### 3.4 Limitações

- Nenhum dado de operação real.
- Amostra de preços não representativa.
- Escopos não equivalentes.
- Coortes determinísticas.
- Alternativas de delegação não verificadas.
- Fronteiras de jornada sem validação jurídica.
- Base tributária não definida (T-A × T-B).
- 88 de 91 imagens da IC04-A não inspecionadas.
- Lacunas: `resultados/registro_lacunas.csv` (43) e `evidencias/lista-verificacao-chatgpt.md`.

## 4. Arquivos e commits relevantes

**Materiais originais** (branch de origem `claude/materiais-ic04b`, presentes nesta branch; conferir com `04-investigacoes/MANIFESTO.sha256` a partir da raiz do repositório):

| Pacote | SHA-256 |
|---|---|
| `04-investigacoes/IC03/originais/laboratorio-dimensionamento-ic03.tar.gz` | `cbfc29539801abf4f56a3bccbd0d42651f917e791381839539eeb7e9b42b1757` |
| `04-investigacoes/IC03/originais/ic03-complementacao-v1.1.tar.gz` | `a59461e9b417e78479f35fb7ee33174e036a3e117ed1a2448862b902ab1e1c91` |
| `04-investigacoes/IC04/originais/Marilene-IC04-Etapa-A-SP-completo.zip` | `112549da06309aa27abfd1143db3dbb728ff47a1d962d0a03f146d0866e662f7` |

**Commits** da branch `claude/ic04b-laboratorio`, em ordem:
- `cf6404d`: base, manifesto dos materiais;
- `9dbbe76` e `1ddd6d5`: passagem e autorização;
- `8140eb4` e `1c69343`: Bloco 1;
- `4ac0ab9`: parecer 1;
- `1ce0313`: Bloco 1.1;
- `a783f78`: Bloco 2;
- `70e82d4`: parecer 2;
- `99349b9`: Bloco 2.1;
- `ebe6d34`: Bloco 3;
- `46d30ba`: parecer 3;
- `1074d43`: Bloco 3.1;
- `8f6b2cc`: autorização do Bloco 4;
- o commit desta passagem (informado à sessão de origem).

**Código** (`lab/`), só biblioteca padrão:

| Módulo | Função |
|---|---|
| `comum.py` | utilitários |
| `preparar_entradas.py` | confere hashes e extrai com segurança |
| `inventario.py`, `harmonizacao.py`, `lacunas.py`, `registro.py`, `fluxos.py`, `dominantes.py`, `executar_bloco1.py` | Bloco 1 |
| `registro11.py` | carga e validação dos registros v1.1+ |
| `motor.py` | motor oficial |
| `pagamentos.py` | catálogo por produto |
| `fronteiras.py` | raízes, descontinuidades, tangências e limites |
| `caixa.py` | caixa diário |
| `executar_bloco11.py`, `bloco2.py`, `bloco21.py`, `bloco3.py`, `bloco31.py` | blocos seguintes |

- **Testes** (`testes/`): `test_bloco1.py` (34), `test_bloco11.py` (54), `test_bloco2.py` (12), `test_bloco21.py` (21), `test_bloco3.py` (12), `test_bloco31.py` (16).
- **Resultados:** `resultados/` (Bloco 1) e `resultados/bloco1.1`, `bloco2`, `bloco2.1`, `bloco3`, `bloco3.1`.
- **SHA esperados:** `config/MANIFESTO-RESULTADOS.sha256` (47 CSVs publicados).

## 5. Decisões pendentes [P] (nenhuma tomada pelo laboratório)

1. Meta de atratividade (líquido por hora comprometida) a validar com profissionais. Preço para 6h e 8h.
2. Estrutura de repasse (por hora, visita + hora, mínimo garantido). Escada de preço por duração.
3. Política para duas visitas por dia (jornada, pausa, trecho) e para serviços ≥ 8h.
4. Caminho de delegação (A0 → A2 → …) e escala mínima aceitável.
5. Desconto de recorrência.
6. Base tributária e enquadramento (parecer profissional). Fornecedor de pagamentos.
7. Pendências da IC03: P-13, P-15, pesada × extras, validação jurídica das fronteiras, cálculo automático.
8. Ordem das medições (item 6 do 3.1; revisar no B08).

## 6. Reprodução

```bash
cd 04-investigacoes/IC04/IC04-B
# (a) materiais: originais versionados nesta branch; conferir a partir da raiz do repositório
(cd ../../.. && sha256sum -c 04-investigacoes/MANIFESTO.sha256)
# (b) extração isolada (diretório NOVO, fora do repositório; recusa '..', links e dispositivos;
#     também extrai o zip de mercado aninhado da IC04-A)
python3 -I lab/preparar_entradas.py /caminho/scratchpad/entradas
export IC04B_ENTRADAS=/caminho/scratchpad/entradas
# (c) regenerar cada bloco
python3 -I lab/executar_bloco1.py        # usa IC04B_ENTRADAS
python3 -I lab/executar_bloco11.py
python3 -I lab/bloco2.py
python3 -I lab/bloco21.py                # usa IC04B_ENTRADAS
python3 -I lab/bloco3.py
python3 -I lab/bloco31.py                # cerca de 10 s
# (d) todos os testes, inclusive os 10 que são pulados sem IC04B_ENTRADAS
python3 -I -m unittest discover -s testes -v      # esperado: 149 testes, OK, 0 pulados
# (e) conferir os resultados com o manifesto
(cd resultados && sha256sum -c ../config/MANIFESTO-RESULTADOS.sha256)
```

- **Os 10 testes pulados sem materiais:** 6 de `test_bloco1.TestInventario` (hashes, manifestos internos, contagens, classes, K vazios, origens) e 4 de `test_bloco21.Item1Comparabilidade`.
- **Resultado esperado da regeneração completa a partir do HEAD** (conferido nesta sessão): 45 de 47 CSVs idênticos.
  - Diferem `bloco2/b04_custos.csv` (só o texto da nota de amortização) e `bloco2/registro_parametros_v2.csv` (cópia do registro v2.1). O motivo: o Bloco 2.1 moveu os literais do `bloco2.py` para o registro v2.1, com valores iguais.
  - Os dois arquivos publicados se reproduzem exatamente no commit `a783f78`.
  - Depois de conferir, restaure-os com `git checkout -- resultados` para preservar os publicados.
- `resultados/testes_*.txt` contêm tempos de execução e não entram no manifesto.
- Remova os `__pycache__` antes de publicar.

## 7. Escopo, limites e entregáveis do Bloco 4

Fonte: `00-AUTORIZACAO-BLOCO4.md`.

**Antes de iniciar:**
- verificar a integridade dos materiais;
- confirmar a compreensão do escopo;
- reproduzir os testes, inclusive os 10 pulados;
- informar ao fundador o consumo, o contexto e a estimativa de duração;
- comunicar o início.

**Consolidação (item 2):**
- preservar os resultados anteriores;
- usar a tabela do §3.2 para marcar o que foi corrigido, substituído ou condicionado;
- **não tratar B como teto comercial**;
- não homologar preços, remuneração, modalidades, descontos ou delegação;
- distinguir a alternativa mais favorável entre as simuladas de uma alternativa rentável e disponível.

**B07 Investimento (item 3):**
- alternativas progressivas por etapa: preparação, validação operacional, validação comercial, estabilização e crescimento;
- separar desembolso, trabalho não remunerado do fundador, subsídios, capital de giro, reservas e custo de obter evidência;
- nenhum orçamento aprovado.
- Insumos: `bloco2.1/caixa_*`, `bloco3.1/item4_coortes.csv`, `item3_*`, S04, W01–W07.

**B08 Validação (item 4):**
- reordenar as medições por quatro critérios separados: impacto econômico, custo e dificuldade, momento de obtenção, dependências;
- separar o que é verificável antes do piloto (ex.: base tributária, tarifas oficiais) do que exige recrutamento, operação ou acompanhamento longitudinal;
- distinguir ausência de evidência, evidência insuficiente e evidência desfavorável;
- critérios para continuar, ajustar, suspender ou interromper cada etapa.
- Insumos: `bloco3.1/item6_*`, `bloco3/b06_sensibilidade*`.

**Auditoria e entrega (item 5):**
- auditoria matemática e metodológica prevista no comando (§8: fórmulas, unidades, sinais, arredondamentos, consistência entre tabelas, dupla contagem, casos extremos, comportamentos esperados);
- consolidar os 18 entregáveis do comando (§10), incluindo os blocos complementares, num pacote organizado e rastreável em `pacote/`;
- o pacote leva `MANIFESTO.sha256`, gerado com `find . -type f ! -path ./MANIFESTO.sha256 | sort | xargs -d '\n' sha256sum`. A extração deve ser verificada com `sha256sum -c` e o SHA-256 do tar.gz informado ao fundador;
- material autossuficiente para o Conselho (entregável 17), preservando resultados desfavoráveis, contrapontos, hipóteses e lacunas.

**Limites (item 6 e anteriores):**
- nenhum desembolso externo;
- buscas no teto acumulado de 40 (10 usadas);
- originais preservados;
- só esta branch, sem merge, sem `main`, sem produção;
- sem chaves de API existentes e sem alterar a rede;
- varredura de credenciais e dados pessoais antes de cada publicação;
- sem novas investigações amplas nem implementação;
- CONTINUIDADE.md atualizado;
- comunicar espontaneamente o início, os impedimentos e a conclusão à sessão de origem (send_message `@parent`);
- **após publicar e verificar o pacote final, parar e aguardar deliberação do fundador.**
