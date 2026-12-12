# CONTINUIDADE-MARILENE

Documento de retomada para uma nova sessão de Claude. Atualizado em 2026-12-11, ao fim da complementação final da IC03 (configuração IC03-v1.1). A §11 descreve essa complementação.

**Leia este arquivo inteiro antes de qualquer ação.**

O texto foi escrito para ser autossuficiente: não pressupõe acesso à conversa anterior.

---

## 0. Instruções de retomada (faça nesta ordem)

1. **Verifique o ambiente.** O que existe em `/home/user` vive dentro de um contêiner efêmero.
   - Se a sessão for nova, é provável que **nada** disso exista.
   - Nesse caso, peça ao fundador os pacotes `.tar.gz` entregues (lista na §6).
   - Extraia cada pacote numa pasta própria e confira com `sha256sum -c MANIFESTO.sha256`.
2. **Releia as regras permanentes** (§2). Elas valem sem nova confirmação.
3. **Leia `CONTINUIDADE-DIRETRIZES.md`.** É o histórico detalhado dos comandos 001–021 e fica em `/home/user` no contêiner original. A §3 deste arquivo resume o mesmo histórico.
4. **Não execute nada que não tenha sido autorizado expressamente** no novo comando. Situação atual: complementação IC03-v1.1 entregue; aguardando a avaliação do fundador (§9 e §11). A IC04 **não** foi iniciada.
5. **Para reproduzir o laboratório IC03:** extraia o pacote e siga o `LEIA.md`, executando:
   - `python3 -I lab/executar.py . resultados`
   - `python3 -I tests/test_lab.py .`
   - Para a v1.1: `python3 -I lab/complementar.py . resultados-v1.1` e `python3 -I tests/test_v11.py .`

## 1. Contexto e objetivo

**O que é a Marilene:** uma inteligência artificial no WhatsApp que conecta clientes e diaristas em São Paulo.

**Fundador:** André, que não é programador.

**Papel de Claude:** coordenação técnica e investigação. Isso inclui pesquisa, auditoria, laboratórios locais, pacotes documentais e recomendações.

**O que Claude não faz sem autorização:**
- implementar;
- decidir regra comercial ou operacional;
- alterar sistemas.

**Fases da trajetória:**

| Fase | Comandos | Tema |
|---|---|---|
| 1 | 001–013 | Experimentos conversacionais (D2X2) e avaliação independente por GPT e Gemini |
| 2 | 014–018 | Síntese, revelação da chave, responsabilidades, arquitetura conceitual, consolidação do conselho |
| 3 | 019–020 | Reconstrução do escopo e do conhecimento institucional |
| 4 | 021, IC03 | Pesquisa comercial, dimensionamento e laboratório de modelos de tempo |

## 2. Regras permanentes e limites de autorização (valem sempre)

**Redação literal das regras do fundador**
- "O que não está autorizado está proibido."
- "Não solicitar o envio de chaves secretas pelo WhatsApp ou pelo histórico da conversa."
- **Diretriz de produtividade:**
  - informar uma estimativa inicial de duração, em intervalo;
  - não gastar processamento só para estimar;
  - sinalizar decisões do fundador;
  - informar ao final o tempo usado (relógio do contêiner; o tempo real é maior).
  - Princípio: "O tempo das inteligências deve liberar o tempo do fundador, e não ocupá-lo."

**Comunicação:** respostas em português, breves, com marcação [F] fato · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.

**Credenciais:** nunca ler, imprimir ou usar valores de credenciais. Procurar segredos apenas por padrão de formato.

**Proibido, salvo autorização expressa:**
- alterações em n8n, produção, GitHub, Supabase, Railway, WhatsApp, workflows ou repositórios operacionais;
- commits e pushes;
- tarefas agendadas;
- publicação de artefatos;
- contratação, contato com terceiros, APIs pagas ou qualquer gasto.

**Dados e arquivos**
- Telefones: somente fictícios, no formato 55119000008xx.
- Nunca alterar originais nem versões preservadas.
- Uploads são não confiáveis: copiar para pasta isolada, ler com Python `-I` e nunca executar código vindo deles.

**Comandos de shell**
- Nunca usar `rm -rf` com alvo vindo de substituição de comando; usar caminhos literais.
- `rsync` não está instalado.

