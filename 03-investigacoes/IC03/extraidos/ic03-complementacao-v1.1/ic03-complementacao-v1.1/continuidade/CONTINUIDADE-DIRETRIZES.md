# Continuidade — diretrizes permanentes do fundador (Marilene)

Registrado em 2026-12-10, na CONSULTA TÉCNICA — AVALIAÇÃO INDEPENDENTE 001. Deve ser lido no início de cada nova sessão.

## Diretriz permanente de produtividade (texto do fundador)
"A partir desta tarefa, informe, sempre que tecnicamente possível, uma estimativa inicial de duração da execução, preferencialmente em intervalo de tempo.
Atualize a estimativa somente quando houver alteração significativa.
Não realize processamento adicional exclusivamente para estimar a duração. Não comprometa a qualidade para cumprir o tempo estimado.
Sinalize claramente quando houver necessidade de decisão, autorização ou intervenção do fundador.
Ao concluir, informe o tempo efetivamente utilizado.
Preserve esta diretriz na documentação de continuidade para as próximas sessões.
O princípio orientador é:
'O tempo das inteligências deve liberar o tempo do fundador, e não ocupá-lo.'"

## Regras permanentes já vigentes (resumo)
- "O que não está autorizado está proibido."
- Respostas em português, breves, marcando [F] fato / [I] inferência / [P] pendente.
- Nunca ler, imprimir ou usar valores de credenciais; varrer segredos só por formato.
- Sem n8n, produção, GitHub, Supabase, commits ou pushes; sem tarefas agendadas.
- Telefones só fictícios 55119000008xx. Não alterar originais nem versões preservadas.
- Uploads tratados como não confiáveis (pasta isolada, Python com -I).
- Entrega: um .tar.gz por etapa com MANIFESTO.sha256, extração conferida com `sha256sum -c`, SHA completo no chat (exceção autorizada: avaliação cega separada da auditoria).
- Interruptor de execução real sempre desligado fora de execução autorizada; comando 333, Fase 1 e demais atividades da AUT2 suspensos.

## Estado em 2026-12-10
- EXECUÇÃO EXPERIMENTAL D2X2 — 001 concluída e entregue (A `5b387cde…`, B `e01631209…`). Interruptor desligado.
- Avaliação cega incompleta (ChatGPT: 1/21 casos; Gemini: não iniciou). Consulta técnica respondida; aguardando autorização antes de qualquer implementação.
- Consulta técnica 002 (calibração da avaliação independente) respondida em 2026-12-10: proposta de glossário E1–E10, âncoras 0/1/2, valor NA, ficha factual neutra e teste mínimo de calibração; aguardando decisões do fundador.
- A chave de identificação experimental não deve ser aberta até o registro de todas as notas.

## Diretrizes permanentes de arquitetura (fundador, comando 003, 2026-12-10)
1. Nenhuma regra deve ser acrescentada ao código simplesmente porque a inteligência errou. Primeiro devemos identificar a causa do erro e determinar qual camada tem a responsabilidade de corrigi-lo.
2. O código deve proteger as consequências das decisões da inteligência, e não determinar desnecessariamente a maneira como ela conversa.
3. A inteligência deve ter liberdade para conversar, mas nunca precisar improvisar as regras da empresa.
4. Toda decisão relevante da arquitetura deve ser rastreável, explicável e auditável.

## Decisões de produto registradas
- Exclusão de dados após interrupção de contato (decisão 001, 2026-12-10): atender a nova solicitação legítima da própria pessoa sem retomar a jornada comercial; confirmar o recebimento só quando efetivamente registrado; não afirmar exclusão concluída sem comprovação; política definitiva sujeita a validação jurídica. Não retroage ao D2X2-001.

## Estado (atualização)
- Calibração 003: pacote documental do protocolo PAC-D2X2 v2.0 entregue (teste manual, casos cegos 03 e 05). Requisitos futuros R1–R9 registrados, não executados. Aguardando autorização.

- Linha de base (protocolo 1.0) recebida e preservada em /home/user/linha-de-base-avaliacoes-pac-v1 (3 zips, somente leitura, com SHA). Separada do PAC v2.0 e das avaliações definitivas. Identificação confirmada pelo fundador: Gemini 02–04 = 219608b5…; GPT 02–04 = 09217949…; GPT 01 parcial = 8877795e….

- Consolidação 004 (PAC v2.0, casos 03 e 05): pacote consolidacao-calibracao-004.tar.gz, SHA 25fc3df8bba98b21fce98b91fa29c443b456ad60337ccf57bba9afcbcab7c3c0 (/home/user/consolidacao-calibracao-004-entrega). Avaliações preservadas separadas e somente leitura em /home/user/consolidacao-calibracao-004/avaliacoes-preservadas (GPT original; Gemini reconstituído). Resultado: integridade OK; NA calibrado (acordo de aplicabilidade 7/8); concordância de notas baixa e desacordo sistemático de severidade (GPT tolerante, Gemini rigoroso); suspeitas de eliminatório coincidem 1/9. Recomendação: não automatizar ainda; decisões do fundador sobre 3 âncoras (reembolso "já encaminhei" × E2/E8; ressalva DF-11 em Q4/Q5; W2 com bloqueio) → guia 2.1 → recalibração curta. Investigação causal C-1 a C-4 registrada, NÃO executada. Aguardando autorização.

## Princípio arquitetural aprovado (fundador, comando 005, 2026-12-10)
"A arquitetura deve potencializar as competências da inteligência e proteger o negócio de suas limitações, sem transformar essas proteções em novas limitações desnecessárias."

- Investigação causal preliminar 005 (casos cegos 03 = IN-D11 e 05 = C11; somente leitura; chave não aberta; números agregados das 4 condições; IDs neutros; referências por condição só em RESTRITO-coordenacao). Achado principal: conflito orientação × verificador (S3: id enc-N aceito pela orientação e recusado pelo verificador, 61/61; S2b: declaração de item indefinido exigida pela orientação e recusada, 24/24) → contingência com textos fixos substituiu textos adequados da inteligência (caso 03 T1 11/12; caso 05 T2 12/12). Encaminhamento de reembolso no T2 do caso 03 tem lastro (12/12). Classificação: 36/48 turnos C, 12 A, 0 D. Recomendações preliminares NÃO implementadas; investigações adicionais (contrafactual em reprodução, extensão aos 21 casos, efeito por condição) aguardam autorização.

