# LEIA — Laboratório de dimensionamento IC03

Este laboratório é local, determinístico e usa apenas a biblioteca padrão do Python 3. Não tem banco de dados, interface, rede, hospedagem ou dependências externas.

**Não é solução de produção.**

## Estrutura

| Pasta / arquivo | Conteúdo |
|---|---|
| `config/modelos-v1.json` | 32 modelos, referências de mercado, faixas de incerteza, extras e conversões. Versão IC03-v1.0. É o único lugar com números de negócio. |
| `dados/cenarios.csv` | 28 cenários (7 originais e 21 ampliações) |
| `dados/modelo_observacoes.csv` | Modelo **vazio** para dados futuros de piloto |
| `lab/dimlab.py` | Motor: componentes, estimativa, arredondamentos, encaminhamento, faixas |
| `lab/executar.py` | Gera todos os resultados |
| `lab/auditoria.py` | Recalcula os números declarados nos pareceres |
| `lab/catalogo.py` | Gera o catálogo de fórmulas a partir da configuração |
| `lab/metricas.py` | Métricas de calibração futura (sem dados reais) |
| `tests/test_lab.py` | Âncoras numéricas, reprodutibilidade e métricas, estas com 3 linhas fictícias |
| `resultados/` | Saídas de `executar.py`: 11 CSV e 1 MD |
| `auditoria/` | Saídas de `auditoria.py` |
| `docs/` | Relatórios: comece por `RELATORIO-EXECUTIVO.md` |
| `CONTINUIDADE-MARILENE.md` | Retomada por uma nova sessão |

## Como reproduzir

Execute a partir da raiz do laboratório:

```
python3 -I lab/executar.py . resultados
python3 -I lab/auditoria.py . auditoria
python3 -I lab/catalogo.py . docs/CATALOGO-MODELOS.md
python3 -I tests/test_lab.py .
```

O teste deve terminar com `FALHAS: 0`. Ele refaz a execução em pasta temporária e compara os arquivos byte a byte com `resultados/`.

Para conferir a integridade do pacote, execute na raiz extraída:

```
sha256sum -c MANIFESTO.sha256
```

## Convenções

- **Unidade:** minutos de horas-profissional de **uma** profissional, brutos, antes de arredondar.
- **Valores ausentes:** `AUSENTE` significa não definido pelo autor ou fora do domínio. **Nunca** significa zero.
- **Bloco de 30 min:** max(piso, 30 · teto(min/30)), com piso de 180 min (240 na V0).
- **Hora inteira:** max(piso, 60 · teto(min/60)).
- **Encaminhamento histórico:**
  - até 480 min: 1 profissional;
  - até 960 min: 2 profissionais ou 2 dias;
  - acima disso: manual.
- **Identificadores:** `XXX02-*` é a fórmula original do autor. `-R` é reconstrução do laboratório. `LAB03-*` são hipóteses novas do laboratório.

## Como acrescentar um modelo ou calibrar

1. Copie `config/modelos-v1.json` para uma nova versão.
2. Edite os parâmetros, registrando a origem de cada um.
3. Rode novamente os comandos acima.

Não altere a versão v1.0.

## Correspondência com os entregáveis do comando (§14)

