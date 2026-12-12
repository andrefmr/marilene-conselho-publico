"""Executa todas as análises do laboratório IC03 e grava CSV e Markdown em <saida>.
Uso: python3 -I lab/executar.py <raiz_do_laboratorio> <pasta_saida>
Determinístico: duas execuções produzem arquivos idênticos byte a byte.
"""
import copy
import csv
import os
import statistics
import sys

RAIZ = os.path.abspath(sys.argv[1])
SAIDA = os.path.abspath(sys.argv[2])
sys.path.insert(0, os.path.join(RAIZ, "lab"))
import dimlab as D  # noqa: E402

CFG = D.carregar_config(os.path.join(RAIZ, "config", "modelos-v1.json"))
MODELOS = CFG["modelos"]
MODS = ("convencional", "pesada", "pre_mudanca")
os.makedirs(SAIDA, exist_ok=True)
AUS = "AUSENTE"


def ler_cenarios():
    out = []
    with open(os.path.join(RAIZ, "dados", "cenarios.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            out.append({"id": r["id"], "grupo": r["grupo"], "tipo_imovel": r["tipo_imovel"],
                        "m": float(r["m2"]), "Q": int(r["quartos"]), "B": int(r["banheiros"]),
                        "L": int(r["lavabos"]), "salas": int(r["salas"]), "cozinhas": int(r["cozinhas"]),
                        "areas_servico": int(r["areas_servico"]), "pavimentos": int(r["pavimentos"])})
    return out


CENS = ler_cenarios()
ORIG = [c for c in CENS if c["grupo"] == "original"]


def fmt(x, nd=1):
    if x is None:
        return AUS
    if isinstance(x, float):
        return f"{x:.{nd}f}"
    return str(x)