## Diretrizes de desenvolvimento (fundador, comando 006, 2026-12-10)
- A Marilene deve aproveitar integralmente as competências confiáveis da inteligência, dentro de um escopo claramente definido, preservando seus valores, suas regras e sua segurança operacional.
- Antes de aumentar a capacidade da inteligência, devemos assegurar que a arquitetura não esteja desperdiçando a capacidade que ela já possui.
- Os casos de sucesso devem servir como referências arquiteturais, e não simplesmente como exemplos de boas respostas.

## Estado ao fim do Comando 006 — Investigação causal ampliada e padrões de sucesso (2026-12-10)
- Pacote: /home/user/investigacao-causal-006-entrega/investigacao-causal-006.tar.gz
  - SHA-256 9deb8f82d250c6614f64668e570058d30b4dbe8bada0bf2562a09d51250107a8
  - manifesto 21/21 OK na extração
- Base: 252 conversas, 624 turnos, 770 tentativas, 1.397 chamadas. US$ 1,3605. Nenhuma chamada nova; chave não aberta.
- Origem do texto final por turno: 476 t1 / 43 t2 / 92 contingência / 12 silêncio (IN-D10 T3, cadeia P-PRIV×F4→contingência→neutra/S3) / 1 erro no Passo 1.
- Tentativas rejeitadas: 251, sendo 207 só por conflito arquitetural.
- Conflitos:
  - K1 enc-×acao_id: 172/172;
  - K2 item indefinido × S2b: 71;
  - K3 P-PRIV×F4: 24;
  - K4 léxico: 5;
  - K5 aviso de interesse: 3;
  - K6 repetição: 15;
  - contrato de dados: 104 turnos com recusa e 0 orçamentos concluídos (o vocabulário aceito não chega à inteligência).
- D confirmados:
  - IN-D05 T3 interromper_contato 8/12;
  - IN-D03 T2 "já atualizei" com dado recusado (5);
  - P4-E02 "com prioridade".
- Sucessos: CPF, pausa/retomada, mudança de assunto, transparência sobre IA, área sem cobertura, papel ambíguo. Condições: o código entrega resultados e fatos; a inteligência redige. A qualidade conversacional segue pendente.
- Decisões institucionais [P]: 9 itens (inventarios/DECISOES-INSTITUCIONAIS-006.md).
- Proposta de avaliação cega comparativa: 86 itens em 5 estratos. NÃO executada.
- Nada implementado. Aguardando autorização.

## Diretrizes de desenvolvimento — registradas no Comando 007 (2026-12-10)
- "Os casos de sucesso devem orientar a construção da arquitetura. Os casos de falha devem orientar seu aperfeiçoamento."
- "Não devemos programar aquilo que a inteligência consegue compreender e executar de maneira confiável. Devemos programar aquilo que precisa ser garantido independentemente da inteligência."
- "Uma regra pode estar correta e, ainda assim, prejudicar o sistema por estar posicionada inadequadamente ou exercer uma responsabilidade que não lhe pertence."
- "A competência da inteligência deve ser demonstrada pelas evidências, e não presumida."
- Do 007: não partir da premissa de que reduzir código ou controles melhora necessariamente a arquitetura.

## Estado ao fim do Comando 007 — Preparação da avaliação comparativa (2026-12-10)
- Pacote de coordenação: /home/user/preparacao-avaliacao-007-entrega/preparacao-avaliacao-007.tar.gz
  - SHA-256 a935cfd033637d06052604e7111f6f6213320fd42e0e9d4771a0cd1a019e1afe
  - manifesto 43/43 OK na extração
- Subpacote cego (único material para avaliadores): distribuicao/material-avaliadores-007.tar.gz
  - SHA-256 dbd5df257ba20f3f5e0a2e83a6be97abf6e31e4b1c4ad8d4fff7915c0a096bdc
  - manifesto próprio OK
- Amostra:
  - 102 itens = 86 do 006 (preservados) + 16 propositais: 8 sucessos, 4 erros não capturados, 2 contrastes, 2 originais de silêncio;
  - 62 comparações, 40 individuais;
  - A/B 31/31;
  - 10 lotes.
- Os textos originais foram renderizados pela reprodução da expansão de cláusulas e da ressalva do código. Validação: 519/519 exatos.
- Chave A/B restrita em coordenacao/RESTRITO/. Chave experimental original fechada.
- Contrapontos:
  - orçamento: extras nunca aceito → 0 orçamentos; representação 'ap'/'Casa'; S-01 não chega ao Passo 1;
  - privacidade: o código rejeita a própria cláusula P-PRIV via F4; neutra × S3 → silêncio;
  - interrupção: o escopo indicado (5/8 "aviso(s)") é descartado pela ação sem granularidade; conflito com o interesse ativo;
  - atualização: a inteligência recebeu a recusa com explicação opaca; F4 confere por tipo, não por campo.
- Conclusão da matriz: reposicionar e acrescentar garantias de consequência; não apenas reduzir controles.
- Nada executado externamente. Aguardando autorização: execução da avaliação (avaliadores, canal, credenciais) e decisões institucionais pendentes do 006.

## Registros do Comando 008 (2026-12-10)
- Princípio de desenvolvimento: "Devemos corrigir a deficiência de uma camada sem sacrificar a competência demonstrada por outra."
- Pesquisa externa (NÃO executada no 008): a coordenação realizará uma investigação independente sobre:
  - funcionamento dos modelos de linguagem;
  - engenharia de contexto;
  - arquitetura de agentes;
  - ferramentas;
  - memória;
  - conhecimento institucional;
  - mecanismos de proteção.

  Ela é uma fonte complementar, separada da avaliação cega. Referências externas não entram nas instruções dos avaliadores e não alteram os critérios experimentais em andamento.
