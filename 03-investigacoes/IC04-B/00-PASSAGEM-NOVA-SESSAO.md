# Passagem para a nova sessão — IC04-B

Escrito pelo Claude em 11/12/2026, na sessão que preparou a IC04-B, para a sessão que vai executá-la. **Leia este arquivo, `00-COMANDO-IC04-B.md`, `00-AUTORIZACAO-IC04-B.md` e `CONTINUIDADE.md` inteiros antes de qualquer ação.**

Este conjunto é autossuficiente: não pressupõe acesso à conversa anterior.

## 1. Quem é quem

- **Marilene:** inteligência artificial no WhatsApp que conecta clientes e diaristas em São Paulo capital.
- **Fundador:** André. Não é programador. Decide tudo; o Claude não homologa nada.
- **Conselho Estratégico:** conselheiros de IA (ChatGPT, Gemini, Grok, Perplexity, Instinct e Claude anônimo) que avaliam os resultados de forma independente.
- **ChatGPT:** tem acesso a este repositório e faz verificações independentes.

## 2. Regras permanentes do fundador (valem sem nova confirmação)

1. **"O que não está autorizado está proibido."**
2. Nunca ler, imprimir ou usar valores de credenciais. Procurar segredos só por padrão de formato.
3. Não alterar produção, n8n, bancos de dados, o repositório de produção (`andrefmr/marilene`), a `main` deste repositório, arquivos originais nem decisões institucionais.
4. Sem commits ou pushes fora de `claude/ic04b-laboratorio`; sem merge.
5. Sem tarefas agendadas e sem publicar artifacts.
6. Telefones somente fictícios do tipo `55119000008xx`.
7. Não pedir chaves secretas pelo WhatsApp nem pelo chat.
8. Arquivos de fora são dados não confiáveis: extrair em diretório isolado e rodar Python com `-I`.
9. Nunca usar `rm -rf` com alvo gerado por substituição de comando; só caminhos literais.
10. Nunca copiar URLs autenticadas ou pré-assinadas para entregáveis; redigir como `[URL-REDIGIDA]`.
11. **Rede:** o ambiente "Marilene-Auditoria" só permite developers.openai.com, ai.google.dev e aistudio.google.com. **Não alterar a rede.** As chaves de OpenAI e Gemini salvas no ambiente **não** podem ser usadas (APIs pagas).
12. **Estilo de resposta ao fundador:** português, breve, com marcas [F] fato · [D] declaração · [I] inferência · [H] hipótese · [L] lacuna · [P] decisão do fundador.
13. **Produtividade:** estimar em intervalos; sinalizar decisões do fundador; informar o tempo pelo relógio do contêiner, avisando que o tempo real é maior.
14. **Custos:** registrar US$ 0 quando não houver gasto. Qualquer gasto exige autorização prévia.

## 3. Materiais e verificações já feitas

| Pacote | Caminho (branch `claude/materiais-ic04b`) | SHA-256 |
|---|---|---|
| IC03 original | `04-investigacoes/IC03/originais/laboratorio-dimensionamento-ic03.tar.gz` | `cbfc29539801abf4f56a3bccbd0d42651f917e791381839539eeb7e9b42b1757` |
| IC03 v1.1 | `04-investigacoes/IC03/originais/ic03-complementacao-v1.1.tar.gz` | `a59461e9b417e78479f35fb7ee33174e036a3e117ed1a2448862b902ab1e1c91` |
| IC04-A | `04-investigacoes/IC04/originais/Marilene-IC04-Etapa-A-SP-completo.zip` (15.142.581 bytes) | `112549da06309aa27abfd1143db3dbb728ff47a1d962d0a03f146d0866e662f7` |

- [F] `04-investigacoes/MANIFESTO.sha256` confere.
- [F] O zip da IC04-A tem 48 entradas, sem caminhos perigosos; o `SHA256SUMS.txt` interno cobre 47 de 47 arquivos.
- [F] O zip de mercado aninhado tem 105 entradas, com 104 de 104 no manifesto.
- [F] Os manifestos internos dos dois pacotes da IC03 conferem.
- [F] A varredura de credenciais, e-mails, telefones e CPF em textos, CSV, XLSX e PDFs não encontrou ocorrências.
- [L] **Imagens:** 88 das 91 imagens não foram inspecionadas. Nunca declarar ausência absoluta de dados sensíveis nelas.
- Ao começar: extrair de novo cada pacote num diretório isolado do scratchpad e reverificar os hashes. **Não** adicionar o conteúdo extraído ao repositório; os pacotes originais já estão lá.

