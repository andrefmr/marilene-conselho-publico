# CONTINUIDADE — IC04-B

Atualizar ao final de cada bloco (item D da autorização).

## Estado atual

- **Etapa:** Blocos 1 a 4 concluídos. **Laboratório parado, aguardando deliberação do fundador.** Nenhuma outra etapa iniciada.
- **Data:** 12/12/2026.
- **Branch:** `claude/ic04b-laboratorio`, criada a partir de `cf6404d` (`claude/materiais-ic04b`).

## Bloco 0 — Preparação e passagem (sessão de planejamento)

**Trabalho realizado**
- Comando integral e autorização registrados em `00-COMANDO-IC04-B.md` e `00-AUTORIZACAO-IC04-B.md`.
- Regras permanentes, materiais, verificações e plano aprovado registrados em `00-PASSAGEM-NOVA-SESSAO.md`.

**Resultados e decisões metodológicas**
- Metodologia em quatro blocos aprovada pelo fundador, com ponto de controle obrigatório depois do Bloco 1.
- Cenários determinísticos, sem probabilidades sem base empírica.

**Premissas utilizadas:** nenhuma ainda.

**Testes realizados:** só a verificação de integridade dos três pacotes de entrada (ver a passagem, §3).

**Lacunas**
- A01 a A07 (comando, §5) e L01 a L09 (IC04-A).
- Decisões pendentes da IC03: P-13, P-15, matriz pesada × extras, validação jurídica.
- 88 imagens da IC04-A não inspecionadas.
- Autorização cortada no item D: **resolvido**. O fundador enviou a complementação oficial (itens D completo e E), transcrita em `00-AUTORIZACAO-IC04-B.md`.

**Buscas usadas:** 0 de 40.

**Custo:** US$ 0.

**Commits:**
- `9dbbe76`: passagem inicial.
- Commit seguinte: atualização da autorização com a complementação oficial.

**Consumo e duração:** preparação feita na sessão de planejamento, cerca de 15 min pelo relógio do contêiner; o tempo real é maior.

**Próximos passos**
1. A nova sessão, criada pela sessão de planejamento com autorização do fundador, executa **somente o Bloco 1**.
2. Ao concluir o Bloco 1:
   - publicar nesta branch, depois da varredura de credenciais e dados pessoais;
   - preencher a seção do Bloco 1 com: trabalho realizado, resultados e decisões metodológicas, premissas, testes, lacunas, próximos passos, commit, consumo e duração;
   - apresentar ao fundador os 11 itens do ponto de controle (item E da autorização);
   - **parar e aguardar autorização expressa para o Bloco 2.**

## Bloco 1 — Inventário, harmonização, parâmetros, lacunas e metodologia

**Estado:** concluído em 11/12/2026. **Bloco 2 não iniciado: aguarda autorização expressa do fundador.**

**Trabalho realizado**
- Pacotes conferidos com `MANIFESTO.sha256` (3/3) e extraídos fora do repositório, com Python `-I`. Manifestos internos: 38/38, 79/79, 47/47 e 104/104. Originais intactos.
- Inventário:
  - `resultados/inventario_arquivos.csv`;
  - `resultados/inventario_base_ic04a.csv`, com 390 linhas e classes originais preservadas. As URLs não foram copiadas;
  - `resultados/inventario_premissas_ic03.csv`.
- Registro único com 91 parâmetros (`config/parametros.csv`) e log de reclassificações (`config/reclassificacoes.csv`).
- Harmonização:
  - unidades;
  - ponte entre o esforço da IC03 (P01 a P07) e as horas e preços de tela;
  - estrutura do preço de tela (fixo + marginal).
- Mapa de 18 fluxos financeiros, com duas contas e duas estruturas jurídicas.
- Motor de fluxos (`lab/fluxos.py`), triagem de dominantes, registro de 43 lacunas e metodologia matemática.
- Documentos: `docs/01` a `docs/05`, com o ponto de controle em `docs/05-PONTO-DE-CONTROLE-BLOCO1.md`.