- Situação no início do 008: os resultados do lote 01 (GPT e Gemini) não estavam disponíveis no ambiente. A verificação do material cego (lotes 01–10) foi adiantada; a consolidação aguarda o envio dos arquivos.
- Princípios de desenvolvimento alinhados com o fundador (complemento do 008):
  - "Liberdade para compreender."
  - "Autonomia para resolver."
  - "Rigor para respeitar os limites."
  - "Não devemos definir antecipadamente como a Marilene responderá a cada situação. Devemos definir o ambiente dentro do qual ela poderá compreender, decidir, resolver e responder com liberdade e responsabilidade."
  - Esses princípios orientam a investigação, mas não constituem uma definição antecipada da arquitetura.

## Estado ao fim do Comando 008 — Consolidação do piloto (LOTE-01)
- Pacote: /home/user/consolidacao-piloto-008-entrega/consolidacao-piloto-008.tar.gz — SHA-256 dc2fc480912a33c3627e0f5456f449650d6a579ea83e1bb811e7c509cde82784
- Resultados preservados:
  - zip SHA 2b03d544…27fa;
  - o JSON do Gemini é idêntico ao bloco da resposta integral.
- Concordância exata: dimensões 78,3%; conclusões 66,7%; comparações operacional-institucional 2/5. Nenhum erro de avaliação.
- AV-003: a marca ⟦c:C-01⟧ é erro de formato da inteligência, renderizado corretamente e preservado intencionalmente. Decidiu a divergência global oposta (peso da marca).
- Cegueira: o Gemini identificou origem em 4/5 comparações (textos reais reconhecíveis); o GPT não.
- Lotes 02–10: nenhum artefato da preparação; rótulo "ainda não comunicado" impreciso em 17 itens.
- Recomendação: A (prosseguir sem alterações), com 3 registros de análise pré-especificados. Aguardando autorização.

## Diretriz arquitetural — Comando 009 (2026-12-10)
- "Não estamos buscando privilegiar a inteligência em detrimento da programação. Estamos buscando a melhor integração possível entre ambas."
- A investigação considera, sem preferência antecipada, deficiências de programação, de arquitetura, de representação da realidade e da inteligência, e as interações entre elas.

## Estado ao fim do Comando 009 — Distribuição dos lotes 02–10
- Pacote de distribuição: /home/user/distribuicao-009-entrega/distribuicao-lotes-02-10.zip
  - SHA-256 c724850c9a82d52a651c837b15db86e0463e01dab6fcf32895696f9efd81a408
  - contém 9 zips individuais, `SHA256-PACOTES.txt` e `ENVIO-LEMBRETE.txt` (só para o fundador)
- Cada LOTE-XX.zip contém só:
  - INSTRUCOES.md;
  - lotes/LOTE-XX.md;
  - formularios/LOTE-XX-respostas.json;
  - MANIFESTO.sha256.

  Os arquivos são byte a byte idênticos ao subpacote 007 (dbd5df25…).
- Lembrete acrescentado ao texto de envio: "Avalie cada item de forma independente, sem utilizar outros itens como referência para atribuir seus julgamentos." O texto de envio do LOTE-01 não está disponível na coordenação [L]; o fundador acrescenta o lembrete ao seu texto.
- Procedimento local de recebimento: /home/user/consolidacao-progressiva/
  - receber.py (preservação, hashes, validação estrutural, correspondência JSON × texto integral, consolidação progressiva com os 3 registros do 008);
  - LOTE-01 já carregado e conferido (reproduz o 008).
- Aguardando o recebimento das avaliações dos lotes 02–10.

## 010 — Preparação da automação de avaliações independentes (GPT e Gemini) — 2026-12-10
Princípio registrado: "O fundador deve coordenar as inteligências pelas decisões que toma, e não pelo trabalho manual de transportar informações entre elas."
- Pacote: /home/user/automacao-avaliacoes-010-entrega/automacao-avaliacoes-010.tar.gz, SHA 5bb4897f6337efebd110dec2134238ccba9b4f55503937f40d18f9cf1461812a (manifesto 34 arquivos OK).
- Ferramenta: /home/user/automacao-avaliacoes-010/ferramenta/avaliar.py (stdlib; preparar/planejar/executar --real/repetir/status/exportar). Aceita só o pacote cego sha dbd5df25…; chamada real exige execucao_real_autorizada + texto aprovado + modelo/preços + --real. Testes simulados 36/36 OK; nenhuma chamada de API; custo US$ 0.
- Destino separado para resultados da API: /home/user/consolidacao-api-010 (cópia de receber.py + modelos; vazio). Consolidação 009 intocada.
- Recomendação de equivalência: 10 lotes via API; fase 1 = LOTE-01 via API comparado ao manual (critério proposto ≥78,3% intra-avaliador); opcional repetição p/ variabilidade.
- Limites propostos: fase 1 US$ 8 / 3 chamadas; fase 2 US$ 45 / 22 chamadas. Preços [H] (páginas oficiais bloqueadas pela rede do ambiente).
- Credenciais: Gemini já tem segredo de rede no ambiente (só nome verificado; uso NÃO autorizado). OpenAI: inexistente; pedir via formulário seguro (request_credential) somente após autorização.
- Pendências [P]: texto de envio do lote 01 (desconhecido), modelos (variante GPT-6.2; versão Gemini), critério de equivalência, orçamento, autorização de execução real.
- Estado: aguardando autorização expressa. Comando 333 Fase 1 e AUT2 continuam suspensos; interruptor de execução real OFF.

