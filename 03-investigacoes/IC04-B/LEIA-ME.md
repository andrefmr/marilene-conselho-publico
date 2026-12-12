# IC04-B · Laboratório de viabilidade comercial e econômica

Estado: **Blocos 1 a 4 concluídos (1.1, 2.1 e 3.1 incluídos). Laboratório parado, aguardando deliberação do fundador.**

Comece por: `docs/14-RESUMO-EXECUTIVO.md`, `docs/15-DOCUMENTO-PARA-O-CONSELHO.md` e `docs/00-INDICE-ENTREGAVEIS.md` (os 18 entregáveis).

Registro vigente: `config/parametros-v4.csv` (v3.1 sem alteração + hipóteses de etapa e evidência). Motor oficial: `lab/motor.py`. Os registros e o motor anteriores ficam preservados para reprodução de cada bloco.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `00-*.md` | comando, autorização e passagem (não editar) |
| `CONTINUIDADE.md` | estado, decisões, testes, lacunas, commits e próximos passos |
| `config/` | registro único de parâmetros e log de reclassificações |
| `lab/` | código Python, só biblioteca padrão, determinístico |
| `testes/` | testes de consistência (`unittest`) |
| `resultados/` | CSVs de todos os blocos (subpastas por bloco) e saída dos testes |
| `docs/` | 01 inventário · 02 metodologia · 03 fluxos · 04 lacunas e contrapontos · 05 ponto de controle · 06 Bloco 1.1 (resposta ao parecer) · 07 Bloco 2 (B01 a B04) · 08 Bloco 2.1 · 09 Bloco 3 (B05 e B06) · 10 Bloco 3.1 · 11 Bloco 4 (B07 e B08) · 12 auditoria · 13 consolidação · 14 resumo executivo · 15 documento para o Conselho · 00 índice dos entregáveis |
| `evidencias/` | registro de buscas (10 de 40) e lista de verificação para o ChatGPT |
| `pacote/` | entregável 18: pacote final `.tar.gz`, SHA-256 e instruções de verificação |

## Reprodução

```bash
cd 04-investigacoes/IC04/IC04-B
python3 -I lab/preparar_entradas.py /tmp/ic04b-entradas      # confere hashes e extrai fora do repositório
IC04B_ENTRADAS=/tmp/ic04b-entradas python3 -I lab/executar_bloco1.py
python3 -I lab/executar_bloco11.py                         # Bloco 1.1
python3 -I lab/bloco2.py                                   # Bloco 2
IC04B_ENTRADAS=/tmp/ic04b-entradas python3 -I lab/bloco21.py   # Bloco 2.1
python3 -I lab/bloco3.py                                   # Bloco 3
python3 -I lab/bloco31.py                                  # Bloco 3.1
python3 -I lab/bloco4.py                                   # Bloco 4 (B07, B08, consolidação)
python3 -I lab/auditoria.py                                # auditoria do §8
IC04B_ENTRADAS=/tmp/ic04b-entradas python3 -I -m unittest discover -s testes -v
```

- O destino da extração precisa ser um diretório novo, fora do repositório.
- Os pacotes extraídos não são versionados; os originais já estão em `04-investigacoes/*/originais/`.
- Resultados determinísticos: rodar de novo produz os mesmos CSVs. Conferência: `config/MANIFESTO-RESULTADOS-v4.sha256` (a regeneração completa a partir do HEAD reproduz todos, exceto os dois CSVs do Bloco 2 com diferença documentada, achado A1).
- Nada aqui é preço, repasse, taxa, margem ou fórmula homologados. Pontos "ilustrativos" são hipóteses de teste.