**Resultados e decisões metodológicas**
- [I] O preço de tela tem parte fixa por visita (R$55 a R$170) e hora marginal de R$12,50 a R$28,84. Proposta: modelar preço e repasse como visita + hora no Bloco 2.
- [I] Triagem em ponto H: retenção, CAC, taxa e preço, erro de dimensionamento sob preço fechado, suporte humano, repasse e base tributária dominam por serviço; gestão delegável domina por mês. IA, mensagens e câmbio pesam pouco.
- Duas contas: caixa do piloto (fundador como memória) e economia delegável (substituição integral), com as mesmas horas e sem dupla contagem.
- Tributação em cenários T-A (receita própria) e T-B (valor cobrado). O split não define a base.
- K da IC04-A não imputados. Faixas H separadas só para sensibilidade.

**Premissas utilizadas:** todas no registro, com classe. As principais faixas H estão no item 3 do ponto de controle. Nenhuma é preço, repasse ou taxa propostos.

**Testes realizados:** 34/34 aprovados (`resultados/testes_bloco1.txt`). Execução determinística conferida: a repetição gera CSVs idênticos.

**Lacunas:** 43 em `resultados/registro_lacunas.csv`, nenhuma impeditiva. Imagens: 88 de 91 continuam não inspecionadas.

**Buscas usadas:** 0 de 40. Plano de 12 verificações oficiais para o Bloco 2 em `evidencias/lista-verificacao-chatgpt.md`.

**Custo:** US$ 0. Nenhuma API paga, chave do ambiente, alteração de rede ou contato externo.

**Varredura antes da publicação:** padrões de credenciais, e-mails, telefones, CPF e URLs assinadas.
- Nenhuma ocorrência real. Os números longos encontrados são IDs de URLs públicas, que foram retiradas do inventário.
- Restam só três URLs públicas de simulação da Contrataly, com CEP público.

**Commit:** `8140eb4` (Bloco 1). Este registro do hash entrou no commit seguinte.

**Consumo e duração:** cerca de 20 min pelo relógio do contêiner (18:55 às 19:15 UTC); o tempo real é maior. Uma sessão.

**Próximos passos (só com autorização)**
1. Fundador avalia o ponto de controle e autoriza ou ajusta o Bloco 2.
2. Bloco 2:
   - buscas oficiais priorizadas (tributação, MEI, WhatsApp em BRL, encargos, câmbio e IOF, prazos de cartão, split);
   - revisão das faixas H;
   - B01 a B04, com estrutura visita + hora, três posicionamentos, monetização piloto × madura e seis categorias de custo em duas contas.
3. Blocos 3 e 4 conforme o plano.

## Bloco 1.1 — Resposta ao parecer do ponto de controle

**Estado:** concluído em 12/12/2026. O Bloco 1 original foi preservado (commits `8140eb4` e `1c69343`, arquivos intactos).

**Trabalho realizado:** os nove ajustes obrigatórios (01 a 09), cada um com avaliação, correção ou contraponto e testes, em `docs/06-BLOCO-1.1-RESPOSTA-AO-PARECER.md`.
- Registro v1.1: `config/parametros-v1.1.csv`, 121 parâmetros, coluna `base_origem`, log em `config/reclassificacoes-v1.1.csv`.
- Motor oficial a partir daqui: `lab/motor.py`, sem valores padrão.
- Módulos novos: pagamentos por produto, fronteiras não lineares, caixa diário com picos.

**Resultados e decisões metodológicas**
- A alegação de linearidade do Bloco 1 foi corrigida: as fronteiras agora usam varredura mais bisseção, com status.
- O desconto preserva o repasse; o caso contrário só existe como contrafactual marcado.
- D05 e a responsabilidade da Marilene pelo erro de dimensionamento estão implementadas e testadas.
- O custo tecnológico baixo vale só para o variável.
- Ponto ilustrativo H (R$205 por 4h, R$30/h):
  - equilíbrio de 46 serviços/mês com o fundador executando tudo (caixa);
  - 337 com contratação em degraus;
  - 544 na conta econômica delegável;
  - pico de caixa de R$3,9 mil a R$19,7 mil com 100 serviços/mês.

**Premissas:** registro v1.1, todas com classe.

**Testes:** 88/88 aprovados (`resultados/testes_bloco11.txt`).