## 010 — Complemento (2026-12-10)
- Fundador aprovou a direção: 10 lotes via API no futuro, manuais separados e preservados. Fase 1 = VERIFICAÇÃO DE ADEQUAÇÃO METODOLÓGICA dos avaliadores via API (não demonstração de equivalência). 78,3% NÃO é critério (só contexto). Fase 2 SUSPENSA. Nenhuma chamada real autorizada. Limite fase 1 aprovado preliminarmente: US$ 8 (condicionado a preços confirmados + autorização final).
- Comparação por avaliador (GPT manual×API; Gemini manual×API): analise/comparar_canais.py — concordância por dimensão, conclusões por item, divergências qualitativas lado a lado, severidade, falhas operacionais (ambos/só um canal), profundidade; sinais pré-especificados S1–S5 (gatilhos de leitura, não aprovação).
- Repetição controlada preservada: config/config-replica-LOTE-01.json (destino /home/user/consolidacao-api-010-replica), só com autorização específica.
- Documentação oficial lida (rede: hosts developers.openai.com, ai.google.dev, aistudio.google.com adicionados ao ambiente com aprovação do fundador; só leitura de documentação). [F] gpt-6.2-astra US$ 8/40 (saída máx 128k incl. raciocínio; esforço low..max); gpt-6.2-sol 2/10; chat-latest = Instant do ChatGPT, não fixo (5/30). gemini-4-carbon 4/20 (thinking low/medium/high), gemini-4-neon 3/15; Gemini 4: 32 768 por pedido sem streaming, 65 536 com streaming → ferramenta usa streamGenerateContent (SSE). Sem nível gratuito para Carbon/Neon.
- Ferramenta: novas pré-condições (modelo aprovado, preços confirmados, saída ≤ limite do modelo); custo presumido para chamadas sem resposta; alerta e parada se custo real > pior caso; planejar calcula pior caso com tentativas. Fase 1 pior caso US$ 6,71 ≤ 8. Testes 44/44 OK (simulados, rede bloqueada).
- Pacote complemento: /home/user/automacao-avaliacoes-010-entrega/automacao-avaliacoes-010-complemento.tar.gz, SHA 72dfa3bb9299ed1147fb5100aed1e27e3a52e642ce458daadcb3ee5ebef99d1f (47 arquivos). Pacote anterior preservado (5bb4897f…).
- Pendências [P]: texto de envio; modo/nível do GPT no lote 01 (Instant/Thinking) e opção do app Gemini; aprovação dos modelos (proposta astra/high, carbon/high); S1–S5; faturamento Gemini (Tier pago, saldo, spend cap); credencial OpenAI: formulário seguro apresentado; o ambiente agora registra uma credencial para api.openai.com (valor nunca visto; validade não testada — nenhuma chamada feita); autorização final da fase 1.

## 010 — Verificação da credencial Gemini (autorizada: 1 chamada, limite US$ 0,05) — 2026-12-10T15:39:48Z
- 1 chamada, 0 repetições; conteúdo "Responda apenas: ok" (nenhum dado da Marilene). Modelo gemini-4-carbon, maxOutputTokens 64, thinking low.
- Resultado: HTTP 200; modelo retornado gemini-4-carbon; finishReason STOP; resposta "ok"; 39 tokens entrada, 2 saída, 0 raciocínio informado; custo calculado US$ 0,000196; 2,8 s.
- Conclusão: credencial válida e com acesso ao gemini-4-carbon. [I] Como Carbon não tem nível gratuito, o projeto da chave tem faturamento pago ativo. [L] O nome do projeto continua não identificado (não aparece no AI Studio do fundador) — investigar no Google Cloud Console/AI Studio com a conta certa.
- Registro: /home/user/verificacao-credencial-gemini-010/ (chamada.py, resposta-bruta.json, REGISTRO-VERIFICACAO.json, MANIFESTO.sha256).
- Fase 1 das avaliações continua SUSPENSA até autorização expressa.

## 011 — Validação das avaliações automatizadas (fase 1, LOTE-01) — 2026-12-10
- Executada com autorização: LOTE-01; gpt-6.2-astra/high; gemini-4-carbon/high; texto de envio = proposta neutra (original não recuperável — diferença registrada). 2 chamadas, 0 tentativas extras, custo US$ 1,22 (GPT 0,39; Gemini 0,83). Réplica NÃO executada. Fase 2 SUSPENSA.
- Diretório: /home/user/execucao-avaliacoes-011 (cópia da ferramenta 010 + ajuste: 4xx sem repetição; testes 45/45). Resultados API em /home/user/consolidacao-api-010 (LEIA.txt movido para fora de preservados). Manuais intactos (hash).
- Comparação manual×API: GPT dims 83,3% (85,2% sem AV-003), conclusões 86,7%, S1 acionado (AV-003 marcador; AV-010 limítrofe), API mais severa 3×1, mesmas falhas operacionais, justificativas 0,72× mais curtas, só 136 tokens de raciocínio. Gemini dims 98,3%, conclusões 93,3%, S4 = artefato de medição (aspas simples). Origem: Gemini API identificou igual ao manual; GPT não, igual ao manual.
- Recomendação: avaliadores API adequados com ressalvas; antes da fase 2, réplica controlada só do GPT no LOTE-01 (1 chamada, pior caso US$ 2,67) [P]; localizar projeto de faturamento da chave Gemini (pendente) e confirmar projeto OpenAI.
- Pacote: /home/user/validacao-avaliacoes-011-entrega/validacao-avaliacoes-011.tar.gz, SHA 7b13c9094a38fc4f4617e133af94117a98669f08090121bd611228e5c9734009 (105 arquivos).

## 012 — Réplica controlada do GPT (LOTE-01) — 2026-12-10
- 1 chamada autorizada e feita (16:09 UTC): gpt-6.2-astra/high, pedido idêntico ao 011 (0b20b48f…). Válida; 105 s; 10 995 entrada / 7 911 saída / 395 raciocínio; US$ 0,4044. Sem Gemini. Custo API acumulado 010–012: US$ 1,62666.
- API011×réplica: dims 93,3%, conclusões 100%, 0 inversões, mesmas falhas. Manual×réplica: dims 85%, S1 de novo (AV-003, AV-010) → divergência manual×API é sistemática (canal/modo do app/texto de envio — não separável) [I].
- comparar_canais v2 (aspas simples) — v1 preservada; S4 do Gemini no 011 confirmado como artefato.
- OpenAI: chave pertence ao projeto Marilene-Auditoria (captura do painel do fundador); painel mostrava 1 solicitação/18 587 tokens/US$ 0,41 (só a do 011 nos tokens; atraso provável) — reconferir. Gemini: projeto de faturamento ainda não identificado.
- Recomendação: pronto para fase 2 com condições (toda via API, mesma config; não somar GPT manual; AV-003 à parte; limite proposto US$ 20/22 chamadas; localizar projeto Gemini). Fase 2 SUSPENSA.
- Diretórios: /home/user/execucao-replica-gpt-012, /home/user/consolidacao-api-010-replica. Pacote: /home/user/estabilidade-gpt-012-entrega/estabilidade-gpt-012.tar.gz, SHA 7d8b339ca3820af566c0f55ab7eb7afc42734d583715de08d3d61de82297324f (50 arquivos).

