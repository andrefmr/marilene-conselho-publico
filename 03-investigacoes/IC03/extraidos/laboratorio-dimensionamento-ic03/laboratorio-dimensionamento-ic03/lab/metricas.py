"""Métricas para calibração futura (proposta). NÃO há dados reais: este módulo só define o cálculo.
Entrada: CSV no formato de dados/modelo_observacoes.csv, uma linha por serviço realizado.
Uso: python3 -I lab/metricas.py <raiz> <observacoes.csv> <saida.csv>
Sem ajuste automático de coeficientes: só calcula indicadores para revisão humana supervisionada.
"""
import csv
import os
import statistics
import sys


def _f(x):
    return None if x in ("", None, "AUSENTE") else float(x)


def calcular(obs, modelos_ids):
    """obs: lista de dicts com 'estimado_<modelo>_min', 'trabalho_efetivo_min', 'escopo_concluido' (sim/nao),
    'extensao_min', 'termino_antecipado_min', 'faixa_inf_<modelo>_min', 'faixa_sup_<modelo>_min', 'm2_informada' (sim/nao)."""
    out = []
    validos = [o for o in obs if _f(o.get("trabalho_efetivo_min")) is not None]
    for mid in modelos_ids:
        pares = [(_f(o.get(f"estimado_{mid}_min")), _f(o["trabalho_efetivo_min"]), o) for o in validos]
        pares = [(e, r, o) for e, r, o in pares if e is not None]
        # serviços com escopo incompleto dão só um LIMITE INFERIOR do tempo necessário: separados
        completos = [(e, r, o) for e, r, o in pares if o.get("escopo_concluido") == "sim"]
        erros = [e - r for e, r, _ in completos]
        cob = [o for e, r, o in completos if _f(o.get(f"faixa_inf_{mid}_min")) is not None]
        dentro = sum(1 for o in cob if _f(o[f"faixa_inf_{mid}_min"]) <= _f(o["trabalho_efetivo_min"]) <= _f(o[f"faixa_sup_{mid}_min"]))
        erro_8h = sum(1 for e, r, _ in completos if (e > 480) != (r > 480))
        out.append({
            "modelo": mid, "n_servicos": len(pares), "n_escopo_completo": len(completos),
            "erro_absoluto_medio_min": round(statistics.mean(abs(x) for x in erros), 1) if erros else "AUSENTE",
            "erro_absoluto_mediano_min": round(statistics.median(abs(x) for x in erros), 1) if erros else "AUSENTE",
            "vies_medio_min(+superestima)": round(statistics.mean(erros), 1) if erros else "AUSENTE",
            "pct_subestimados": round(100 * sum(1 for x in erros if x < 0) / len(erros), 1) if erros else "AUSENTE",
            "pct_escopo_nao_concluido": round(100 * (len(pares) - len(completos)) / len(pares), 1) if pares else "AUSENTE",
            "pct_com_extensao": round(100 * sum(1 for _, _, o in pares if (_f(o.get("extensao_min")) or 0) > 0) / len(pares), 1) if pares else "AUSENTE",
            "pct_termino_antecipado": round(100 * sum(1 for _, _, o in pares if (_f(o.get("termino_antecipado_min")) or 0) > 0) / len(pares), 1) if pares else "AUSENTE",
            "erros_encaminhamento_8h": erro_8h,
            "cobertura_faixa_pct": round(100 * dentro / len(cob), 1) if cob else "AUSENTE",
        })
    return out


def valor_da_metragem(obs, id_com_area, id_sem_area):
    """Compara o erro absoluto de um modelo com área e de um modelo sem área sobre os MESMOS serviços completos."""
    d = []
    for o in obs:
        if o.get("escopo_concluido") != "sim":
            continue
        r, a, b = _f(o.get("trabalho_efetivo_min")), _f(o.get(f"estimado_{id_com_area}_min")), _f(o.get(f"estimado_{id_sem_area}_min"))
        if None not in (r, a, b):
            d.append(abs(b - r) - abs(a - r))
    return {"n": len(d), "ganho_medio_min_com_area": round(statistics.mean(d), 1) if d else "AUSENTE",
            "ganho_mediano_min_com_area": round(statistics.median(d), 1) if d else "AUSENTE"}


if __name__ == "__main__":
    raiz, entrada, saida = sys.argv[1:4]
    with open(entrada, encoding="utf-8") as fh:
        obs = list(csv.DictReader(fh))
    ids = sorted({k[len("estimado_"):-len("_min")] for k in (obs[0].keys() if obs else []) if k.startswith("estimado_")})
    rows = calcular(obs, ids)
    if rows:
        with open(saida, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(f"{len(obs)} observações; {len(rows)} modelos avaliados")