**Lacunas novas:** F13, F15 e F17 (pagamentos), tratadas por sensibilidade. Nenhuma impeditiva.

**Buscas:** 0 (acumulado 0 de 40). **Custo:** US$ 0.

**Commit:** `1ce0313`. **Duração:** cerca de 8 min pelo relógio do contêiner (03:56 às 04:04 UTC); o tempo real é maior.

**Próximos passos:** Bloco 2 (B01 a B04) com até 20 buscas. Ao final, publicar e parar.

## Bloco 2 — B01 a B04

**Estado:** concluído em 12/12/2026. **Parado: aguarda autorização expressa para o Bloco 3.**

**Trabalho realizado**
- 10 buscas gratuitas registradas em `evidencias/registro-buscas.csv` (limite do bloco 20, acumulado 10 de 40).
- Registro v2: `config/parametros-v2.csv`, 124 parâmetros. Mudanças: DAS-MEI, liquidação do cartão, PTAX, IOF, WhatsApp em BRL, Simples, ISS 10.02, multiplicador CLT e comparador do emprego doméstico.
- `lab/bloco2.py`. Resultados em `resultados/bloco2/`:
  - B01: grade de remuneração e fronteiras de repasse;
  - B02: ofertas comparáveis por duração e posicionamentos;
  - B03: monetização;
  - B04: custos em 6 categorias e 2 contas.
- Relatório: `docs/07-BLOCO2-B01-A-B04.md`, com "onde não funciona" em cada B.

**Resultados e decisões metodológicas** [I/H, não homologados]
- B, por duração (mediana → maior oferta de tela): 4h R$196,90 a 224,75 · 6h R$229 a 245,75 · 8h R$250 a 277,25.
- Repasse máximo suportável com B (após aquisição): 4h até R$39,56/h · 6h até R$29,79/h · 8h até R$26,18/h. Com cliente avulsa: R$18 a 24/h.
- Tensão estrutural: o serviço longo é melhor para a profissional (hora comprometida) e pior para a Marilene (o preço B cresce cerca de R$13 por hora adicional).
- Nenhuma regra de monetização com repasse por hora único fica dentro de B em todas as durações. A estrutura de repasse e a escada de preço pesam mais que o modo de cobrança.
- Custo integral delegável no ponto base: R$73,73 por serviço com 300 serviços/mês, contra receita de R$72,06. Com 50 serviços/mês: R$198,21. O piloto só fecha no caixa sem pagar o fundador.

**Premissas:** registro v2; ponto de cálculo com preço B médio e R$30/h; volumes de 50 e 300 são grade, não demanda.

**Testes:** 100/100 aprovados (`resultados/testes_bloco2.txt`).

**Lacunas:** split do Asaas (F13), antecipação (F17), APIs de identidade, antecedentes (S02), tabela oficial do WhatsApp em BRL, enquadramento tributário (X01), CAC, retenção e remuneração real.

**Buscas:** 10 neste bloco (acumulado 10 de 40). **Custo:** US$ 0.

**Varredura antes da publicação:** sem ocorrências.

**Commit:** `a783f78`. **Duração:** Blocos 1.1 e 2 em cerca de 25 min pelo relógio do contêiner (03:56 às 04:10 UTC); o tempo real é maior.

**Próximos passos (só com autorização)**
- Bloco 3 (B05 e B06):
  - economia unitária por duração e modalidade;
  - fronteiras;
  - escala em quatro níveis;
  - sensibilidade e quatro cenários nomeados;
  - visita + hora e a escada de preço tratadas como cenários.
- Decisões [P] sinalizadas em `docs/07`.

## Bloco 2.1 — Resposta ao segundo parecer (itens 1 a 5)

**Estado:** concluído em 12/12/2026. Resultados anteriores preservados.

**Trabalho e resultados**
- Item por item em `docs/08-BLOCO-2.1-RESPOSTA-AO-SEGUNDO-PARECER.md`.
- Comparabilidade: preço regular, promocional e condição especial separados; escopo não verificado; mediana da amostra marcada como não representativa.
- Caixa: `mensal_v2` com quatro leituras e errata do nome legado. Rampa inicial com necessidade de R$4,6 mil a R$7,8 mil (H).
- Registro v2.1 com 137 parâmetros: hipóteses antes no código agora registradas.
- Fronteiras: descontinuidades, tangências e limites.
- Delegação: custo contínuo × desembolso em degraus por função, com errata do custo do FTE. Na hipótese base, a delegação fica negativa no caixa até 300 serviços/mês.