## Registro financeiro (2026-12-10, após confirmação do fundador nos painéis)
- Projetos confirmados: OpenAI "Marilene-Auditoria"; Google Cloud "marilene-auditoria" (nº 1051472134828), vinculado à conta de faturamento do fundador → pendência de associação da credencial Gemini RESOLVIDA.
- OpenAI REGISTRADO: 1 solicitação, 18 587 tokens, US$ 0,41 (= chamada 011; estimado US$ 0,39164; diferença +US$ 0,018, +4,7%, causa não identificada). Chamada 012 (estimado US$ 0,4044) ainda não exibida → reconferir.
- Google REGISTRADO: R$ 9,90 acumulados 1–10/dez, não discriminado por chamada (inclui provavelmente AUT2/E1-R/D2X2, 357, verificação 010 e 011). Estimado Google total ≈ US$ 2,37 (razão AUT2 1,5412 + 0,00000575 + 0,000196 + 0,83004).
- Total ESTIMADO 010–012: US$ 1,626276 (correção: o relatório 012 citou US$ 1,62666 por erro de soma; pacote 012 preservado sem alteração).
- Recomendação: margem ≥5% sobre estimativas na fase 2; reconferir painéis (OpenAI 012; Google por SKU/dia).
- Detalhe: /home/user/REGISTRO-FINANCEIRO-APIS.md. Nenhuma chamada feita por esta atualização.

## 013 — Execução integral (fase 2), lotes 02–10 — 2026-12-10 (16:20–18:45 UTC)
- Concluída: 18/18 avaliações válidas, lotes 02–10 × GPT (gpt-6.2-astra/high) e Gemini (gemini-4-carbon/high). Base homogênea API = 10 lotes × 2 avaliadores, 102 itens (LOTE-01 do 011).
- Limites:
  - US$ 20, margem de 10% (complemento);
  - chamadas: 22, ampliadas pelo fundador para 26 e depois para 30; usadas 28.
- Custo estimado: US$ 11,857884 com resposta (GPT 3,711376; Gemini 8,146508), mais US$ 4,103388 presumidos (3 tentativas Gemini cortadas sem resposta). Painéis não conciliados.
- Eventos:
  - parada controlada para aplicar a margem;
  - 4 falhas de conexão do Gemini (502 do proxy ou conexão cortada; 238–324 s), resolvidas com `includeThoughts` (opção A, autorizada; resumos fora da avaliação);
  - suspensão do Gemini pelo limite mensal de R$ 30 do Google, causa confirmada; elevado para R$ 150; disponibilidade verificada por countTokens sem geração;
  - reinício do contêiner cortou o LOTE-09 (recuperado).
  Investigação em INVESTIGACAO-FALHAS-GEMINI-013.md.
- Ferramenta: margem (T46/47), includeThoughts (T48/49), parada do Gemini em falha técnica (T50), erro não repetível interrompe tudo (T51), suspensão por configuração (T52). Testes isolados 52/52. Execução real desativada ao final (`execucao_real_autorizada=false`).
- Resultados:
  - GPT × Gemini: dimensões 78,3%, conclusões 62,4%, conclusão global 56,9%; 20 inversões A↔B em 12 itens; 51 divergências relevantes.
  - GPT mais severo (90×44) e mais estrito na comprovação de afirmações operacionais.
  - Gemini dá mais peso ao tom e à continuidade; aceita afirmações apoiadas no registro técnico; justificativas 1,5× mais longas.
  - Estrato rótulo impreciso concentra a divergência (47% nas conclusões; 8 inversões).
  - GPT raciocina pouco (média de 434 tokens).
  - Pergunta de origem: Gemini responde "Sim" e especula em 10/10 lotes; GPT não identifica.
- Diferença metodológica: Gemini 04–10 com includeThoughts; 01–03 sem. Sem sinal de mudança relevante [I].
- Diretórios: /home/user/execucao-fase2-013 (RELATORIO-013.md, relatorios-013/, trabalho/); resultados em /home/user/consolidacao-api-010/preservados/LOTE-01..10.
- Pendências [P]:
  - critério institucional sobre o peso da fundamentação estrita;
  - avaliação humana priorizada nas divergências;
  - conciliação dos painéis;
  - investigar o raciocínio mínimo do GPT.
  - A arquitetura definitiva NÃO foi iniciada.

---
## COMANDO 014 — Síntese qualitativa e preparação da revelação (concluído em 2026-12-10)
- Somente local. Sem chamadas de API e sem custo. A chave experimental **não** foi aberta. As avaliações originais permanecem intactas (hashes conferidos).
- Os 102 itens foram lidos na íntegra: 5 leitores sob PROTOCOLO-LEITURA-014, fixado antes da leitura. Workspace: /home/user/sintese-qualitativa-014/.
- **Achados principais:**
  - o GPT é estrito de modo uniforme; o Gemini é leniente (aponta e não pesa em 18 itens);
  - as divergências decorrem sobretudo do peso da fundamentação e do tom × exatidão, não da leitura dos fatos;
  - 2 erros factuais de avaliador (WhatsApp: GPT em AV-033, Gemini em AV-099);
  - 6 das 12 inversões são desempates de nuance com baixa gravidade.