| # | Entregável | Arquivo |
|---|---|---|
| 1 | Relatório executivo | docs/RELATORIO-EXECUTIVO.md |
| 2 | Auditoria dos 6 pareceres | docs/AUDITORIA-PARECERES.md + auditoria/*.csv |
| 3 | Catálogo de fórmulas | docs/CATALOGO-MODELOS.md |
| 4 | Código-fonte | lab/*.py, tests/test_lab.py |
| 5 | Arquivo de configuração | config/modelos-v1.json |
| 6 | Matriz completa | dados/cenarios.csv, docs/MATRIZ-EXPERIMENTAL.md, resultados/resultados_modelos.csv |
| 7 | Resultados reproduzíveis | resultados/ (+ teste de reprodutibilidade) |
| 8 | Sensibilidade | docs/ANALISE-SENSIBILIDADE.md |
| 9 | Informação incompleta / m² desconhecido | docs/ANALISE-INFORMACAO-INCOMPLETA.md |
| 10 | Fronteira de 8h | docs/ANALISE-FRONTEIRA-8H.md |
| 11 | Comparação de mercado | docs/COMPARACAO-MERCADO.md |
| 12 | Proposta de calibração | docs/PROPOSTA-CALIBRACAO.md, lab/metricas.py, dados/modelo_observacoes.csv |
| 13 | Recomendação com confiança | docs/RELATORIO-EXECUTIVO.md, §13 do consolidado |
| 14 | Instruções de execução | este LEIA.md |
| 15 | Manifesto SHA-256 | MANIFESTO.sha256 |
| — | Relatório consolidado para o conselho | docs/RELATORIO-CONSOLIDADO-CONSELHO.md |
| — | Retomada por nova sessão | CONTINUIDADE-MARILENE.md, continuidade/ |

---

## Versão IC03-v1.1: complementação final (2026-12-11)

A v1.0 acima está **preservada**: `config/modelos-v1.json`, `resultados/`, `auditoria/` e `docs/`. A v1.1 acrescenta arquivos e não sobrescreve nenhum arquivo da v1.0.

| Pasta / arquivo | Conteúdo |
|---|---|
| `config/modelos-v1.1.json` | 6 candidatos + V3 controle + arquivados (`status`); regras dos autores para ambientes, frequência e área ausente; `historico_versoes` |
| `lab/dimlab.py` | Motor compatível com a v1.0; as regras novas só atuam quando a configuração as declara |
| `lab/complementar.py` | Gera `resultados-v1.1/` (29 arquivos, incluindo `ic04/`) |
| `lab/metricas.py` | Métricas futuras revisadas após os pareceres |
| `tests/test_v11.py` | 46 verificações: âncoras, propriedades, domínio, métricas fictícias, reprodutibilidade v1.1 e v1.0, meta-teste de falha |
| `docs-v1.1/` | Relatórios da complementação. Comece por `01-RELATORIO-EXECUTIVO-v1.1.md` |
| `docs-v1.1/RELATORIO-CONSOLIDADO-REVISAO-v1.1.md` | Tudo num único Markdown, para revisão independente |

### Reproduzir a v1.1

Execute a partir da raiz do laboratório:

```
python3 -I lab/complementar.py . resultados-v1.1
python3 -I tests/test_v11.py .
python3 -I tests/test_lab.py .
```

- Os dois testes devem terminar com `FALHAS: 0`.
- `test_v11.py` refaz a v1.1 duas vezes, compara as execuções byte a byte com `resultados-v1.1/` e também reproduz a v1.0.
- Um teste com falha imprime `FALHA` e termina com código 1.
- Tempo aproximado: 4 s para gerar e cerca de 1 min para os testes.
- Requer Python 3 com a biblioteca padrão, sem rede.

### Correspondência com os entregáveis do comando de complementação (§9)

| # | Entregável | Arquivo |
|---|---|---|
| 1 | Laboratório revisado | `lab/`, `config/modelos-v1.1.json`, `tests/test_v11.py` |
| 2 | Matriz estruturada consolidada | `resultados-v1.1/matriz_consolidada_v1.1.csv` |
| 3 | Inconsistências e correções | `docs-v1.1/02-RELATORIO-INCONSISTENCIAS-E-CORRECOES.md` |
| 4 | Antes × depois | `docs-v1.1/06-COMPARACAO-ANTES-DEPOIS.md`, `resultados-v1.1/comparacao_v1.0_v1.1.csv` |
| 5 | Matrizes das 5 fronteiras | `docs-v1.1/05-FRONTEIRAS.md`, `resultados-v1.1/fronteiras_*.csv`, `combinacoes_diarias.csv`, `duas_profissionais_e_dois_dias.csv` |
| 6 | Base de premissas da IC04 | `docs-v1.1/07-BASE-IC04.md`, `resultados-v1.1/ic04/` |
| 7 | Relatório executivo | `docs-v1.1/01-RELATORIO-EXECUTIVO-v1.1.md` |
| 8 | Continuidade | `CONTINUIDADE-MARILENE.md`, `continuidade/` |
| 9 | Markdown consolidado | `docs-v1.1/RELATORIO-CONSOLIDADO-REVISAO-v1.1.md` |
| 10 | Pacote, manifesto, instruções | `MANIFESTO.sha256`, este LEIA.md |
| — | Confronto com os seis pareceres do Conselho | `docs-v1.1/03-CONFRONTO-PARECERES-CONSELHO.md`, `resultados-v1.1/conferencia_contagens_conselho.csv` |
| — | Harmonização e metragem | `docs-v1.1/04-HARMONIZACAO-E-METRAGEM.md` |
| — | Informação mínima futura (conceitual) | `docs-v1.1/08-APRENDIZADO-FUTURO-INFORMACAO-MINIMA.md` |
