"""Gera o CATALOGO-MODELOS.md a partir da configuração (fonte única da verdade).
Uso: python3 -I lab/catalogo.py <raiz> <saida.md>
"""
import json
import os
import sys

raiz, saida = sys.argv[1], sys.argv[2]
cfg = json.load(open(os.path.join(raiz, "config", "modelos-v1.json"), encoding="utf-8"))
L = [f"# Catálogo de fórmulas e parâmetros — {cfg['versao_config']}", "",
     cfg["aviso"], "",
     "Famílias do comando IC03: A = V3 histórica; B = V0 histórica; C = metragem recalibrada; D = ambientes; "
     "E = híbrido linear; F = híbrido residual; G = híbrido não linear; H = outras propostas.",
     "Atenção: a letra usada por cada autor NÃO coincide necessariamente com a família do comando IC03 "
     "(ex.: o 'G' do Claude é uma regra por cômodos; o 'E' do Instinct e da Perplexity é residual = família F).", ""]
L += ["| ID | Autor | Família IC03 | Tipo de cálculo | Usa m² | Modalidade | Reconstrução |", "|---|---|---|---|---|---|---|"]
for m in cfg["modelos"]:
    mod = m.get("modalidade", {}).get("tipo", "indefinido")
    L.append(f"| {m['id']} | {m['autor']} | {m['familia']} | {m['tipo']} | {m.get('usa_area')} | {mod} | {'sim' if m.get('reconstrucao') else 'não'} |")
L.append("")
for m in cfg["modelos"]:
    L += [f"## {m['id']} — {m['autor']}", "",
          f"- **Fórmula original (do autor):** {m['formula_original']}",
          f"- **Parâmetros usados no laboratório:** `{json.dumps(m['params'], ensure_ascii=False)}`",
          f"- **Origem declarada dos parâmetros:** {m.get('origem_params', 'AUSENTE')}",
          f"- **Modalidades:** `{json.dumps(m.get('modalidade', {}), ensure_ascii=False)}`"]
    if m.get("condicao"):
        L.append(f"- **Condição:** `{json.dumps(m['condicao'], ensure_ascii=False)}`")
    if m.get("frequencia"):
        L.append(f"- **Frequência:** `{json.dumps(m['frequencia'], ensure_ascii=False)}` (base do autor: {m.get('base_frequencia')})")
    if m.get("reconstrucao"):
        L.append(f"- **RECONSTRUÇÃO (não é o original):** {m['reconstrucao']}")
    L.append("")
L += ["## Referências de mercado (não são modelos de esforço)", ""]
for r in cfg["referencias_mercado"]:
    L.append(f"- **{r['id']}**: {r['formula']}. {r['natureza']}.")
L += ["", "## Camadas de incerteza (complementares; não são estimativas centrais)", ""]
for u in cfg["camadas_incerteza"]:
    L.append(f"- **{u['id']}** ({u['autor']}): `{json.dumps({k: v for k, v in u.items() if k not in ('id', 'autor')}, ensure_ascii=False)}`")
L += ["", "## Extras (minutos; somados antes do arredondamento único)", ""]
for k, v in cfg["extras_min"].items():
    L.append(f"- {k}: histórico {v['historico']}; faixa do conselho {v['faixa_conselho'][0]}–{v['faixa_conselho'][1]}")
open(saida, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("catálogo:", len(cfg["modelos"]), "modelos")