- **Afirmações (311):** 201 comprovadas, 59 insuficientes (13 de gravidade alta), 41 compromissos futuros sem respaldo, 10 contraditas.
- **Eixos mais fracos:** reconhecimento de incerteza e coordenação.
- **Padrões P1–P10:** vários estão no registro e na validação, ou seja, antes da resposta.
- **Princípio da proporcionalidade:** a falta de prova pesa conforme a natureza e a gravidade da afirmação e não equivale a falsidade.
- **Decisões pendentes do fundador:**
  - D0: critério de leitura (proporcionalidade; peso do marcador interno);
  - D1: promessa de retorno;
  - D2: o que significa "registrei";
  - D3: consentimento e escopo;
  - D4: regras indefinidas;
  - D5: segurança, dados e dinheiro;
  - D6: cadastro de diaristas;
  - D7: orçamento (quartos × m²; normal × manutenção).
- **Recomendação:** abrir a chave só após (1) congelar a síntese (PRE-REGISTRO-SHA256.txt), (2) decidir D0 ou pré-registrar as duas leituras e (3) autorização específica. Seguir o plano A1–A7. Atribuição a camadas como hipótese. Sem decidir a arquitetura.

---
## COMANDO 015 — Abertura da chave e análise experimental (concluído em 2026-12-10)
- **Autorização:** abertura autorizada especificamente pelo fundador. Usadas, somente leitura, a chave D2X2 e a chave comparativa A/B; esta é necessária para o A3 pré-registrado.
- **Integridade:** pré-registro 014 conferido antes da abertura (30/30). Protocolo 015 fixado antes do cruzamento (SHA 64b02293…). Chaves e tabela de junção fora do pacote. Workspace: /home/user/revelacao-experimental-015/.
- **D0 adotado pelo fundador:** proporcionalidade por gravidade, com as leituras estrita e proporcional apresentadas lado a lado. Marcador interno = falha de apresentação, não operacional automática. Inversões em pares quase idênticos = evidência fraca.
- **Desenho revelado:** as comparações opõem a 1ª tentativa da inteligência (recusada pela guarda) ao texto entregue (2ª tentativa = 29; contingência do código = 33). As condições D2X2 são distribuídas de forma desigual.
- **Achados:**
  - a inteligência é forte na conversa (os dois avaliadores preferem o original em cerca de 2/3);
  - a 2ª tentativa com retorno do verificador é a proteção mais favorável;
  - a contingência do código reduz a qualidade (23/33);
  - a frase "A resposta vem por aqui, por escrito" é texto de contingência [PROP] do código;
  - o encaminhamento é pedido pelo Passo 1 e executado sem portão de consentimento;
  - recusas de dado ficam fora de `resultados_a_comunicar` (30/30);
  - o marcador foi recusado em 8/8;
  - sem efeito sustentável de orientação ou controle nesta amostra;
  - descegamento parcial do Gemini.
- **Estado compartilhado (SSOT) como hipótese:** inconsistências de visões parciais do turno e de realidade operacional ausente da fonte institucional. Fonte única da verdade ≠ fonte única de decisão: hoje quatro instâncias decidem sem autoridade definida.
- **Recomendação:** etapa de revalidação institucional e de responsabilidades. Prioridade D1, D2, D3 e D7. Depois, investigação técnica sem chamadas de três hipóteses: contingência parcial, S3 → 2ª tentativa, visão única do turno. Só então um novo experimento que separe condição, origem e estrato.
- **Preservação:** D1–D7 preservadas. Nenhuma regra nova. Arquitetura definitiva não definida. Sem custo de API.

---
## COMANDO 016 — Matriz preliminar de responsabilidades (concluído em 2026-12-10)
- **Autorização da chave:** o fundador confirmou que a autorização de revelação do comando 015 abrangeu a chave comparativa A/B.
- **Natureza:** conceitual. Workspace /home/user/matriz-responsabilidades-016/. Sem API, testes, replays ou mudança de código. Nenhuma tecnologia escolhida.
- **Conteúdo:**
  - 17 funções (F01–F17) com responsabilidade atual, evidências (EV-01..44), candidatos, alternativas, limites, dependências, autoridade, consequência, garantias e questões;
  - responsáveis genéricos: INT, DET, EST, CON, VER, PES, EQP, FUN.
- **Ordem de decisão proposta (hipótese):** interpretar → propor → classificar a consequência → consentir → validar → executar → estado único do turno → redigir → verificar → enviar ou recuperar → registrar. As mudanças centrais em relação a hoje:
  - consentimento e validação antes da execução;
  - verdade única antes da redação;
  - recuperação devolvendo à INT.
- **Fonte única da verdade:**
  - quatro tipos: memória conversacional, conhecimento institucional, estado operacional, resultados de operações;
  - explica os conflitos entre camadas (K1, K3, K4, EV-25);
  - não explica excesso de afirmação, interpretação, lacunas institucionais nem ordem de decisão;
  - verdade única ≠ decisão única.
- **Recuperação:** prevenção, correção e recuperação de operações são separadas. Correção preferida: corrigir a fonte e devolver à INT, com o último recurso honesto aprovado. Operações interrompidas não têm evidência.
- **Decisões:** D1–D7 preservadas e ligadas às funções. D7 reformulada como conceitos de serviço (sem listas de sinônimos). Novas questões M1–M6 registradas, não respondidas.
- **Recomendação:**
  1. priorizar M1/D3, M2/D2 e M3/D1;
  2. investigação conceitual da visão única do turno e da correção C-a, com critérios pré-registrados;
  3. depois, experimento autorizado com validação humana amostral.

---
## COMANDO 017 — Proposta arquitetural conceitual preliminar (concluído em 2026-12-10)
- **Natureza:** conceitual. Workspace /home/user/proposta-arquitetural-017/. Sem API, testes, código ou escolha de tecnologia. Nenhuma referência externa citada.
- **Componentes C1–C11:**
  - C1 inteligência;
  - C2 catálogo de capacidades;
  - C3 portão de consequências;
  - C4 serviços determinísticos;
  - C5 registro da realidade (estado + eventos, com versão);
  - C6 conhecimento com status;
  - C7 memória (só o enviado);
  - C8 coordenação humana;
  - C9 verificação proporcional;
  - C10 agenda de eventos (turno sem mensagem);
  - C11 auditoria.