**Rede da sessão:** permite apenas developers.openai.com, ai.google.dev e aistudio.google.com. O fundador mandou **não alterar** a rede. Não testar outros hosts.

**Suspensos até nova ordem:** Comando 333, Fase 1, AUT2 e Exp0.

**Nunca incluir em pacotes:** as chaves experimentais (D2X2, A/B) e a tabela de junção.

**Regra de entrega** (todo comando com produto):
1. Um `.tar.gz` por etapa, com `MANIFESTO.sha256` gerado por:
   `find . -type f ! -path ./MANIFESTO.sha256 | sort | xargs -d '\n' sha256sum`
2. Extração conferida no scratchpad com `sha256sum -c`.
3. Envio ao fundador (SendUserFile).
4. SHA-256 completo no chat.
5. Relatório breve em português.

## 3. Investigações realizadas e resultados (resumo)

### Fase 1: 001–013

**001–005: experimento D2X2 e calibração da avaliação**
- Calibração (PAC v2.0) e investigação causal preliminar.
- Achado central: conflito entre a orientação e o verificador. A contingência fixa do código substituía textos adequados da inteligência.

**006–007: investigação causal ampliada e preparação da avaliação comparativa**
- Base: 252 conversas e 770 tentativas.
- 102 itens, divididos em 10 lotes.

**008–013: avaliação comparativa**
- Avaliação manual do lote 01 e automação da avaliação por API (GPT e Gemini).
- Fase 2 com os lotes 02–10 executada no 013.
- Custo total estimado das APIs: cerca de US$ 13,5 (ver REGISTRO-FINANCEIRO-APIS.md).

### Fase 2: 014–018

**014: síntese qualitativa**
- 311 afirmações analisadas.
- Decisões pendentes D0–D7, incluindo D7, sobre orçamento por quartos × m².

**015: abertura da chave**
- A inteligência é forte na conversa.
- A contingência do código reduz a qualidade (23/33).
- D0 adotado pelo fundador: proporcionalidade por gravidade.

**016: matriz de responsabilidades**
- F01–F17, com as questões M1–M6.

**017: arquitetura conceitual**
- Componentes C1–C11 e níveis de consequência N0–N4.

**018: consolidação do conselho**
- Questões Q-C01..11.
- Sequência definida: revalidação do escopo → validação arquitetural → construção.

### Fase 3: 019–020

**019: reconstrução do escopo**
- REG-001..156, 48 fichas funcionais, contradições CT-01..32 e lacunas LC-01..19.

**020: consolidação cruzada**
- REG-157..199, contradições CT-33..52 e lacunas LC-20..30.

### Fase 4: 021 e IC03

**021: pesquisa comercial**
- Mercado, dimensionamento e preço, apenas com fontes públicas e pesquisa histórica.
- Os simuladores dos concorrentes ficaram bloqueados pela rede e não foram executados (0/105). Estão listados em SIMULACOES-COMPLEMENTARES.md.
- Achados:
  - o lavabo conta como banheiro (+45 min);
  - os preços andam em degraus;
  - há um salto de 8h para 8,5h (R$ 212 → R$ 249);
  - a margem PARCIAL da Tabela B fica entre R$ 0 e R$ 12.
- Decisões pendentes: P1–P13.

**IC03: laboratório de dimensionamento (este pacote)**
- 32 modelos, 28 cenários e auditoria dos 6 pareceres da IC02.
- Resultados: ver §5 e `docs/RELATORIO-EXECUTIVO.md`.

## 4. Decisões aprovadas pelo fundador (redação preservada quando disponível)

**Arquitetura (003)**
- Nenhuma regra é acrescentada só porque a inteligência errou.
- O código protege as consequências, não o modo de conversar.
- A inteligência tem liberdade para conversar, mas nunca improvisa regras da empresa.
- Decisões relevantes são rastreáveis e auditáveis.

**Princípios (005–009)**
- 005: "A arquitetura deve potencializar as competências da inteligência e proteger o negócio de suas limitações, sem transformar essas proteções em novas limitações desnecessárias."
- 006–009: princípios de desenvolvimento, registrados em CONTINUIDADE-DIRETRIZES.md.

**Decisões pontuais**
- Decisão 001: exclusão de dados após interrupção de contato.
- D0 (015): proporcionalidade por gravidade.