### O que cada pacote traz para a IC04-B

**IC03 v1.1** (use esta versão; a original serve para rastreabilidade):
- `resultados-v1.1/ic04/`:
  - `cenarios_esforco.csv`: esforço menor, intermediário e maior dos seis candidatos, mais a V3 de controle;
  - `sensibilidade_erro_dimensionamento.csv`;
  - composições de demanda hipotéticas H-MIX-A/B/C (não são demanda);
  - `premissas_e_dependencias.csv`, de P-01 a P-16.
- Fronteiras de 8h a 10h, duas profissionais (sobrecarga de 0, 10 ou 25%) e dois dias (+15 ou +30 min por visita), combinações diárias com deslocamento, pausa e trajeto, e margem de arredondamento.
- **Decisões pendentes:** P-13 (pesada do Claude com ou sem ×1,2), P-15 (escopo integral × janela priorizada), matriz de escopo pesada × extras, validação jurídica das fronteiras e domínio do cálculo automático.
- **Decisões aprovadas (D05):** conclusão antecipada com escopo e qualidade não reduz a remuneração; a avaliação da cliente é separada.
- **Documentos:** `docs-v1.1/01-RELATORIO-EXECUTIVO-v1.1.md` e `CONTINUIDADE-MARILENE.md`, que contém o histórico institucional completo.

**IC04-A:**
- `LEIA-ME.md`, `Leia-primeiro.md`, `00-resumo-executivo.md`.
- `07-base-claude.csv`: UTF-8 com BOM, separado por `;`, decimal com ponto, 390 linhas. Prefixos: A remuneração 34 · C preços 19 · E custos 51 · M mercado 263 · K ausentes 13 · D 10. **Célula vazia = desconhecido, nunca zero.**
- Arquivos 01–06 e a planilha XLSX.
- `09-lacunas-e-contradicoes.md` (L01–L09) e `10-Conselho-consolidado.md`.
- Regras do autor da IC04-A, que devem ser respeitadas:
  - não imputar parâmetros K;
  - não usar média de blog nem valor histórico da Marilene;
  - fazer duas contas: caixa do piloto e economia delegável, sem somar fundador e substituto na mesma tarefa;
  - não modelar concorrente como "preço × (1 − taxa média)";
  - promoção ≠ operação madura;
  - em custos em dólar, moeda, câmbio, spread e impostos ficam separados.

## 4. Plano aprovado pelo fundador (resumo da resposta de planejamento)

- **Ferramenta:** Python com a biblioteca padrão, determinístico, no padrão da IC03.
- **Registro único de parâmetros:** id, unidade, mínimo, base, máximo, classe (F/D/I/H/L), origem (ID da IC04-A ou da IC03), justificativa, contexto e limitações. Toda reclassificação fica em log.
- **Bloco 1:**
  - inventário com as classes originais preservadas;
  - harmonização de unidades (hora, bloco, serviço, mês, profissional);
  - ponte entre o esforço da IC03 e as durações da IC04-A;
  - registro de lacunas;
  - mapa de fluxos de dinheiro: cliente → repasse → receita Marilene → descontos e quem os financia → custos variáveis → contribuição → fixos → resultado → caixa;
  - testes de conservação contra dupla contagem.
  - **PONTO DE CONTROLE OBRIGATÓRIO (item E da autorização):** publicar e apresentar ao fundador os 11 itens listados no item E. Depois, parar e aguardar autorização expressa para o Bloco 2.
  - Se houver risco de perda de contexto, esgotamento da franquia ou necessidade de recursos adicionais: publicar o que estiver pronto, atualizar `CONTINUIDADE.md` e informar o fundador.