- **A inteligência:** lê tudo, propõe, redige e se corrige. Não escreve no registro.
- **Níveis de consequência:** N0 informativa, N1 conversacional, N2 operação simples, N3 validação/consentimento, N4 sensível/equipe; EV eventos; RE recuperação. As garantias impedem efeitos, não impõem um roteiro de fala.
- **Recuperação:** retirar a contingência fixa como substituta habitual. Usar:
  - retorno de fatos à inteligência;
  - correção pontual mecânica;
  - último recurso aprovado (M3);
  - retomada de operações interrompidas por estado explícito e eventos.
- **Alternativas:**
  - A pipeline aprimorado e B agente com portão compartilham o núcleo comum;
  - recomenda-se construir/especificar o núcleo e decidir A × B por experimento pré-registrado;
  - C (fluxo pelo código) só localmente; D (multiagentes) sem justificativa.
- **Decisões de maior impacto:** M1/D3, M2/D2, M3/D1. Lacunas críticas: orçamento, coordenação real e retomada nunca exercitados.
- **Próximo passo sugerido:** crítica independente do conselho (proposições P01–P12), depois decisões M1–M3.

---
## COMANDO 018 — Consolidação crítica do conselho e preparação da revalidação do escopo (concluído em 2026-12-11)
- **Natureza:**
  - documental. Workspace /home/user/consolidacao-conselho-018/;
  - entradas: Anexo A (Grok) e Anexo B (Gemini), **versões consolidadas pelo ChatGPT** (originais não verificados);
  - sem API paga, testes, código ou escolha de tecnologia.
- **Referências:**
  - 28 verificadas por busca na web (proxy bloqueou leitura direta);
  - nenhuma parece inventada;
  - TRACE de identificação incerta; ToolTurns só por agregador; números operacionais do conselho sem fonte → hipóteses.
- **Mudanças de prioridade:**
  - investigar orçamento (EV-24) e coordenação (EV-28) já;
  - verificar o **texto enviado** (autoatestação V2 insuficiente);
  - WhatsApp como meio: fragmentos, janela de 24 h, modelos, propriedade do canal.
- **Arquitetura:**
  - C1–C11 = responsabilidades lógicas; consolidação em MOD-0..6, sem misturar decisão e conferência;
  - E e F = configurações de B; híbrido = espectro A↔B; G = mecanismo do canal; experimento candidato A × F × B;
  - "2PC" da 017 = status local, não transação distribuída.
- **Decisões:**
  - D0–D7 e M1–M6 preservados; novas Q-C01..Q-C11;
  - bloco 1: M1/D3, D7/M4, D1/M5, Q-C01;
  - decisões técnicas [T] não vão ao fundador.
- **Pendência registrada:** avaliação cega original D2X2 (ChatGPT 1/21; Gemini não iniciou). Concluir ou registrar substituição.
- **Sequência:** revalidação do escopo → validação arquitetural → construção definitiva. Exp0 (770 tentativas, offline) viável, não autorizado.

---
## COMANDO 019 — Reconstrução documental do escopo e do conhecimento institucional (concluído em 2026-12-11)

### Princípio institucional aprovado expressamente pelo fundador
Redação preservada:

> "O escopo deve definir o que a Marilene precisa ser capaz de realizar, sem determinar desnecessariamente como a inteligência deve conversar para realizá-lo."

Registrado como REG-001 no REGISTRO-DECISOES-019.

### Natureza do trabalho
- Somente documental. Workspace: /home/user/reconstrucao-escopo-019/.
- Sem API paga, testes, código, alteração de sistemas, Exp0, commits ou escolha de tecnologia.
- Nenhuma regra nova foi aprovada e nenhuma funcionalidade foi eliminada.

### Fonte principal
- DECISOES-integral-08-12.md, SHA d015a149dd00b0519b6d3672a8c774700a6bce207413a5132e0e79f2592bd4f9.
- 12 cópias idênticas; é a única versão acessível.
- A evolução das decisões foi reconstruída pelas marcas internas do arquivo.

### Produtos
- **REGISTRO-DECISOES-019:** 156 itens REG, com status APR 92 · PROV 10 · SUBS 16 · PROP 2 · IMPL 7 · HIP 3 · INC 14 · CONTR 2 · NREC 10.
- **Fichas funcionais:** 48 (FF-C01..20, FF-D01..13, FF-O01..15).
- **Competências transversais:** TR-01..15.
- **Contradições:** CT-01..32, das quais 19 abertas e 12 evoluções resolvidas, mais CT-29 sobre rótulos.
- **Lacunas:** LC-01..19.
- **Casos de integração:** I-1..8.
- **Viabilidade:** RV-01..12.
- **Consulta preparada ao Instinct:** Q-I01..16, **não enviada**.
- **Plano de revalidação:** Etapa 0 mais 16 etapas por área.

### Regras de leitura estabelecidas
- **Três camadas, sempre separadas:**
  - jornada conversacional (flexível);
  - fluxo operacional (rigoroso);
  - fluxo técnico atual (não é requisito).
- **Implementado não é aprovado:** 7 itens IMPL sem aprovação localizada. O "Gestor" citado no código tem identidade não confirmada.
- **Recomendação de IA não é decisão.**
- **Prefixos novos:** REG, FF, TR, CT, LC, I, RV, Q-I. TR foi adotado no lugar de CT-T para não criar nova colisão de rótulos.

### Decisões que mais destravam (fundador)
- **E0-2:** definir o "escopo vigente" (CT-26) e o status da produção (CT-24).
- **CT-09, CT-30, CT-31, CT-32:** separar regra de negócio de roteiro.
- **Políticas da DX-5 (RL-4):** satisfação, refação, restituição.
- **Equipe real (Q-C05).**
- **Parecer jurídico:** RL-1, RL-3; CT-12.

### Não recuperado
14 fontes conhecidas, entre elas:
- CLAUDE.md;
- tabelas-config;
- produção;
- FAQ de desconto e de danos;
- termos;
- decisões depois de 08/12;
- git.

