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


def _p90(xs):
    """Percentil 90 por posição mais próxima (sem interpolação), sobre valores já absolutos."""
    if not xs:
        return None
    o = sorted(xs)
    k = max(0, min(len(o) - 1, -(-9 * len(o) // 10) - 1))
    return o[k]


def calcular(obs, modelos_ids):
    """obs: lista de dicts com 'estimado_<modelo>_min', 'trabalho_efetivo_min', 'escopo_concluido' (sim/nao),
    'extensao_min', 'termino_antecipado_min', 'faixa_inf_<modelo>_min', 'faixa_sup_<modelo>_min', 'm2_informada' (sim/nao).
    v1.1 (após os pareceres do Conselho):
    - registro insuficiente = sem duração efetiva ou sem informação de escopo; fica fora de todas as métricas de erro;
    - escopo incompleto dá só LIMITE INFERIOR do tempo necessário: entra apenas na contagem de subestimação certa;
    - extensão e término antecipado em branco NÃO valem zero: denominador = registros com o campo informado;
    - cobertura de faixa exige limite inferior E superior;
    - erro de fronteira separado em subdimensionamento e superdimensionamento;
    - disponibilidade: % dos registros suficientes em que o modelo tinha estimativa calculável."""
    out = []
    suficientes = [o for o in obs if _f(o.get("trabalho_efetivo_min")) is not None and o.get("escopo_concluido") in ("sim", "nao")]
    n_insuf = len(obs) - len(suficientes)
    for mid in modelos_ids:
        pares = [(_f(o.get(f"estimado_{mid}_min")), _f(o["trabalho_efetivo_min"]), o) for o in suficientes]
        pares = [(e, r, o) for e, r, o in pares if e is not None]
        completos = [(e, r, o) for e, r, o in pares if o.get("escopo_concluido") == "sim"]
        incompletos = [(e, r, o) for e, r, o in pares if o.get("escopo_concluido") == "nao"]
        erros = [e - r for e, r, _ in completos]
        absol = [abs(x) for x in erros]
        # incompleto com real >= estimado: o tempo necessário é MAIOR que o real, logo a subestimação é certa
        sub_certa_inc = sum(1 for e, r, _ in incompletos if r >= e)
        cob = [o for e, r, o in completos
               if _f(o.get(f"faixa_inf_{mid}_min")) is not None and _f(o.get(f"faixa_sup_{mid}_min")) is not None]
        dentro = sum(1 for o in cob if _f(o[f"faixa_inf_{mid}_min"]) <= _f(o["trabalho_efetivo_min"]) <= _f(o[f"faixa_sup_{mid}_min"]))
        sub8 = sum(1 for e, r, _ in completos if e <= 480 < r)
        sup8 = sum(1 for e, r, _ in completos if r <= 480 < e)
        sub8 += sum(1 for e, r, _ in incompletos if e <= 480 < r)  # incompleto acima de 8h com estimativa ≤ 8h: certo
        ext = [o for _, _, o in pares if _f(o.get("extensao_min")) is not None]
        ant = [o for _, _, o in pares if _f(o.get("termino_antecipado_min")) is not None]
        pct = (lambda a, b: round(100 * a / b, 1) if b else "AUSENTE")
        out.append({
            "modelo": mid, "n_registros": len(obs), "n_registros_insuficientes": n_insuf,
            "n_suficientes": len(suficientes), "n_servicos": len(pares),
            "pct_estimativa_calculavel": pct(len(pares), len(suficientes)),
            "n_escopo_completo": len(completos), "n_escopo_incompleto": len(incompletos),
            "erro_absoluto_medio_min": round(statistics.mean(absol), 1) if erros else "AUSENTE",
            "erro_absoluto_mediano_min": round(statistics.median(absol), 1) if erros else "AUSENTE",
            "erro_absoluto_p90_min": _p90(absol) if erros else "AUSENTE",
            "vies_medio_min(+superestima)": round(statistics.mean(erros), 1) if erros else "AUSENTE",
            "pct_subestimados": pct(sum(1 for x in erros if x < 0), len(erros)),
            "pct_subestimados_mais_de_30min": pct(sum(1 for x in erros if x < -30), len(erros)),
            "n_incompletos_com_subestimacao_certa": sub_certa_inc,
            "pct_subestimacao_limite_inferior": pct(sum(1 for x in erros if x < 0) + sub_certa_inc, len(pares)),
            "pct_escopo_nao_concluido": pct(len(incompletos), len(pares)),
            "n_extensao_informada": len(ext),
            "pct_com_extensao": pct(sum(1 for o in ext if _f(o["extensao_min"]) > 0), len(ext)),
            "n_termino_informado": len(ant),
            "pct_termino_antecipado": pct(sum(1 for o in ant if _f(o["termino_antecipado_min"]) > 0), len(ant)),
            "subdimensionamento_8h": sub8, "superdimensionamento_8h": sup8,
            "erros_encaminhamento_8h": sub8 + sup8,
            "n_com_faixa_completa": len(cob),
            "cobertura_faixa_pct": pct(dentro, len(cob)),
        })
    return out


def valor_da_metragem(obs, id_com_area, id_sem_area):
    """Compara o erro absoluto de um modelo com área e de um modelo sem área sobre os MESMOS serviços completos.
    Para isolar o valor da metragem, compare pares com a MESMA estrutura de ambientes (ex.: INS02-E ou INS02-F
    contra INS02-D) ou o mesmo modelo com a metragem real e com a metragem ocultada. Comparar famílias diferentes
    mistura o efeito da área com o efeito dos demais coeficientes."""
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