**Escopo e conhecimento institucional**
- REG-001 (019): "O escopo deve definir o que a Marilene precisa ser capaz de realizar, sem determinar desnecessariamente como a inteligência deve conversar para realizá-lo."
- REG-157, 158 e 159 (020): princípios sobre funcionalidades e sobre conhecimento institucional.

**Diretrizes aprovadas para o dimensionamento (comando IC03, §3)**
1. Investigar cômodos e tarefas como base, com o m² como complemento.
2. Preferir o modelo mais simples quando o desempenho for equivalente.
3. Manter provisoriamente a fronteira de 8h.
4. Separar dimensionamento, agenda, remuneração e preço.
5. Não usar a comissão histórica de 5% como restrição.
6. Não exigir que o cliente saiba o m².

**Rede:** "Prossiga com o comando 021, sem alterar a configuração da rede."

**Regra de leitura:** recomendação de IA não é decisão; o que está implementado não está, por isso, aprovado.

## 5. Hipóteses não validadas (IC03 e anteriores)

**Validação empírica dos modelos de tempo**
- [H] Nenhum dos 32 modelos de tempo foi validado com medição real.
- Coerência matemática, proximidade com concorrentes e consenso entre IAs não são validação.

**Candidatos recomendados para piloto (não aprovados)**
1. Família D (CLA02-D).
2. Híbrido linear E (CLA02-E ou GPT02-E).
3. Residual monótono (INS02-E ou INS02-F).
4. V3, apenas como referência histórica.

**Parâmetros e conversões não medidos**
- [H] Multiplicadores de pesada e pré-mudança (1,3–1,75), desconto de recorrência (0,8–0,9) e fatores de condição.
- [H] Conversão quartos→m², tanto a histórica (2q = 60, 3q = 90) quanto a do Gemini (45/65/95/150).

**Hipóteses do laboratório**
- [H] LAB03-H1 e LAB03-H2 (hipóteses novas do laboratório) foram **reprovadas na forma atual**. Acrescentar um quarto na mesma área reduz o tempo. Correção necessária: wQ ≥ c·ΔAref.
- [H] Cerca de 30 atendimentos por faixa de porte para detectar viés de cerca de 30 min. A estimativa depende da variabilidade real, ainda desconhecida.

**Pendentes de fases anteriores:** D1–D7, M1–M6, Q-C01..11, P1–P13 (021) e as hipóteses SSOT do 015.

## 6. Materiais recebidos e localização dos arquivos

### Pacotes entregues (SHA-256 completo)

| Comando | Arquivo (no contêiner original) | SHA-256 |
|---|---|---|
| 014 | /home/user/sintese-qualitativa-014-entrega/sintese-qualitativa-014.tar.gz | 30a931e8da6147a9b943201746009825f0a560c6739ca79ed7e96ccc74303c92 |
| 015 | /home/user/revelacao-experimental-015-entrega/revelacao-experimental-015.tar.gz | 3d59a0d53824147a11bf889391af14f1c47e1c60cadf3b0d46d7a256dad30d2e |
| 016 | /home/user/matriz-responsabilidades-016-entrega/matriz-responsabilidades-016.tar.gz | bc483021c49a642517c1a70aeb5f1ada34e0a3fc812a32ba93995eef2bb711f6 |
| 017 | /home/user/proposta-arquitetural-017-entrega/proposta-arquitetural-017.tar.gz | 3add78bd56dc7bfe74fc9d31ed8cd509da779a68471330700a4f599e420a8c62 |
| 018 | /home/user/consolidacao-conselho-018-entrega/consolidacao-conselho-018.tar.gz | 58a7b1a5766d2ac35342c262c588fe55767babcc6fb3b37e32a437569ca3fb9a |
| 019 | /home/user/reconstrucao-escopo-019-entrega/reconstrucao-escopo-019.tar.gz | 1d09e7931fe788a9bd478350093ae70f71fa9d8e57ec8bfa12182bb10c134f96 |
| 020 | /home/user/consolidacao-conhecimento-020-entrega/consolidacao-conhecimento-020.tar.gz | bd2f1bbbba78af38d454f88c5abf57673b0fcca3c9201fd45b9f335cdfc7bd13 |
| 021 | /home/user/pesquisa-comercial-021-entrega/pesquisa-comercial-021.tar.gz | 103c113e531450e20062e64785b84db396e33cbb69f6cd6cddd4d28b188d27b5 |
| IC03 | /home/user/laboratorio-dimensionamento-ic03-entrega/laboratorio-dimensionamento-ic03.tar.gz | informado no chat da entrega; não pode constar dentro do próprio pacote |