**Testes:** 121/121 (`resultados/testes_bloco21.txt`). **Buscas:** 0 (acumulado 10 de 40). **Custo:** US$ 0.

**Commit:** `99349b9`. **Duração:** cerca de 5 min pelo relógio do contêiner (04:14 às 04:19 UTC).

**Próximos passos:** Bloco 3 (B05 e B06), depois parar antes do Bloco 4.

## Bloco 3 — B05 e B06

**Estado:** concluído em 12/12/2026. **Parado antes do Bloco 4.**

**Trabalho realizado:** `lab/bloco3.py`, com resultados em `resultados/bloco3/`.
- B05: tensão atratividade × sustentabilidade em 3 estruturas mais metas de líquido por hora comprometida; cenários unitários (avulsa, recorrente, erros de dimensionamento, exceções, T-B, adicional, 2 profissionais, 2 dias, pesada).
- B06: escala em 4 níveis, 4 cenários nomeados, sensibilidade de uma variável por vez.
- Relatório: `docs/09-BLOCO3-B05-B06.md`.

**Resultados** (todos "sob hipóteses H; não comprovados")
- Com preço B, a remuneração por hora comprometida sustentável cai com a duração: 4h até cerca de R$20; 6h e 8h até cerca de R$17 a 19. Acima disso, o preço precisa sair de B. A remuneração não foi reduzida para obter viabilidade.
- 8h com 2 profissionais ou em 2 dias fica pior que 1 profissional.
- Escala:
  - caixa do piloto com o fundador não remunerado empata com 30 (favorável) a 130 (base) serviços/mês;
  - delegação integral no caixa só fecha no favorável (cerca de 290/mês, 145 clientes e 29 profissionais);
  - no base não fecha até 3.000/mês;
  - adverso e severo não fecham em nenhuma escala.
- Dominantes: retenção, CAC, repasse, erro de dimensionamento, perdas, preço e base tributária.

**Premissas:** registro v2.1. Mix 50/35/15 (H). Operação delegada com papel acumulado e suporte de operação madura.

**Testes:** 133/133 (`resultados/testes_bloco3.txt`). Determinismo conferido.

**Lacunas:** as mesmas do Bloco 2. Nenhuma nova impeditiva.

**Buscas:** 0 (acumulado 10 de 40; do limite de 5 desta etapa, nenhuma usada). **Custo:** US$ 0.

**Commit:** `ebe6d34`. **Duração:** cerca de 4 min pelo relógio do contêiner (04:19 às 04:23 UTC); o tempo real é maior.

**Próximos passos (só com nova deliberação)**
- Bloco 4: B07 (investimento por etapa e valor da evidência), B08 (critérios de continuidade que distinguem ausência, insuficiência e evidência desfavorável), auditoria matemática, consolidado para o Conselho e pacote com manifesto.
- Decisões [P] sinalizadas em `docs/09`.

## Bloco 3.1 — Complementação do terceiro ponto de controle

**Estado:** concluído em 12/12/2026. **Parado antes do Bloco 4.**

**Trabalho realizado:** `lab/bloco31.py`, registro v3.1 (149 parâmetros), resultados em `resultados/bloco3.1/`, relatório em `docs/10-BLOCO-3.1-COMPLEMENTACAO.md`. Sete itens do parecer 3 tratados.

**Resultados e decisões metodológicas** (sob H)
- B deixa de ser tratada como limite. O preço necessário foi calculado para cada meta de líquido (R$15 a 30/h comprometida) e de contribuição (R$0 a 20). Com R$20/h e +R$10, o preço fica 9% a 11% acima da amostra em 6h e 8h; aceitação não presumida. Não se recomenda excluir 6h e 8h.
- Duas visitas de 4h favorecem as duas partes, mas passam de 10h comprometidas com deslocamentos realistas.
- Delegação progressiva: A2 (tecnologia e atendimento por demanda) domina a partir de ~200 serviços/mês com o fundador precificado. A contratação em degraus nunca é a melhor na grade. Nenhum retorno ao prejuízo até 3.000. "Por demanda" é hipótese.
- Coortes: o desconto de recorrência piora o caixa mesmo com retenção maior.
- Erratas:
  - serviço em dois dias: o líquido/h comprometida de 8h passa de R$21,32 para R$16,38;
  - "IA pesa pouco" vira conclusão dependente: até 24% da receita com Sonnet e tokens no máximo.