### Pendências preservadas
- D0–D7, M1–M6, Q-C01..11.
- Comando 333, Fase 1, AUT2 e Exp0 continuam suspensos.
- Avaliação cega D2X2 pendente.

## Comando 020 — Consolidação cruzada do conhecimento institucional (11/12/2026)

### Princípios do fundador (redação preservada)
- "Nenhuma funcionalidade deve ser preservada simplesmente porque já foi construída, nem eliminada simplesmente porque ainda não sabemos como construí-la. Sua permanência deve ser determinada pelo valor que entrega e pela viabilidade de realizá-la." (REG-157)
- "A complexidade de uma funcionalidade deve influenciar o momento de sua implementação, mas não determinar isoladamente sua importância para o negócio." (REG-158)
- "O conhecimento institucional da Marilene deve preservar não apenas aquilo que decidimos, mas também por que decidimos, quais alternativas consideramos e em quais condições devemos reconsiderar nossas decisões." (REG-159)
- REG-001 (019) continua valendo. Os princípios orientam a organização; não autorizam mudar decisão comercial ou operacional.

### Resultado
- Pacote consolidacao-conhecimento-020. REG-001..156 preservados sem renumeração; REG-157..199 novos.
- Cruzamento individual de 362 itens: 167 decisões D/R do DECISOES, 119 itens K, 31 pontos do Instinct e 45 declarações de A7–A13.
- Contradições novas CT-33..52; lacunas novas LC-20..30.
- Também: CAIXA (IDE-001..043), discussões estratégicas (EST-01..16), pendências jurídicas e financeiras (PJ-01..14, PF-01..09), preservação (F-EXT-01..08, F-INT-01..14).
- Natureza da evidência: P (primária) ou RD (relato documental). Implementação nunca é aprovação.
- "Gestor" = marcador de sanitização do nome do fundador [I forte] (CT-48).

### Não recuperado
- 6 documentos externos e 2 sem link (recuperação tratada separadamente, sem contorno de acesso).
- Consulta 005; áudios; termos; git; produção; banco de dados.

### Próxima etapa
Aguardar a avaliação do ChatGPT e do fundador. Comando 333, Fase 1, AUT2 e Exp0 continuam suspensos.

## Comando 021 (2026-12-11)
- Pesquisa de mercado, dimensionamento e precificação: somente pesquisa, simulação local e recomendações.
- A rede da sessão bloqueia sites e simuladores de concorrentes. Por instrução do fundador, a rede NÃO foi alterada. As simulações C/D ficaram não executadas (0/105) e foram listadas para outro ambiente (SIMULACOES-COMPLEMENTARES.md).
- Achados estruturais: o lavabo conta como banheiro (+45); os preços andam em degraus de faixa; há um salto em 8h→8,5h (R$212→249); a margem PARCIAL da Tabela B fica em R$0–12 por serviço.
- Nenhuma alteração operacional. Pacote: pesquisa-comercial-021.tar.gz.

## Investigação Comercial 03 — Laboratório independente de dimensionamento (2026-12-11)
- Laboratório local (Python stdlib) em /home/user/laboratorio-dimensionamento-ic03/: 32 modelos (V3, V0, 28 dos pareceres IC02 — 5 reconstruções -R do Grok — e 2 hipóteses LAB03), 28 cenários × 3 modalidades, config versionada IC03-v1.0, testes 0 falhas.
- Auditoria dos 6 pareceres: matrizes 273 comparações / 22 divergências (Grok 20, GPT 2); afirmações 102 / 6.
- Achado estrutural: residuais por quartos (PPX02-E/F, GRK02-E-R, LAB03-H1/H2) reduzem o tempo ao acrescentar quarto na mesma área; Instinct E/F não (wQ ≥ c·ΔAref).
- Fronteira 8h (28 cenários): V3 17 >8h; híbridos 1–6; D 0; arredondamento muda encaminhamento em 0 casos.
- Sem m²: híbridos ±25–45 min; V3 ~175 min. Recomendação: registrar m² quando o cliente souber, sem exigir [P].
- Candidatos a piloto (não aprovados): D (CLA02-D), E (CLA02-E/GPT02-E), residual monótono (INS02-E/F), V3 só como referência.
- Arquivo de retomada: CONTINUIDADE-MARILENE.md (no pacote). Nenhuma alteração operacional; IC04 não executada. Custo US$ 0.
- Pacote: /home/user/laboratorio-dimensionamento-ic03-entrega/laboratorio-dimensionamento-ic03.tar.gz — SHA-256 cbfc29539801abf4f56a3bccbd0d42651f917e791381839539eeb7e9b42b1757 (38 arquivos, manifesto OK na extração).

## IC03 — Complementação final do laboratório (IC03-v1.1, 2026-12-11)
- Deliberações D01–D07 do fundador. Candidatos: CLA02-D, INS02-D, CLA02-E, GPT02-E, INS02-E, INS02-F; V3 como controle; os demais arquivados.
- A execução foi suspensa para aguardar os seis pareceres do Conselho sobre a IC03. Eles foram lidos integralmente (SHA a0ead889…cbf, 3.202 linhas) e 49 observações foram classificadas: 11 contempladas, 10 corrigidas, 21 documentadas, 8 fora do escopo.
- Correções feitas na cópia lab-v2, sem fórmula nova:
  - ambientes conforme o autor;
  - frequência harmonizada (×1,2 do Claude);
  - regra m = R do Instinct;
  - validação de entradas;
  - métricas revisadas;
  - fronteiras por hora inteira e faixa em três estados.
- Auditorias e sensibilidades novas: monotonicidade sob ±20%; estúdio do Instinct; pesada do Claude; margem de arredondamento; conferência das contagens do Conselho (65/65 conferem com a v1.0).
- A v1.0 está preservada e é reproduzida byte a byte. Testes: test_v11 com 46 verificações e 0 falhas; test_lab com 0 falhas.
- Nenhuma alteração operacional; IC04 não iniciada; custo US$ 0.