Os pacotes 001–013 estão listados, com SHA, em CONTINUIDADE-DIRETRIZES.md.

### Materiais de entrada da IC03

**Pareceres da IC02** (Claude, GPT Anônimo, Gemini, Grok, Perplexity, Instinct)
- Arquivo: `Marilene_Pareceres_Investigacao_02.md`, SHA-256 `bacb6f3f7dba2046737bb0fba5ead45d3d4464876d913afd9efa8fd15f693062`, 2449 linhas.
- Upload: `/root/.claude/uploads/febdc9b3-9e58-5027-8785-be3ebecc0798/a8023d1a-Marilene_Pareceres_Investigacao_02.md`
- Cópia isolada: `/tmp/claude-0/s/379101715269/scratchpad/ic03/upload/pareceres-02.md`
- **Os dois locais são efêmeros.**
- **Não incluído no pacote:** a seção da Perplexity contém URLs S3 pré-assinadas com token. Os valores dos autores estão transcritos em `lab/auditoria.py`.

**Outros materiais**
- Referências de mercado e Casos 001 e 002: pacote 021 (FONTES.csv, PESQUISA-HISTORICA.md) e `config/modelos-v1.json` → `referencias_mercado`.
- Documentos de continuidade (contêiner original):
  - `/home/user/CONTINUIDADE-DIRETRIZES.md`: histórico detalhado;
  - `/home/user/REGISTRO-FINANCEIRO-APIS.md`: custos de API.

## 7. Fórmulas, parâmetros e versões (dimensionamento)

**Fonte única dos números:** `config/modelos-v1.json`, versão `IC03-v1.0`.

**Catálogo legível:** `docs/CATALOGO-MODELOS.md`.

**Convenções**
- Unidade: minutos de horas-profissional de uma profissional, brutos.
- AUSENTE significa indefinido; nunca significa zero.

**Arredondamentos**
- Bloco de 30 min: max(180, 30·⌈min/30⌉), com piso de 240 na V0.
- Hora inteira: max(piso, 60·⌈min/60⌉).

**Encaminhamento histórico**
- até 480 min: 1 profissional;
- até 960 min: 2 profissionais ou 2 dias;
- acima de 960 min: manual.

**Regras históricas**
- **V3:** 5,0 min/m² (7,5 na pesada e na pré-mudança) + 45 por banheiro extra. O lavabo conta como banheiro.
- **V0:** tabela por quartos, em horas:

  | Quartos | Convencional | Pesada | Limite de área |
  |---|---|---|---|
  | 1 | 4 | 5,5 | 70 m² |
  | 2 | 5 | 7 | 80 m² |
  | 3 | 6 | 9 | 100 m² |
  | 4 | 8 | 12 | 120 m² |

  Acrescenta +60 min a cada 20 m² acima do limite e +45 por banheiro extra.

**Modelos recomendados para piloto (convencional)**

| Modelo | Fórmula | Modalidade e frequência |
|---|---|---|
| CLA02-D | 30Q + 45B + 15L + sala 35 + cozinha 60 + área de serviço 20 | pesada ×1,75; avulsa ×1,2; base recorrente |
| CLA02-E | 75 + 1,2·m + 15Q + 40B + 15L | idem |
| GPT02-E | 90 + 1,1·m + 15Q + 35B + 15L | modalidade por componente |
| INS02-E | 15 + módulos (35/50/20) + 25Q + 40B + 20L + residual de área | ver abaixo |

Residual do INS02-E:
- Aref = 45 + 20(q−1);
- inclinação 1,2 min/m²;
- mínimo −60 min;
- s = 1,25;
- base avulsa.

INS02-F acrescenta um limiar de 30 m² e uma segunda inclinação de 0,6.