- Robustas: cliente avulsa com CAC de R$80; duas profissionais × uma; D05. Dependentes: 6h e 8h; IA.

**Preservação:** o motor recebeu `dias_por_servico`. Regenerar os Blocos 1.1 e 3 dá CSVs idênticos (sha256 conferido). Nenhum resultado publicado foi sobrescrito.

**Testes:** 149/149 (`resultados/testes_bloco31.txt`). Determinismo conferido.

**Buscas:** 0 (acumulado 10 de 40). **Custo:** US$ 0.

**Commit:** `1074d43`. **Duração:** cerca de 8 min pelo relógio do contêiner (05:37 às 05:45 UTC); o tempo real é maior.

**Próximos passos (só com deliberação):** Bloco 4 (B07, B08, auditoria, consolidado e pacote), usando o item 6 como base dos critérios de validação.

## Encerramento da sessão executora dos Blocos 1 a 3.1 (12/12/2026)

- **Passagem:** `00-PASSAGEM-BLOCO4.md` (estado, comandos e pareceres, conclusões corrigidas, substituídas ou condicionadas, commits e SHA, decisões [P], reprodução, escopo do Bloco 4).
- **Novo:** `config/MANIFESTO-RESULTADOS.sha256` com os SHA dos 47 CSVs publicados. Na regeneração completa a partir do HEAD, 45 saem idênticos e 2 diferem por motivo documentado (ver passagem §6).
- **Testes:** 149/149 com materiais (0 pulados); 139 sem materiais (10 pulados).
- **Consumo:** buscas 10 de 40; custo externo US$ 0; nenhuma API paga, chave ou alteração de rede.
- **Contexto:** a janela desta sessão foi muito usada ao longo de seis blocos. A sessão de origem estimou cerca de 427 mil tokens de 1 milhão às 04:13 UTC, e o uso cresceu depois. Por isso o Bloco 4 vai para uma nova sessão.
- **Duração desta sessão pelo relógio do contêiner** (o tempo real é maior):
  - 11/12, 18:55–19:15: Bloco 1;
  - 12/12, 03:56–04:23: Blocos 1.1 a 3;
  - 05:37–05:45: Bloco 3.1;
  - 06:12–06:16: passagem.
- **Próximo passo:** a nova sessão verifica materiais e testes (inclusive os 10 pulados), informa consumo, contexto e estimativa ao fundador e executa o Bloco 4. Ao final, para.

## Bloco 4 — B07, B08, consolidação e auditoria

**Estado:** concluído em 12/12/2026 pela sessão executora do Bloco 4 (nova sessão, autorizada em `00-AUTORIZACAO-BLOCO4.md`). **Parado: aguarda deliberação do fundador.**

**Etapa 0 (antes do trabalho)**
- Leitura integral de passagem, autorizações, comando, pareceres e continuidade.
- Materiais: `04-investigacoes/MANIFESTO.sha256` 3/3 OK; extração isolada no scratchpad, fora do repositório, com Python `-I`.
- Testes: 149/149, **0 pulados** (incluídos os 10 antes pulados). Regeneração: 45/47 CSVs idênticos; os 2 do Bloco 2 diferem pelo motivo documentado. Publicados restaurados com `git checkout -- resultados`.
- Sessão de origem informada do escopo, integridade, testes, consumo e estimativa antes do início.