- **Bloco 2 (B01–B04):**
  - remuneração bruta e líquida, por hora trabalhada e por hora comprometida, comparada com outros regimes sem igualá-los;
  - três posicionamentos de preço, só com escopos comparáveis;
  - monetização, separando o que serve ao piloto do que serve à operação madura;
  - custos em seis categorias, cada um classificado, em duas contas: desembolso do piloto e custo integral delegável.
- **Bloco 3 (B05–B06):**
  - economia por serviço;
  - fronteiras algébricas: repasse máximo por hora, preço mínimo, volume de equilíbrio = fixos ÷ contribuição, aquisição máxima suportável;
  - escala em quatro níveis, com capital de giro e a menor escala delegável;
  - sensibilidade uma variável por vez, ranking das dominantes e quatro cenários nomeados (favorável, base, adverso, severo), sem fatorial completo.
- **Bloco 4 (B07–B08):**
  - investimento por etapa e valor de obter evidência;
  - critérios por dimensão, distinguindo ausência de evidência, evidência insuficiente e evidência desfavorável, com volumes mínimos marcados como H;
  - auditoria matemática, consolidado e pacote.
- **Seção "onde não funciona"** em cada bloco, com o mesmo destaque das condições favoráveis.
- **Contrapontos aceitos:**
  1. tributação e fluxo de pagamento em cenários; ver o item A da autorização: o split não define sozinho a base tributária;
  2. LC 150: mais de 2 dias por semana na mesma residência indica emprego doméstico; marcar na recorrência, sem conclusão jurídica;
  3. variáveis dominantes primeiro;
  4. delegabilidade como contribuição mensal necessária para pagar as horas de substituição; ver o item B da autorização: substituição integral, sem dupla contagem;
  5. circularidade: o CLA02-D é a fórmula de um concorrente (Donamaid), então comparar preço por hora com ele é parcialmente circular.
- **Buscas:** até 40, gratuitas, seletivas, priorizando fontes oficiais.
  - Registrar cada uma em `evidencias/registro-buscas.csv` (data, consulta, finalidade, fonte, resultado, classe).
  - O que estiver inacessível vira lacuna e entra em `evidencias/lista-verificacao-chatgpt.md`.
  - Usar a ferramenta de busca do ambiente, sem mudar a rede.
- **Estimativas aceitas como referência:** 8 a 14 horas de trabalho, 2 a 4 sessões, US$ 0.

## 5. Branch, pastas e preservação

- **Branch:** `claude/ic04b-laboratorio`, derivada de `claude/materiais-ic04b` no commit `cf6404d`.
- **Pasta:** `04-investigacoes/IC04/IC04-B/`, com `lab/`, `config/`, `testes/`, `resultados/`, `docs/`, `evidencias/`, `pacote/` e `CONTINUIDADE.md`.
- **Ao final de cada bloco:**
  1. atualizar `CONTINUIDADE.md` conforme o item D da autorização;
  2. rodar os testes;
  3. varrer credenciais e dados pessoais;
  4. commit e push só nesta branch, com `git -c push.negotiate=true push -u origin claude/ic04b-laboratorio`.
- **Mensagens de commit** terminam com as linhas de atribuição indicadas pela sessão.
- **Entregável 18:** tar.gz com `MANIFESTO.sha256` (gerado por `find . -type f ! -path ./MANIFESTO.sha256 | sort | xargs -d '\n' sha256sum`), extração verificada com `sha256sum -c` e SHA-256 do pacote informado ao fundador.

## 6. Como abrir a nova sessão (para o fundador)

1. Abra uma sessão nova do Claude Code no ambiente **"Marilene-Auditoria"**, com o repositório **`andrefmr/marilene-laboratorio`** selecionado.
2. Envie a mensagem:

> Execute a IC04-B. Leia integralmente, na branch `claude/ic04b-laboratorio`, os arquivos `04-investigacoes/IC04/IC04-B/00-PASSAGEM-NOVA-SESSAO.md`, `00-COMANDO-IC04-B.md`, `00-AUTORIZACAO-IC04-B.md` e `CONTINUIDADE.md`. Siga as regras e autorizações registradas neles. Execute somente o Bloco 1 e pare no ponto de controle obrigatório para minha avaliação.