def grava(nome, rows):
    caminho = os.path.join(SAIDA, nome)
    with open(caminho, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return len(rows)


def piso(mod):
    return mod.get("piso_min", CFG["arredondamento_padrao"]["piso_min"])


def h(m):
    return None if m is None else m / 60


# 1. resultados por modelo -------------------------------------------------
def resultados():
    rows = []
    for mo in MODELOS:
        for c in CENS:
            for md in MODS:
                r = D.estimar(mo, c, md)
                mi = r["minutos"]
                b30 = D.bloco30(mi, piso(mo))
                rows.append({
                    "modelo": mo["id"], "autor": mo["autor"], "familia": mo["familia"], "cenario": c["id"],
                    "grupo": c["grupo"], "m2": c["m"], "Q": c["Q"], "B": c["B"], "L": c["L"],
                    "pavimentos": c["pavimentos"], "modalidade": md, "status": r["status"],
                    "minutos_brutos": fmt(mi), "horas_brutas": fmt(h(mi), 2),
                    "horas_bloco30": fmt(h(b30), 1), "horas_inteiras": fmt(h(D.hora_inteira(mi, piso(mo))), 0),
                    "piso_aplicado": AUS if mi is None else ("sim" if mi < piso(mo) else "nao"),
                    "encaminhamento_historico_bruto": D.encaminhamento_historico(mi) or AUS,
                    "encaminhamento_historico_bloco30": D.encaminhamento_historico(b30) or AUS,
                    "alerta": ("escada/pavimentos não modelados" if c["pavimentos"] > 1 else "") +
                              ("; " + r["nota"] if r["nota"] else ""),
                })
    return rows


# 2. fronteira de 8h ---------------------------------------------------------
def fronteira(res):
    rows = []
    for mo in MODELOS:
        for md in MODS:
            for conj, ids in (("7_originais", {c["id"] for c in ORIG}), ("matriz_completa", {c["id"] for c in CENS})):
                sel = [r for r in res if r["modelo"] == mo["id"] and r["modalidade"] == md and r["cenario"] in ids]
                ok = [r for r in sel if r["minutos_brutos"] != AUS]
                mins = [float(r["minutos_brutos"]) for r in ok]
                b30 = [D.bloco30(x, piso(mo)) for x in mins]
                hi = [D.hora_inteira(x, piso(mo)) for x in mins]
                linha = {"modelo": mo["id"], "modalidade": md, "conjunto": conj, "n_cenarios": len(sel),
                         "n_calculaveis": len(ok),
                         "n_piso_aplicado": sum(1 for x in mins if x < piso(mo)),
                         "n_gt8h_bruto": sum(1 for x in mins if x > 480),
                         "n_gt8h_bloco30": sum(1 for x in b30 if x > 480),
                         "n_gt8h_hora_inteira": sum(1 for x in hi if x > 480),
                         "n_gt10h_bruto": sum(1 for x in mins if x > 600),
                         "n_gt16h_bruto": sum(1 for x in mins if x > 960),
                         "n_muda_encaminhamento_por_arredondamento":
                             sum(1 for x, y in zip(mins, b30) if D.encaminhamento_historico(x) != D.encaminhamento_historico(y))}
                for cam in CFG["camadas_incerteza"]:
                    cruza = 0
                    for x in mins:
                        lo, hi_ = D.faixa_incerteza(cam, x, modalidade=md)
                        if lo <= 480 < hi_:
                            cruza += 1
                    linha[f"n_faixa_cruza_8h_{cam['id']}"] = cruza
                rows.append(linha)
    return rows


# 3. sensibilidade marginal ---------------------------------------------------
def sensibilidade():
    rows = []
    bases = [c for c in CENS if c["id"] in ("P03", "P04", "P05", "P07")]
    variacoes = [("+10 m2", {"m": 10}), ("+1 quarto (mesma área)", {"Q": 1}),
                 ("+1 banheiro completo", {"B": 1}), ("+1 lavabo", {"L": 1})]
    for mo in MODELOS:
        for b in bases:
            base = D.estimar(mo, b)["minutos"]
            for nome, dv in variacoes:
                c2 = dict(b)
                for k, v in dv.items():
                    c2[k] = c2[k] + v
                novo = D.estimar(mo, c2)["minutos"]
                rows.append({"modelo": mo["id"], "cenario_base": b["id"], "variacao": nome,
                             "base_min": fmt(base), "novo_min": fmt(novo),
                             "delta_min": fmt(None if base is None or novo is None else novo - base),
                             "muda_bloco30": AUS if base is None or novo is None else
                             ("sim" if D.bloco30(base, piso(mo)) != D.bloco30(novo, piso(mo)) else "nao")})
            for nome, kw in (("condição acumulada", {"condicao": "acumulada"}),
                             ("frequência avulsa (vs base do autor)", {"frequencia": "avulsa"}),
                             ("frequência recorrente (vs base do autor)", {"frequencia": "recorrente"})):
                r = D.estimar(mo, b, **kw)
                novo = r["minutos"]
                rows.append({"modelo": mo["id"], "cenario_base": b["id"], "variacao": nome,
                             "base_min": fmt(base), "novo_min": fmt(novo) if novo is not None else f"{AUS} ({r['status']})",
                             "delta_min": fmt(None if base is None or novo is None else novo - base),
                             "muda_bloco30": AUS if base is None or novo is None else
                             ("sim" if D.bloco30(base, piso(mo)) != D.bloco30(novo, piso(mo)) else "nao")})
    return rows


# 4. continuidade -------------------------------------------------------------
def continuidade():
    rows = []
    configs = [("2q1b1L", 2, 1, 1), ("3q2b0L", 3, 2, 0), ("4q3b1L", 4, 3, 1)]
    for mo in MODELOS:
        if mo.get("usa_area") is False:
            continue
        for nome, Q, B, L in configs:
            prev, saltos, maxd, maxd_m, mudancas_bloco = None, [], 0.0, None, 0
            vals = {}
            for m in range(20, 301):
                cen = {"m": float(m), "Q": Q, "B": B, "L": L}
                v = D.estimar(mo, cen)["minutos"]
                vals[m] = v
                if prev is not None and v is not None:
                    d = v - prev
                    if abs(d) > maxd:
                        maxd, maxd_m = abs(d), m
                    if abs(d) >= 10:
                        saltos.append(m)
                    if D.bloco30(v, piso(mo)) != D.bloco30(prev, piso(mo)):
                        mudancas_bloco += 1
                prev = v
            def incl(a, b):
                return None if vals.get(a) is None or vals.get(b) is None else (vals[b] - vals[a]) / (b - a)
            rows.append({"modelo": mo["id"], "configuracao": nome,
                         "maior_variacao_por_1m2_min": fmt(maxd), "em_m2": maxd_m or AUS,
                         "n_descontinuidades_ge10min": len(saltos),
                         "m2_descontinuidades": " ".join(map(str, saltos[:12])) or "nenhuma",
                         "inclinacao_media_40_60": fmt(incl(40, 60), 2),
                         "inclinacao_media_180_200": fmt(incl(180, 200), 2),
                         "inclinacao_media_280_300": fmt(incl(280, 300), 2),
                         "trocas_de_bloco30_20_a_300m2": mudancas_bloco})
    return rows


# 5. informação incorreta -------------------------------------------------------
def erro_informacao():
    rows = []
    for mo in MODELOS:
        for c in ORIG[2:]:
            base = D.estimar(mo, c)["minutos"]
            for nome, alt in (("m −20%", {"m": c["m"] * 0.8}), ("m −10%", {"m": c["m"] * 0.9}),
                              ("m +10%", {"m": c["m"] * 1.1}), ("m +20%", {"m": c["m"] * 1.2}),
                              ("banheiro −1", {"B": max(1, c["B"] - 1)}), ("banheiro +1", {"B": c["B"] + 1}),
                              ("lavabo omitido", {"L": 0}), ("lavabo declarado como banheiro", {"B": c["B"] + c["L"], "L": 0})):
                c2 = dict(c)
                c2.update(alt)
                if c2 == c:
                    continue
                v = D.estimar(mo, c2)["minutos"]
                ok = base is not None and v is not None
                rows.append({"modelo": mo["id"], "cenario": c["id"], "erro_de_entrada": nome,
                             "base_min": fmt(base), "com_erro_min": fmt(v),
                             "delta_min": fmt(v - base) if ok else AUS,
                             "delta_pct": fmt(100 * (v - base) / base) if ok else AUS,
                             "muda_bloco30": ("sim" if D.bloco30(v, piso(mo)) != D.bloco30(base, piso(mo)) else "nao") if ok else AUS,
                             "muda_encaminhamento": ("sim" if D.encaminhamento_historico(v) != D.encaminhamento_historico(base) else "nao") if ok else AUS})
    return rows


# 6. elasticidade de parâmetros (±20%, um por vez) --------------------------------
def elasticidade():
    rows = []
    alvo = [c for c in CENS if c["id"] in ("P03", "P05", "P07")]
    for mo in MODELOS:
        numericos = []
        for k, v in mo["params"].items():
            if isinstance(v, (int, float)) and not isinstance(v, bool) and k not in ("m_max_dominio", "limiar") and v != 0:
                numericos.append((k, None))
            elif isinstance(v, dict) and k in ("modulos", "modulos_W", "coef"):
                for kk, vv in v.items():
                    if isinstance(vv, (int, float)):
                        numericos.append((k, kk))
        for k, kk in numericos:
            for c in alvo:
                base = D.estimar(mo, c)["minutos"]
                res = {}
                for f in (0.8, 1.2):
                    m2 = copy.deepcopy(mo)
                    if kk is None:
                        m2["params"][k] = mo["params"][k] * f
                    else:
                        m2["params"][k][kk] = mo["params"][k][kk] * f
                    res[f] = D.estimar(m2, c)["minutos"]
                ok = base is not None and res[0.8] is not None
                rows.append({"modelo": mo["id"], "parametro": k if kk is None else f"{k}.{kk}", "cenario": c["id"],
                             "base_min": fmt(base), "min_param_-20pct": fmt(res[0.8]), "min_param_+20pct": fmt(res[1.2]),
                             "amplitude_min": fmt(res[1.2] - res[0.8]) if ok else AUS,
                             "amplitude_pct_da_base": fmt(100 * abs(res[1.2] - res[0.8]) / base) if ok else AUS})
    return rows


# 7. informação incompleta (condições 1-4) ------------------------------------
def default_banheiros(Q):
    return 1 if Q <= 2 else 2  # HIPÓTESE do laboratório para a Condição 3


def porte_verdadeiro(c):
    a = CFG["conversao_quartos_m2"]["historica_v3"][str(min(4, c["Q"]))]
    r = c["m"] / a
    return "compacto" if r < 0.85 else ("amplo" if r > 1.25 else "tipico")


def info_incompleta():
    rows = []
    conv = CFG["conversao_quartos_m2"]
    for mo in MODELOS:
        for c in CENS:
            if c["Q"] > 4:
                continue
            verdade = D.estimar(mo, c)["minutos"]
            q = str(min(4, c["Q"]))
            cenarios = []
            # C1
            cenarios.append(("C1 metragem e configuração", dict(c), None))
            # C2: sem metragem
            for nome, tab in (("C2a sem m: conversão histórica", "historica_v3"), ("C2b sem m: conversão Gemini", "gemini_02")):
                c2 = dict(c)
                if q in conv[tab]:
                    c2["m"] = float(conv[tab][q])
                else:
                    c2["m"] = None
                cenarios.append((nome, c2, None))
            c2 = dict(c)
            c2["m"] = None
            cenarios.append(("C2c sem m: faixa 0,7–1,4 × área típica", c2, ("faixa_m", float(conv["historica_v3"][q]))))
            # C3: m conhecida, sanitários desconhecidos
            c3 = dict(c)
            c3["B"], c3["L"] = default_banheiros(c["Q"]), 0
            cenarios.append(("C3a m conhecida, sanitários por regra padrão [H]", c3, None))
            cenarios.append(("C3b m conhecida, sanitários em faixa", dict(c), ("faixa_b", None)))
            # C4: descrição informal (quartos + porte)
            c4 = dict(c)
            porte = porte_verdadeiro(c)
            fator = {"compacto": 0.85, "tipico": 1.0, "amplo": 1.25}[porte]
            c4["m"] = float(conv["historica_v3"][q]) * fator
            c4["B"], c4["L"] = default_banheiros(c["Q"]), 0
            c4["porte"] = porte
            cenarios.append((f"C4 informal: quartos + porte ({porte}), sanitários padrão", c4, None))
            for nome, cx, faixa in cenarios:
                lo = hi = None
                if faixa and faixa[0] == "faixa_m":
                    vals = [D.estimar(mo, dict(cx, m=faixa[1] * f))["minutos"] for f in (0.7, 1.4)]
                    if mo.get("usa_area") is False:
                        vals = [D.estimar(mo, dict(c, m=None))["minutos"]] * 2
                    lo, hi = (min(vals), max(vals)) if None not in vals else (None, None)
                    est = None if lo is None else (lo + hi) / 2
                elif faixa and faixa[0] == "faixa_b":
                    vals = []
                    for B in range(1, max(1, c["Q"]) + 2):
                        for L in (0, 1):
                            vals.append(D.estimar(mo, dict(cx, B=B, L=L))["minutos"])
                    lo, hi = (min(vals), max(vals)) if None not in vals else (None, None)
                    est = None if lo is None else (lo + hi) / 2
                else:
                    if mo.get("usa_area") is False:
                        cx = dict(cx)
                        cx["m"] = None
                    est = D.estimar(mo, cx)["minutos"]
                ok = est is not None and verdade is not None
                rows.append({"modelo": mo["id"], "cenario": c["id"], "condicao_informacao": nome,
                             "estimativa_min": fmt(est), "faixa_inferior_min": fmt(lo), "faixa_superior_min": fmt(hi),
                             "referencia_C1_min": fmt(verdade),
                             "diferenca_vs_C1_min": fmt(est - verdade) if ok else AUS,
                             "muda_bloco30_vs_C1": ("sim" if D.bloco30(est, piso(mo)) != D.bloco30(verdade, piso(mo)) else "nao") if ok else AUS,
                             "muda_encaminhamento_vs_C1": ("sim" if D.encaminhamento_historico(est) != D.encaminhamento_historico(verdade) else "nao") if ok else AUS,
                             "faixa_cruza_8h": AUS if lo is None else ("sim" if lo <= 480 < hi else "nao")})
    return rows


def resumo_info(info):
    out = []
    conds = sorted({r["condicao_informacao"].split(":")[0].split(" (")[0] for r in info})
    for mo in MODELOS:
        for cond in conds:
            sel = [r for r in info if r["modelo"] == mo["id"] and r["condicao_informacao"].startswith(cond)]
            difs = [abs(float(r["diferenca_vs_C1_min"])) for r in sel if r["diferenca_vs_C1_min"] != AUS]
            out.append({"modelo": mo["id"], "condicao": cond, "n": len(sel), "n_calculaveis": len(difs),
                        "erro_abs_medio_vs_C1_min": fmt(statistics.mean(difs)) if difs else AUS,
                        "erro_abs_max_vs_C1_min": fmt(max(difs)) if difs else AUS,
                        "pct_muda_bloco30": fmt(100 * sum(1 for r in sel if r["muda_bloco30_vs_C1"] == "sim") / len(difs)) if difs else AUS,
                        "n_muda_encaminhamento": sum(1 for r in sel if r["muda_encaminhamento_vs_C1"] == "sim")})
    return out


# 8. mercado ---------------------------------------------------------------------
MARIA_BRASILEIRA = {"P01": (240, 1), "P02": (240, 1), "P03": (360, 1), "P04": (480, 1), "P05": (480, 1), "P06": (480, 2), "P07": (480, 2)}
CASO002 = {"P03": 240}


def mercado(res):
    rows = []
    refs = {r["id"]: r for r in CFG["referencias_mercado"]}
    for c in ORIG:
        don = D.mercado(refs["MKT-DONAMAID"], c)
        con = D.mercado(refs["MKT-CONTRATALY"], c)
        mb, mbn = MARIA_BRASILEIRA[c["id"]]
        for mo in MODELOS:
            v = D.estimar(mo, c)["minutos"]
            rows.append({"cenario": c["id"], "modelo": mo["id"], "modelo_min": fmt(v),
                         "donamaid_minutos_exibidos": fmt(float(don)), "contrataly_bloco_min": fmt(float(con)),
                         "maria_brasileira_catalogo_min_x_prof": f"{mb}x{mbn}",
                         "caso002_observado_relato_min": CASO002.get(c["id"], AUS),
                         "razao_modelo_donamaid": fmt(v / don, 2) if v else AUS,
                         "razao_modelo_contrataly": fmt(v / con, 2) if v else AUS,
                         "natureza_referencias": "Donamaid/Contrataly = sugestão de simulador; Maria Brasileira = catálogo; Caso 002 = relato único em BH (usado na calibração de vários modelos: não é teste independente)"})
    return rows


# 9. extras -----------------------------------------------------------------------
def extras():
    rows = []
    ex = CFG["extras_min"]
    combos = [(k, {k: v["historico"]}) for k, v in ex.items()]
    combos += [("geladeira+janelas+armarios", {"geladeira": 30, "janelas": 30, "armarios": 45}),
               ("todos_sem_passadoria", {k: ex[k]["historico"] for k in ("geladeira", "fogao_forno", "armarios", "janelas", "varanda")}),
               ("geladeira+passadoria_pequena", {"geladeira": 30, "passadoria_pequena": 90})]
    for mo in MODELOS:
        for c in [x for x in CENS if x["id"] in ("P03", "P05", "P06")]:
            base = D.estimar(mo, c)["minutos"]
            for nome, d in combos:
                add = sum(d.values())
                v = None if base is None else base + add
                rows.append({"modelo": mo["id"], "cenario": c["id"], "extras": nome, "minutos_extras": add,
                             "base_min": fmt(base), "total_min": fmt(v),
                             "horas_bloco30_base": fmt(h(D.bloco30(base, piso(mo))), 1),
                             "horas_bloco30_total": fmt(h(D.bloco30(v, piso(mo))), 1),
                             "delta_bloco30_h": fmt(h(D.bloco30(v, piso(mo)) - D.bloco30(base, piso(mo))), 1) if base else AUS,
                             "cruza_8h": AUS if base is None else ("sim" if base <= 480 < v else "nao")})
    return rows


# 10. sobreposição / dupla contagem (sinalização automática) ------------------------
def sobreposicao():
    rows = []
    for mo in MODELOS:
        p = mo["params"]
        coef = p.get("m") or (p.get("coef", {}).get("convencional") if isinstance(p.get("coef"), dict) else None)
        if mo["tipo"] in ("area_faixas",):
            coef = p["faixas"][0][1]
        tem_area = mo.get("usa_area") not in (False,)
        tem_banho = any(k in p for k in ("B", "B_extra", "banho_extra"))
        tem_quarto = "Q" in p or mo["tipo"] in ("v0", "blocos_quartos")
        flags = []
        if tem_area and tem_banho and coef and coef >= 3:
            flags.append("coeficiente de área alto (≥3 min/m²) somado a termo de banheiro: provável dupla contagem da área sanitária")
        if mo["tipo"] in ("v3", "v0") or (mo["tipo"] == "linear" and "banho_extra" in p):
            flags.append("lavabo contado como banheiro completo (+45)")
        if mo["tipo"] == "v0" and tem_area:
            flags.append("quartos e área somados sem área de referência contínua (degraus de 1h)")
        if "frequencia" in mo and "condicao" in mo:
            flags.append("frequência e condição como multiplicadores independentes: risco de duplicar o mesmo benefício")
        if mo["id"].startswith("GEM02-G"):
            flags.append("K_estado mistura frequência e condição num só fator (evita a duplicação, mas confunde as causas)")
        if mo.get("modalidade", {}).get("tipo") == "multiplicador":
            flags.append("modalidade como multiplicador global: extras incluídos na pesada não devem somar de novo")
        rows.append({"modelo": mo["id"], "usa_area": str(mo.get("usa_area")), "termo_quartos": "sim" if tem_quarto else "nao",
                     "termo_banheiros": "sim" if tem_banho else "nao",
                     "sinais": " | ".join(flags) or "nenhum sinal automático"})
    return rows


def md_tabela(rows, cols, titulo):
    s = [f"### {titulo}", "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        s.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    return "\n".join(s) + "\n"


if __name__ == "__main__":
    res = resultados()
    n = {}
    n["resultados_modelos.csv"] = grava("resultados_modelos.csv", res)
    fr = fronteira(res)
    n["fronteira_8h.csv"] = grava("fronteira_8h.csv", fr)
    n["sensibilidade_marginal.csv"] = grava("sensibilidade_marginal.csv", sensibilidade())
    n["continuidade.csv"] = grava("continuidade.csv", continuidade())
    n["erro_informacao.csv"] = grava("erro_informacao.csv", erro_informacao())
    n["elasticidade_parametros.csv"] = grava("elasticidade_parametros.csv", elasticidade())
    info = info_incompleta()
    n["informacao_incompleta.csv"] = grava("informacao_incompleta.csv", info)
    ri = resumo_info(info)
    n["informacao_incompleta_resumo.csv"] = grava("informacao_incompleta_resumo.csv", ri)
    n["comparacao_mercado.csv"] = grava("comparacao_mercado.csv", mercado(res))
    n["extras.csv"] = grava("extras.csv", extras())
    n["sobreposicao.csv"] = grava("sobreposicao.csv", sobreposicao())
    # matriz em markdown: convencional, 7 originais, horas brutas
    linhas = []
    for mo in MODELOS:
        d = {"modelo": mo["id"]}
        for c in ORIG:
            r = next(x for x in res if x["modelo"] == mo["id"] and x["cenario"] == c["id"] and x["modalidade"] == "convencional")
            d[c["id"]] = r["horas_brutas"]
        linhas.append(d)
    with open(os.path.join(SAIDA, "MATRIZ-ORIGINAIS-CONVENCIONAL.md"), "w", encoding="utf-8") as fh:
        fh.write("# Matriz — 7 perfis originais, convencional, horas-profissional brutas (sem arredondamento)\n\n")
        fh.write("Gerado por lab/executar.py. AUSENTE = não definido/fora do domínio.\n\n")
        fh.write(md_tabela(linhas, ["modelo"] + [c["id"] for c in ORIG], "Horas brutas"))
    for k, v in n.items():
        print(k, v)