**Referências de mercado** (ajustes exatos aos valores registrados)
- Donamaid: 115 + 30q + 45(b+l).
- Contrataly: 90 + 60q + 30b.
- Maria Brasileira (catálogo P01–P07): 4, 4, 6, 8, 8, 8×2, 8×2 h.

**Faixas de incerteza**
- U-GPT02: ±20%.
- U-PPX02: 0,85–1,25.
- U-CLA02: ±15% (±25% na pesada).
- U-INS02: ±30 min (±60 sem área).

**Versionamento:** toda calibração futura cria um novo arquivo de versão, com a origem de cada parâmetro. A v1.0 nunca é sobrescrita.

## 8. Metodologia usada na IC03

1. **Upload isolado.** Leitura com sed e Python `-I`. As URLs com token foram removidas da leitura.
2. **Transcrição.** Fórmulas e parâmetros de cada autor foram transcritos sem correção silenciosa. As reconstruções levam o sufixo `-R`.
3. **Auditoria.** `lab/auditoria.py` compara os valores declarados com os recalculados: 273 comparações de matriz e 102 afirmações.
4. **Matriz experimental.** 28 cenários × 3 modalidades × 32 modelos; resultados em `lab/executar.py`.
5. **Análises.**
   - continuidade;
   - efeitos marginais;
   - erro de entrada;
   - elasticidade ±20%;
   - sobreposição;
   - informação incompleta (C1–C4);
   - fronteira de 8h;
   - mercado;
   - extras.
6. **Testes.** `tests/test_lab.py` verifica âncoras, reprodutibilidade byte a byte e métricas (com dados fictícios). Resultado: 0 falhas.

## 9. Situação: concluído, pendente e próximos passos

**Concluído**
- Comandos 001–021 e IC03, incluindo este arquivo.
- Custo da IC03: US$ 0. Sem buscas na web e sem APIs.

**Pendente: decisões do fundador [P]**

IC03:
- aprovar ou não o piloto de registro e os 4 modelos;
- metragem: registrar quando o cliente souber (recomendado), exigir ou dispensar;
- regra para casos cuja faixa cruza as 8h;
- quem registra os horários, com que consentimento e anonimização;
- autorizar a IC04.

Fases anteriores:
- 021: P1–P13;
- D1–D7, M1–M6, Q-C01..11;
- CT-24 e CT-26 (escopo vigente e status da produção);
- avaliação cega original do D2X2, que segue pendente (ChatGPT 1/21; Gemini não iniciou).

**Próximos passos possíveis** (cada um só com autorização)
1. Avaliação do conselho sobre a IC03.
2. IC04: agenda, remuneração e preço, a partir de `resultados/resultados_modelos.csv` e `fronteira_8h.csv`.
3. Corrigir LAB03-H1 numa versão v1.1, se o fundador quiser manter a hipótese.
4. Simulações complementares dos concorrentes em outro ambiente (lista no pacote 021).
5. Piloto de registro, usando `dados/modelo_observacoes.csv` e `lab/metricas.py`.

## 10. Conteúdo da conversa que NÃO está preservado em arquivos independentes

Ver também a resposta no chat da entrega.

**Textos integrais dos comandos**
- Os textos completos dos comandos do fundador 021 e IC03, e da mensagem que pediu este arquivo, existem só no histórico da conversa.
- Este arquivo e os relatórios preservam os requisitos resumidos e as frases literais principais, não os textos integrais.
- Recomendação [P]: o fundador guardar os textos originais dos comandos.

**Pareceres da IC02 (arquivo-fonte)**
- Estão só no upload e no scratchpad, ambos efêmeros.
- Estão fora do pacote porque contêm URLs com token.
- O fundador tem o original. Se quiser, uma cópia redigida pode ser incluída em pacote futuro [P].

**Arquivos fora dos pacotes**
- `CONTINUIDADE-DIRETRIZES.md` e `REGISTRO-FINANCEIRO-APIS.md` ficam em `/home/user`, no contêiner, e não estão em nenhum pacote entregue.
- Este pacote inclui cópias desses dois arquivos: `continuidade/CONTINUIDADE-DIRETRIZES.md` e `continuidade/REGISTRO-FINANCEIRO-APIS.md`.

**Comandos 001–013**
- Os textos integrais existem só nos históricos das sessões anteriores.
- Os resultados e as decisões estão nos pacotes e no CONTINUIDADE-DIRETRIZES.md.