**Trabalho realizado**
- Registro `config/parametros-v4.csv`: v3.1 (149) sem alteração + 20 hipóteses H (ETP1–ETP6 para etapas; EVD-* para custos e volumes de evidência).
- `lab/bloco4.py` → `resultados/bloco4/`:
  - B07: `b07_etapas.csv` (E0–E5 × cenários × execução; seis componentes separados) e `b07_alternativas_investimento.csv` (I1–I5; três pontos de meses; duas leituras de escolha);
  - B08: `b08_fronteiras_decisao.csv`, `b08_medicoes.csv` (15 medições, quatro critérios separados, três estados de evidência), `b08_criterios_etapas.csv`;
  - `consolidacao_conclusoes.csv` (18 conclusões revistas) e `auditoria_automatica.csv`.
- `lab/auditoria.py` → `resultados/bloco4/auditoria_par8.csv` (37 verificações do §8).
- Documentos: `docs/11` (B07 e B08), `docs/12` (auditoria), `docs/13` (consolidação), `docs/14` (resumo executivo), `docs/15` (documento para o Conselho), `docs/00` (índice dos 18 entregáveis). `LEIA-ME.md` atualizado. Manifesto `config/MANIFESTO-RESULTADOS-v4.sha256` (55 CSVs).
- Pacote final (entregável 18): `pacote/IC04-B-pacote-final.tar.gz`, SHA-256 `c7675958e1b24a6c9a4ba666002931dfb9efda3c6f3aeafd1fc04bbe36020a7f`, 129 arquivos no `MANIFESTO.sha256` interno, gerado do commit `fd320ce`. Verificado por extração (129/129) e `sha256sum -c`. Detalhes em `pacote/VERIFICACAO.md`. Este registro do SHA entrou no commit seguinte ao do conteúdo empacotado e, por isso, não está dentro do pacote.

**Resultados e decisões metodológicas** (sob H; nada homologado)
- B07: na validação, o maior investimento é o tempo do fundador (base, até E3: ≈R$107 mil e ≈2.000 h, contra ≈R$27 mil de necessidade de caixa). A0 em 300/mês exige ~238 h/mês (acima de P11 máx.). No adverso, ignorar critérios de parada leva de R$24 mil (I1) a R$1,66 milhão (I5). Nenhum orçamento aprovado.
- B08: ordem por dependências → momento → impacto. Pré-piloto: base tributária, tarifas oficiais, fronteiras jurídicas. Retenção: maior impacto, começa na primeira cliente e conclui por último. Fronteiras no base: ≥ 4,21 serviços/cliente e CAC ≤ R$76.
- Consolidação: B não é teto; A2 é a melhor entre as simuladas, não rentável e disponível comprovada.
- Auditoria: nenhum erro que inverta conclusões. Achados quantitativos: **A2** (entrevista da profissional contada como caixa nos blocos anteriores; equilíbrio A0 base 127 → 111/mês) e **A5** (mix de durações muda o sinal e não estava na sensibilidade; incluído como M15). Resultados anteriores preservados.

**Premissas:** registro v4; etapas, volumes, meses, custos de pareceres e volumes informativos são faixas H, não plano, meta nem prazo.

**Testes:** 178/178, 0 pulados (`resultados/testes_bloco4.txt`; 29 novos em `testes/test_bloco4.py`). Determinismo conferido. Os 47 CSVs publicados dos Blocos 1 a 3.1 seguem intactos.

**Lacunas:** as 43 anteriores; custos de pareceres e testes de canal sem cotação (contato com fornecedores não autorizado); volumes informativos sem dimensionamento estatístico (não há variância observada).

**Buscas:** 0 neste bloco (acumulado 10 de 40). **Custo:** US$ 0. Nenhuma API paga, chave, alteração de rede, contato externo ou alteração de produção.

**Varredura antes de cada publicação:** padrões de chaves, tokens, e-mails, CPF, telefones e URLs assinadas: sem ocorrências.

**Commits:** `2b41407` (B07 e B08), `950da43` (auditoria), `fd320ce` (consolidação, resumo, documento para o Conselho), commit do pacote final (este registro).

**Consumo e duração:** relógio do contêiner 06:15–06:35 UTC aproximadamente (o tempo real é maior). Contexto desta sessão: cerca de 200 mil tokens de 1 milhão ao fim da consolidação.

**Próximos passos (só com deliberação do fundador)**
1. Avaliação independente do Conselho com `docs/15` e o pacote.
2. Decisões [P] listadas em `docs/15` §11.
3. Nenhuma nova etapa iniciada.