**Raciocínio intermediário e correções**
- As explicações dadas no chat e as correções feitas durante a execução estão registradas, nos pontos relevantes, nos relatórios de cada pacote.
- Exemplo da IC03: a base de frequência do Gemini G e a falsa divergência da Perplexity, ambas corrigidas.
- Mensagens de status intermediárias não foram preservadas e não contêm decisões.

**Efemeridade do contêiner**
- Todos os workspaces em `/home/user` desaparecem quando o contêiner é recolhido.
- O que persiste são os pacotes entregues ao fundador.

## 11. Complementação final da IC03 (IC03-v1.1), 2026-12-11

**Comando:** "IC03 — Complementação final do laboratório de dimensionamento". A execução foi suspensa para aguardar os seis pareceres independentes do Conselho e retomada depois da leitura integral deles.

### Deliberações aprovadas pelo fundador (resumo fiel)

| Id | Deliberação |
|---|---|
| D01 | Encerrar a investigação teórica. Sem novas famílias de fórmulas; preservar os modelos; só correções indispensáveis; avançar para a investigação econômica. |
| D02 | Candidatos: Claude D, Instinct D, Claude E, GPT E, Instinct E, Instinct F. V3 é controle, sem presunção de validade. Demais modelos arquivados com rastreabilidade. No futuro, um modelo comercial principal (ainda não escolhido) e os outros comparados retrospectivamente num laboratório independente, cuja indisponibilidade não pode parar a operação. Não implementar agora. |
| D03 | Metragem nunca obrigatória. Distinguir declarada, aproximada, ausente e estimativa interna; nunca apresentar estimativa como fato declarado. |
| D04 | 8h continua referência provisória. Investigar 8h, 8h30, 9h, 9h30 e 10h sem homologar. Separar esforço, duração, trabalho diário e tempo comprometido. Validação jurídica necessária. |
| D05 | Aprendizado com serviços reais, coleta mínima por WhatsApp, organização automática e comparação retrospectiva. Remuneração integral no término antecipado com escopo e qualidade. Avaliação da cliente separada, sem sinalizar desconfiança à diarista. Nada implementado agora. |
| D06 | Só as complementações necessárias; sem repetição integral, sem famílias novas, sem pesquisa ampla de concorrentes. |
| D07 | Vários cenários de dimensionamento para a IC04. Não escolher fórmula por margem; não reduzir esforço artificialmente; preservar qualidade, remuneração atrativa e segurança. |

### Pareceres do Conselho sobre a IC03

- Seis pareceres: Grok, Perplexity, Gemini, Instinct, GPT Anônimo e Claude Anônimo.
- Arquivo consolidado com SHA-256 `a0ead889e71e76f3004577d40dd102e8898be2a0f0582269ff0db2fe9ff57cbf` e 3.202 linhas.
- Fica **fora** do pacote porque contém links externos; o fundador tem o original.
- Confronto e classificação das 49 observações em `docs-v1.1/03-CONFRONTO-PARECERES-CONSELHO.md`.

### Estado do laboratório

- **Configuração:** `config/modelos-v1.1.json`. A v1.0 está preservada e é reproduzida byte a byte.
- **Testes:** `tests/test_v11.py` com 46 verificações, `FALHAS: 0`; `tests/test_lab.py` com `FALHAS: 0`.
- **Resultados:** `resultados-v1.1/`, com 29 arquivos.
- **Relatórios:** `docs-v1.1/`; comece por `01-RELATORIO-EXECUTIVO-v1.1.md`.
- **Pendências do fundador [P]:**
  - P-13: composição pesada × avulsa do Claude;
  - P-15: premissa de produto (escopo integral ou janela priorizada);
  - matriz de escopo pesada × extras;
  - validação jurídica das fronteiras;
  - domínio do cálculo automático;
  - autorização da IC04.
- **Não realizado:** produção, n8n, bancos, fluxos, preços e remuneração intactos; nenhum commit ou push; nenhuma despesa (US$ 0); IC04 não iniciada.
- **Pacote:** `ic03-complementacao-v1.1.tar.gz`. O SHA-256 completo está na mensagem de entrega e em `/home/user/CONTINUIDADE-DIRETRIZES.md`. Um pacote não pode conter o próprio hash.
