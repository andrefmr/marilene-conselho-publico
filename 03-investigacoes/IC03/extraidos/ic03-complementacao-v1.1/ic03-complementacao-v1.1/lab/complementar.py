"""IC03 — complementação final (configuração IC03-v1.1).
Uso: python3 -I lab/complementar.py <raiz_do_laboratorio> <pasta_saida>
Gera as saídas da complementação (harmonização, metragem, cinco fronteiras, duas profissionais,
combinações diárias, base para a IC04, auditoria dos candidatos). Determinístico, sem rede.
Nenhum resultado aqui é medição real. Tudo marcado H-LAB é hipótese do laboratório, não do autor.
"""
import csv
import json
import os
import statistics
import sys

RAIZ = os.path.abspath(sys.argv[1])
SAIDA = os.path.abspath(sys.argv[2])
sys.path.insert(0, os.path.join(RAIZ, "lab"))
import dimlab as D  # noqa: E402

CFG = D.carregar_config(os.path.join(RAIZ, "config", "modelos-v1.1.json"))
CFG10 = D.carregar_config(os.path.join(RAIZ, "config", "modelos-v1.json"))
TODOS = {m["id"]: m for m in CFG["modelos"]}
ATIVOS = [m for m in CFG["modelos"] if m["status"] in ("candidato", "controle")]
CANDS = [m for m in ATIVOS if m["status"] == "candidato"]
MODS = ("convencional", "pesada", "pre_mudanca")
FREQS = ("avulsa", "recorrente")  # avulsa = avulsa / primeira visita
FRONTEIRAS = (480, 510, 540, 570, 600)
AUS = "AUSENTE"
CAMADA = {"CLA02-D": "U-CLA02", "CLA02-E": "U-CLA02", "GPT02-E": "U-GPT02",
          "INS02-D": "U-INS02", "INS02-E": "U-INS02", "INS02-F": "U-INS02"}
CAMADAS = {c["id"]: c for c in CFG["camadas_incerteza"]}
os.makedirs(SAIDA, exist_ok=True)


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


def f1(x, nd=1):
    if x is None:
        return AUS
    return f"{x:.{nd}f}" if isinstance(x, float) else str(x)


def grava(nome, rows):
    caminho = os.path.join(SAIDA, nome)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{nome} {len(rows)}")


def piso(mo):
    return mo.get("piso_min", CFG["arredondamento_padrao"]["piso_min"])


def classe(x, L):
    """Classificação ANALÍTICA para a fronteira L (não é regra operacional)."""
    if x is None:
        return AUS
    if x <= L + 1e-9:  # tolerância numérica (v1.1), igual à usada em bloco30
        return "individual"
    if x <= 2 * L + 1e-9:
        return "requer_divisao"
    return "acima_de_2L"


def faixa_estado(mo, mi, md, L, sem_area=False):
    """Faixa própria do autor em três estados em relação à fronteira L (v1.1, após pareceres)."""
    cam = CAMADAS.get(CAMADA.get(mo["id"], ""))
    if cam is None or mi is None:
        return AUS
    lo, hi = D.faixa_incerteza(cam, mi, sem_area=sem_area, modalidade=md)
    if hi <= L + 1e-9:
        return "inteiramente_abaixo"
    if lo > L + 1e-9:
        return "inteiramente_acima"
    return "cruza"


def est(mo, c, md="convencional", freq="avulsa", **kw):
    r = D.estimar(mo, c, md, frequencia=freq, validar=True, **kw)
    return r


def base_original(mo):
    return mo.get("base_frequencia") or "avulsa"


# 1. matriz consolidada ------------------------------------------------------
def matriz():
    rows = []
    for mo in ATIVOS:
        for c in CENS:
            for md in MODS:
                for fq in FREQS:
                    r = est(mo, c, md, fq)
                    mi = r["minutos"]
                    b30 = D.bloco30(mi, piso(mo))
                    h60 = D.hora_inteira(mi, piso(mo))
                    lin = {"modelo": mo["id"], "status_modelo": mo["status"], "cenario": c["id"], "grupo": c["grupo"],
                           "m2": c["m"], "Q": c["Q"], "B": c["B"], "L": c["L"], "salas": c["salas"],
                           "cozinhas": c["cozinhas"], "areas_servico": c["areas_servico"], "pavimentos": c["pavimentos"],
                           "modalidade": md, "frequencia": fq,
                           "base_frequencia_do_autor": mo.get("base_frequencia_texto", ""),
                           "status_calculo": r["status"], "minutos_brutos": f1(mi), "minutos_bloco30": f1(b30, 0),
                           "minutos_hora_inteira": f1(h60, 0),
                           "horas_brutas": f1(None if mi is None else mi / 60, 2)}
                    for L in FRONTEIRAS:
                        lin[f"classe_{L}_bruto"] = classe(mi, L)
                        lin[f"classe_{L}_bloco30"] = classe(b30, L)
                        lin[f"classe_{L}_hora_inteira"] = classe(h60, L)
                    for L in FRONTEIRAS:
                        lin[f"faixa_autor_{L}"] = faixa_estado(mo, mi, md, L)
                    lin["sinalizacoes"] = " | ".join(r.get("flags", []) + ([r["nota"]] if r["nota"] else []) +
                                                     (["escada/pavimentos não modelados"] if c["pavimentos"] > 1 else []))
                    rows.append(lin)
    grava("matriz_consolidada_v1.1.csv", rows)
    return rows


# 2. harmonização ------------------------------------------------------------
def harmonizacao():
    rows = []
    for mo in ATIVOS:
        bo = base_original(mo)
        for c in CENS:
            orig = est(mo, c, "convencional", bo)["minutos"]
            av = est(mo, c, "convencional", "avulsa")["minutos"]
            rec = est(mo, c, "convencional", "recorrente")["minutos"]
            rows.append({"modelo": mo["id"], "cenario": c["id"], "base_original": bo,
                         "regra_frequencia": mo.get("frequencia_regra", ""),
                         "minutos_na_base_original": f1(orig), "minutos_harmonizado_avulsa": f1(av),
                         "minutos_harmonizado_recorrente": f1(rec),
                         "diferenca_avulsa_menos_original": f1(None if None in (orig, av) else av - orig),
                         "origem_do_coeficiente": mo.get("base_frequencia_texto", "")})
    grava("harmonizacao_original_vs_harmonizado.csv", rows)

    # regras por modelo × condição (documental, gerado da configuração)
    reg = []
    for mo in ATIVOS:
        mod = mo.get("modalidade", {})
        cond = mo.get("condicao") or {}
        reg.append({"modelo": mo["id"],
                    "base_original": base_original(mo),
                    "frequencia": mo.get("base_frequencia_texto", ""),
                    "convencional": "base",
                    "pesada": ({"interno": "coeficiente próprio", "multiplicador": f"×{mod.get('pesada')}",
                                "componentes": "multiplicador por componente", "indefinido": AUS}
                               .get(mod.get("tipo"), AUS)),
                    "pre_mudanca": AUS if mod.get("tipo") == "indefinido" or mod.get("pre_mudanca") == "indefinido" else
                    ({"interno": "coeficiente próprio", "multiplicador": f"×{mod.get('pre_mudanca')}",
                      "componentes": "multiplicador por componente (imóvel vazio)"}.get(mod.get("tipo"), AUS)),
                    "condicao": (" / ".join(f"{k} {v}" for k, v in cond.items() if k != "aplica_em") +
                                 (f" (aplica em {cond['aplica_em']})" if cond else "")) or AUS,
                    "extras": "somados antes do arredondamento; tempos históricos ou faixas do conselho"})
    grava("regras_condicao_por_modelo.csv", reg)


# 3. sobreposições -----------------------------------------------------------
INCLUIDOS_NA_PESADA = {"CLA02-D": {"geladeira", "armarios", "janelas"}, "CLA02-E": {"geladeira", "armarios", "janelas"}}


def sobreposicoes():
    rows = []
    combos = [("pesada", "recorrente", "normal", ("geladeira",)), ("pesada", "avulsa", "normal", ("armarios", "janelas")),
              ("convencional", "avulsa", "acumulada", ()), ("convencional", "recorrente", "acumulada", ()),
              ("pre_mudanca", "avulsa", "normal", ("armarios",)), ("convencional", "avulsa", "normal", ("varanda",))]
    for mo in ATIVOS:
        for md, fq, cd, ex in combos:
            avisos = []
            if mo["id"] in ("CLA02-D", "CLA02-E"):
                if fq == "avulsa":
                    avisos.append("×1,2 do Claude cobre avulsa, primeira visita e >30 dias sem faxina: frequência e condição no mesmo fator")
                if md != "convencional":
                    dup = INCLUIDOS_NA_PESADA[mo["id"]] & set(ex)
                    if dup:
                        avisos.append(f"{', '.join(sorted(dup))} já incluído(s) na pesada pelo autor: não somar como extra")
                if cd != "normal":
                    avisos.append("o autor não define fator de condição separado: condição está no ×1,2")
            if mo["id"] == "GPT02-E":
                if cd != "normal" and fq == "recorrente":
                    avisos.append("o autor alerta: não aplicar desconto de frequência e de condição ao mesmo tempo (aqui só condição é aplicada)")
                if md != "convencional":
                    avisos.append("multiplicadores por componente: extras de interiores devem ser dimensionados à parte (autor)")
            if mo["id"].startswith("INS02"):
                if md != "convencional":
                    avisos.append("o autor não define multiplicador de pesada/pré-mudança: ajustar módulos por escopo; resultado AUSENTE")
                if cd != "normal" and md != "convencional":
                    avisos.append("autor: ajuste de condição OU aprofundamento da tarefa, nunca os dois")
                if cd == "acumulada":
                    avisos.append("s = 1,25 só sobre a parte variável (W+U), não sobre os 15 min fixos")
            if mo["id"] == "HIST-V3":
                avisos.append("área (5 min/m²) somada a +45 por banheiro extra: possível dupla contagem da área sanitária")
                if "varanda" in ex:
                    avisos.append("varanda dentro do m² já entra na área")
            if "varanda" in ex and mo["id"] in ("CLA02-E", "GPT02-E", "INS02-E", "INS02-F"):
                avisos.append("varanda pequena já está na metragem informada (Claude/Instinct): somar só se for lavada ou estiver fora do m²")
            rows.append({"modelo": mo["id"], "modalidade": md, "frequencia": fq, "condicao": cd,
                         "extras": "+".join(ex) or "nenhum", "avisos": " | ".join(avisos) or "nenhum aviso"})
    grava("sobreposicoes_condicoes.csv", rows)


# 4. metragem conhecida / desconhecida --------------------------------------
CONV_HIST = CFG["conversao_quartos_m2"]["historica_v3"]


def metragem():
    rows = []
    modelos = ["INS02-D", "INS02-E", "INS02-F", "CLA02-E", "GPT02-E", "CLA02-D"]
    for c in CENS:
        q = str(min(4, max(0, c["Q"])))
        conv = float(CONV_HIST[q])
        R_ins = 45 + 20 * (max(1, c["Q"]) - 1)
        estados = [("declarada", c["m"], "informação declarada (cenário)"),
                   ("aproximada_-30%", c["m"] * 0.7, "H-LAB: cliente aproxima para baixo"),
                   ("aproximada_-15%", c["m"] * 0.85, "H-LAB"), ("aproximada_+15%", c["m"] * 1.15, "H-LAB"),
                   ("aproximada_+30%", c["m"] * 1.3, "H-LAB"),
                   ("ausente", None, "sem metragem: regra do autor quando existe; senão AUSENTE"),
                   ("estimativa_interna_conversao_historica", conv,
                    "estimativa interna, não declarada (Claude §7 propõe esta conversão)"),
                   ("porte_compacto", None, "H-LAB: porte informado"), ("porte_tipico", None, "H-LAB"),
                   ("porte_amplo", None, "H-LAB")]
        for mid in modelos:
            mo = TODOS[mid]
            ref = est(mo, c)["minutos"]
            for nome, m, nota in estados:
                cc = dict(c)
                if nome.startswith("porte_"):
                    k = {"porte_compacto": 0.8, "porte_tipico": 1.0, "porte_amplo": 1.3}[nome]
                    base = R_ins if mid.startswith("INS02") else conv
                    m = base * k
                    nota = f"H-LAB: m interno = {k} × {'R do Instinct' if mid.startswith('INS02') else 'conversão histórica'}"
                cc["m"] = m
                r = est(mo, cc)
                mi = r["minutos"]
                regra = ""
                if nome == "ausente":
                    regra = ("regra do autor: m = R" if mo.get("sem_area_regra") == "m_igual_R" else
                             ("não usa área" if mo.get("usa_area") is False else "sem regra do autor para área ausente"))
                lin = {"cenario": c["id"], "modelo": mid, "estado_metragem": nome,
                       "m_usada": f1(m), "natureza": nota + (f"; {regra}" if regra else ""),
                       "minutos_com_declarada": f1(ref), "minutos_neste_estado": f1(mi),
                       "diferenca_min": f1(None if None in (mi, ref) else mi - ref),
                       "bloco30_declarada": f1(D.bloco30(ref), 0), "bloco30_neste_estado": f1(D.bloco30(mi), 0),
                       "muda_bloco30": AUS if None in (mi, ref) else ("sim" if D.bloco30(mi) != D.bloco30(ref) else "nao")}
                for L in FRONTEIRAS:
                    lin[f"muda_classe_{L}"] = AUS if None in (mi, ref) else ("sim" if classe(mi, L) != classe(ref, L) else "nao")
                rows.append(lin)
    grava("metragem_estados.csv", rows)
    # resumo
    res = []
    for mid in modelos:
        for nome in sorted({r["estado_metragem"] for r in rows}):
            sel = [r for r in rows if r["modelo"] == mid and r["estado_metragem"] == nome]
            ok = [r for r in sel if r["diferenca_min"] != AUS]
            d = [abs(float(r["diferenca_min"])) for r in ok]
            lin = {"modelo": mid, "estado_metragem": nome, "n": len(sel), "n_calculaveis": len(ok),
                   "dif_abs_media_min": f1(statistics.mean(d)) if d else AUS,
                   "dif_abs_max_min": f1(max(d)) if d else AUS,
                   "n_muda_bloco30": sum(1 for r in ok if r["muda_bloco30"] == "sim")}
            for L in FRONTEIRAS:
                lin[f"n_muda_classe_{L}"] = sum(1 for r in ok if r[f"muda_classe_{L}"] == "sim")
            res.append(lin)
    grava("metragem_resumo.csv", res)
    # contribuição incremental da área sobre a mesma base de ambientes (Instinct E/F − D)
    inc = []
    for c in CENS:
        d0 = est(TODOS["INS02-D"], c)["minutos"]
        for mid in ("INS02-E", "INS02-F"):
            e = est(TODOS[mid], c)["minutos"]
            inc.append({"cenario": c["id"], "m2": c["m"], "Q": c["Q"], "R_instinct": 45 + 20 * (max(1, c["Q"]) - 1),
                        "modelo": mid, "minutos_INS02-D": f1(d0), "minutos_modelo": f1(e),
                        "contribuicao_da_area_min": f1(None if None in (d0, e) else e - d0),
                        "bloco30_D": f1(D.bloco30(d0), 0), "bloco30_modelo": f1(D.bloco30(e), 0),
                        "classe_480_D": classe(d0, 480), "classe_480_modelo": classe(e, 480),
                        "sinalizacoes": " | ".join(est(TODOS[mid], c).get("flags", []))})
    grava("metragem_contribuicao_instinct.csv", inc)


# 4b. ambientes fora da premissa (casas, kitnet sem área de serviço) ----------
def ambientes_fora_premissa():
    """Literal (fórmula do autor, sem atribuir minutos) × variante H-LAB que conta cada ambiente com o minuto do
    PRÓPRIO módulo do autor (comportamento da v1.0). Modelos sem módulos (E do Claude e do GPT) não têm variante."""
    rows = []
    for c in CENS:
        if (c["salas"], c["cozinhas"], c["areas_servico"]) == (1, 1, 1):
            continue
        for mo in ATIVOS:
            lit = est(mo, c)
            var = None
            if mo["params"].get("modulos_regra"):
                m2 = json.loads(json.dumps(mo))
                m2["params"].pop("modulos_regra")
                var = est(m2, c)["minutos"]
            rows.append({"cenario": c["id"], "salas": c["salas"], "cozinhas": c["cozinhas"],
                         "areas_servico": c["areas_servico"], "modelo": mo["id"],
                         "minutos_literal_autor": f1(lit["minutos"]),
                         "minutos_variante_H-LAB_conta_ambientes": f1(var) if var is not None else "sem módulos no modelo",
                         "diferenca_min": f1(None if var is None or lit["minutos"] is None else var - lit["minutos"]),
                         "sinalizacoes": " | ".join(lit.get("flags", []))})
    grava("ambientes_fora_da_premissa.csv", rows)


# 5. fronteiras ---------------------------------------------------------------
def fronteiras(mat):
    rows = []
    for mo in ATIVOS:
        for md in MODS:
            for fq in FREQS:
                sel = [r for r in mat if r["modelo"] == mo["id"] and r["modalidade"] == md and r["frequencia"] == fq]
                ok = [r for r in sel if r["minutos_brutos"] != AUS]
                for L in FRONTEIRAS:
                    lin = {"modelo": mo["id"], "modalidade": md, "frequencia": fq, "fronteira_min": L,
                           "fronteira_h": f"{L/60:.1f}", "n_cenarios": len(sel), "n_calculaveis": len(ok)}
                    for tipo in ("bruto", "bloco30", "hora_inteira"):
                        cl = [r[f"classe_{L}_{tipo}"] for r in ok]
                        lin[f"individual_{tipo}"] = cl.count("individual")
                        lin[f"requer_divisao_{tipo}"] = cl.count("requer_divisao")
                        lin[f"acima_2L_{tipo}"] = cl.count("acima_de_2L")
                    lin["muda_por_arredondamento"] = sum(1 for r in ok if r[f"classe_{L}_bruto"] != r[f"classe_{L}_bloco30"])
                    lin["muda_por_hora_inteira"] = sum(1 for r in ok if r[f"classe_{L}_bruto"] != r[f"classe_{L}_hora_inteira"])
                    fx = [r[f"faixa_autor_{L}"] for r in ok]
                    lin["faixa_inteiramente_abaixo"] = fx.count("inteiramente_abaixo") if CAMADA.get(mo["id"]) else AUS
                    lin["faixa_cruza"] = fx.count("cruza") if CAMADA.get(mo["id"]) else AUS
                    lin["faixa_inteiramente_acima"] = fx.count("inteiramente_acima") if CAMADA.get(mo["id"]) else AUS
                    cam = CAMADAS.get(CAMADA.get(mo["id"], ""))
                    if cam:
                        cz = 0
                        for r in ok:
                            lo, hi = D.faixa_incerteza(cam, float(r["minutos_brutos"]), modalidade=md)
                            cz += 1 if lo <= L < hi else 0
                        lin["faixa_propria_cruza_L"] = cz
                        lin["camada"] = cam["id"]
                    else:
                        lin["faixa_propria_cruza_L"] = AUS
                        lin["camada"] = "nenhuma (controle)"
                    rows.append(lin)
    grava("fronteiras_resumo.csv", rows)
    # matriz larga legível: convencional avulsa, classe bloco30 por fronteira
    larga = []
    for c in CENS:
        lin = {"cenario": c["id"], "m2": c["m"], "config": f"{c['Q']}q{c['B']}b{c['L']}L"}
        for mo in ATIVOS:
            r = [x for x in mat if x["modelo"] == mo["id"] and x["cenario"] == c["id"] and x["modalidade"] == "convencional"
                 and x["frequencia"] == "avulsa"][0]
            lin[f"{mo['id']}_bloco30_h"] = AUS if r["minutos_bloco30"] == AUS else f"{int(r['minutos_bloco30'])/60:.1f}"
            lin[f"{mo['id']}_menor_fronteira_individual"] = next(
                (f"{L/60:.1f}h" for L in FRONTEIRAS if r[f"classe_{L}_bloco30"] == "individual"), ">10h" if r["minutos_bloco30"] != AUS else AUS)
        larga.append(lin)
    grava("fronteiras_matriz_convencional_avulsa.csv", larga)


# 6. duas profissionais e dois dias ------------------------------------------
SOBRECARGA = (0.0, 0.10, 0.25)   # H-LAB: coordenação, cômodos indivisíveis, deslocamento interno
VISITA_EXTRA = (15, 30)          # H-LAB; o Instinct define 15 min fixos por visita


def duas():
    rows = []
    for mo in ATIVOS:
        for c in CENS:
            for md in MODS:
                mi = est(mo, c, md, "avulsa")["minutos"]
                if mi is None:
                    continue
                for o in SOBRECARGA:
                    hp = mi * (1 + o)
                    dur = hp / 2
                    lin = {"modelo": mo["id"], "cenario": c["id"], "modalidade": md, "esforco_estimado_min": f1(mi),
                           "arranjo": "2_profissionais_mesmo_dia", "hipotese": f"sobrecarga {int(o*100)}% (H-LAB)",
                           "horas_profissional_total_min": f1(hp), "duracao_atendimento_min": f1(dur),
                           "trabalho_diario_individual_min": f1(dur)}
                    for L in FRONTEIRAS:
                        lin[f"cabe_{L}"] = "sim" if dur <= L else "nao"
                    rows.append(lin)
                for v in VISITA_EXTRA:
                    hp = mi + v
                    dia = hp / 2
                    lin = {"modelo": mo["id"], "cenario": c["id"], "modalidade": md, "esforco_estimado_min": f1(mi),
                           "arranjo": "1_profissional_2_dias", "hipotese": f"+{v} min por visita adicional (H-LAB)",
                           "horas_profissional_total_min": f1(hp), "duracao_atendimento_min": f1(dia) + " por dia",
                           "trabalho_diario_individual_min": f1(dia)}
                    for L in FRONTEIRAS:
                        lin[f"cabe_{L}"] = "sim" if dia <= L else "nao"
                    rows.append(lin)
    grava("duas_profissionais_e_dois_dias.csv", rows)


# 7. combinações diárias -----------------------------------------------------
PARES = ((240, 240), (240, 270), (270, 270), (240, 300), (300, 300))


def combinacoes():
    rows = []
    for a, b in PARES:
        for desl in (30, 60, 90):
            for pausa in (0, 30, 60):
                for traj in (0, 60, 120):
                    trab = a + b
                    comp = trab + desl + pausa + traj
                    lin = {"combinacao": f"{a/60:g}h + {b/60:g}h", "servico_1_min": a, "servico_2_min": b,
                           "deslocamento_entre_servicos_min": desl, "pausa_min": pausa,
                           "trajeto_casa_ida_volta_min": traj, "trabalho_diario_individual_min": trab,
                           "tempo_total_comprometido_min": comp, "hipoteses": "deslocamento, pausa e trajeto: H-LAB"}
                    for L in FRONTEIRAS:
                        lin[f"trabalho_<=_{L}"] = "sim" if trab <= L else "nao"
                        lin[f"comprometido_<=_{L}"] = "sim" if comp <= L else "nao"
                    rows.append(lin)
    grava("combinacoes_diarias.csv", rows)
    # encaixe das estimativas nos blocos de meio período (não é demanda)
    enc = []
    for mo in ATIVOS:
        b = [D.bloco30(est(mo, c)["minutos"], piso(mo)) for c in CENS]
        b = [x for x in b if x is not None]
        enc.append({"modelo": mo["id"], "n_cenarios_calculaveis": len(b),
                    "bloco30_<=_4h": sum(1 for x in b if x <= 240), "bloco30_<=_4h30": sum(1 for x in b if x <= 270),
                    "bloco30_<=_5h": sum(1 for x in b if x <= 300),
                    "aviso": "contagem sobre cenários sintéticos; não é proporção de pedidos"})
    grava("encaixe_meio_periodo.csv", enc)


# 8. auditoria dos candidatos ------------------------------------------------
def monotonicidade():
    rows = []
    for mo in ATIVOS:
        viol = {"Q": [], "B": [], "L": [], "m": []}
        for m in range(20, 301, 5):
            for Q in range(0, 6):
                for B in range(1, 5):
                    for L in range(0, 3):
                        base = {"m": float(m), "Q": Q, "B": B, "L": L}
                        t0 = est(mo, base)["minutos"]
                        if t0 is None:
                            continue
                        for k, delta in (("Q", 1), ("B", 1), ("L", 1), ("m", 5.0)):
                            c2 = dict(base)
                            c2[k] += delta
                            t1 = est(mo, c2)["minutos"]
                            if t1 is not None and t1 < t0 - 1e-9:
                                viol[k].append((base, round(t1 - t0, 1)))
        for k, v in viol.items():
            pior = min(v, key=lambda x: x[1]) if v else None
            rows.append({"modelo": mo["id"], "variavel_incrementada": k, "n_violacoes": len(v),
                         "pior_reducao_min": pior[1] if pior else 0,
                         "exemplo": "" if not pior else f"{pior[0]}"})
    grava("auditoria_monotonicidade.csv", rows)


def continuidade():
    rows = []
    for mo in ATIVOS:
        for Q, B, L in ((0, 1, 0), (1, 1, 0), (2, 1, 1), (3, 2, 0), (4, 3, 1)):
            prev, maior, onde, saltos = None, 0.0, None, []
            for dm in range(200, 3001):
                m = dm / 10
                t = est(mo, {"m": m, "Q": Q, "B": B, "L": L})["minutos"]
                if prev is not None and t is not None:
                    d = abs(t - prev)
                    if d > maior:
                        maior, onde = d, m
                    if d >= 5:
                        saltos.append(m)
                prev = t
            rows.append({"modelo": mo["id"], "config": f"{Q}q{B}b{L}L", "maior_variacao_por_0,1m2_min": f1(maior, 2),
                         "em_m2": onde, "n_saltos_>=5min": len(saltos), "m2_saltos": " ".join(map(str, saltos[:12])) or "nenhum"})
    grava("auditoria_continuidade.csv", rows)


def elasticidade():
    rows = []
    P05 = [c for c in CENS if c["id"] == "P05"][0]
    for mo in ATIVOS:
        base = est(mo, P05)["minutos"]
        p = mo["params"]
        alvos = []
        for k, v in p.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool) and v != 0:
                alvos.append((k, None))
            elif isinstance(v, dict) and k in ("modulos", "modulos_W", "coef"):
                for kk, vv in v.items():
                    if isinstance(vv, (int, float)):
                        alvos.append((k, kk))
        for k, kk in alvos:
            res = []
            for fator in (0.8, 1.2):
                m2 = json.loads(json.dumps(mo))
                if kk is None:
                    m2["params"][k] *= fator
                else:
                    m2["params"][k][kk] *= fator
                res.append(est(m2, P05)["minutos"])
            rows.append({"modelo": mo["id"], "parametro": k if kk is None else f"{k}.{kk}", "base_min_P05": f1(base),
                         "menos_20pct": f1(res[0]), "mais_20pct": f1(res[1]),
                         "amplitude_pct": f1(None if None in res else 100 * abs(res[1] - res[0]) / base)})
    grava("auditoria_elasticidade.csv", rows)


CASOS_INVALIDOS = [
    ("m negativa", {"m": -10.0, "Q": 2, "B": 1, "L": 0}), ("m zero", {"m": 0.0, "Q": 2, "B": 1, "L": 0}),
    ("quartos negativos", {"m": 60.0, "Q": -1, "B": 1, "L": 0}), ("quartos fracionários", {"m": 60.0, "Q": 1.5, "B": 1, "L": 0}),
    ("banheiro como texto", {"m": 60.0, "Q": 2, "B": "1", "L": 0}), ("lavabo ausente (None)", {"m": 60.0, "Q": 2, "B": 1, "L": None}),
    ("m não numérica (NaN)", {"m": float("nan"), "Q": 2, "B": 1, "L": 0}),
    ("sem banheiro (aviso)", {"m": 40.0, "Q": 1, "B": 0, "L": 1}), ("5 quartos (aviso)", {"m": 250.0, "Q": 5, "B": 3, "L": 1}),
    ("m implausível (aviso)", {"m": 25.0, "Q": 3, "B": 2, "L": 0}), ("m ausente", {"m": None, "Q": 2, "B": 1, "L": 1}),
]


def validacao():
    rows = []
    for nome, c in CASOS_INVALIDOS:
        for mo in ATIVOS:
            r = est(mo, c)
            rows.append({"caso": nome, "modelo": mo["id"], "status": r["status"], "minutos": f1(r["minutos"]),
                         "detalhe": r["nota"] or " | ".join(r.get("flags", []))})
    grava("auditoria_validacao_entradas.csv", rows)


def antes_depois():
    rows = []
    M10 = {m["id"]: m for m in CFG10["modelos"]}
    for mo in ATIVOS:
        for c in CENS:
            for md in MODS:
                for fq, rot in ((None, "base original do autor"), ("avulsa", "harmonizado avulsa")):
                    a = D.estimar(M10[mo["id"]], c, md)["minutos"] if fq is None else None
                    b = D.estimar(mo, c, md, frequencia=fq, validar=True)
                    if fq is None:
                        motivo = []
                        if a is not None and b["minutos"] is not None and abs(a - b["minutos"]) > 1e-9:
                            motivo = [f for f in b.get("flags", []) if f.startswith(("fora_da_premissa", "ambiente_adicional"))]
                        rows.append({"modelo": mo["id"], "cenario": c["id"], "modalidade": md, "comparacao": rot,
                                     "minutos_v1.0": f1(a), "minutos_v1.1": f1(b["minutos"]),
                                     "diferenca_min": f1(None if None in (a, b["minutos"]) else b["minutos"] - a),
                                     "motivo": " | ".join(motivo) if motivo else ("sem mudança" if a == b["minutos"] else "ver flags")})
                    else:
                        a0 = D.estimar(M10[mo["id"]], c, md)["minutos"]
                        rows.append({"modelo": mo["id"], "cenario": c["id"], "modalidade": md, "comparacao": rot,
                                     "minutos_v1.0": f1(a0), "minutos_v1.1": f1(b["minutos"]),
                                     "diferenca_min": f1(None if None in (a0, b["minutos"]) else b["minutos"] - a0),
                                     "motivo": "harmonização de frequência (coeficiente do autor)" if mo.get("frequencia_regra") == "multiplicador_autor" else "sem ajuste de frequência pelo autor"})
    grava("comparacao_v1.0_v1.1.csv", rows)


# 9. base para a IC04 --------------------------------------------------------
GRUPOS_PORTE = {"compacto": ["P01", "P02", "X05", "X11", "X12"],
                "medio": ["P03", "P04", "X01", "X02", "X03", "X04", "X06", "X08", "X15", "X16"],
                "grande": ["P05", "P06", "P07", "X07", "X09", "X10", "X13", "X14", "X19", "X20", "X21"],
                "casa_2_pavimentos": ["X17", "X18"]}
COMPOSICOES = {"H-MIX-A_compactos_predominantes": {"compacto": 0.50, "medio": 0.35, "grande": 0.13, "casa_2_pavimentos": 0.02},
               "H-MIX-B_equilibrada": {"compacto": 0.30, "medio": 0.40, "grande": 0.25, "casa_2_pavimentos": 0.05},
               "H-MIX-C_grandes_predominantes": {"compacto": 0.15, "medio": 0.35, "grande": 0.40, "casa_2_pavimentos": 0.10}}
FATORES_ERRO = (0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3)


def ic04():
    pasta = "ic04"
    # 9.1 cenários de esforço
    rows = []
    for c in CENS:
        for md in MODS:
            for fq in FREQS:
                vals = {}
                for mo in CANDS:
                    vals[mo["id"]] = est(mo, c, md, fq)["minutos"]
                ok = sorted(v for v in vals.values() if v is not None)
                v3 = est(TODOS["HIST-V3"], c, md, fq)["minutos"]
                lin = {"cenario": c["id"], "grupo_porte": next(g for g, ids in GRUPOS_PORTE.items() if c["id"] in ids),
                       "m2": c["m"], "config": f"{c['Q']}q{c['B']}b{c['L']}L", "modalidade": md, "frequencia": fq,
                       "n_candidatos_definidos": len(ok)}
                for mid, v in vals.items():
                    lin[f"{mid}_min"] = f1(v)
                lin["controle_HIST-V3_min"] = f1(v3)
                trio = (ok[0], statistics.median(ok), ok[-1]) if ok else (None, None, None)
                for nome, v in zip(("menor", "intermediario", "maior"), trio):
                    lin[f"esforco_{nome}_min"] = f1(v)
                    lin[f"esforco_{nome}_bloco30_min"] = f1(D.bloco30(v), 0)
                his = []
                for mo in CANDS:
                    v = vals[mo["id"]]
                    cam = CAMADAS.get(CAMADA[mo["id"]])
                    if v is not None and cam:
                        his.append(D.faixa_incerteza(cam, v, modalidade=md)[1])
                lin["limite_superior_faixas_dos_autores_min"] = f1(max(his)) if his else AUS
                for L in FRONTEIRAS:
                    lin[f"classe_{L}_menor/intermediario/maior"] = "/".join(classe(None if v is None else D.bloco30(v), L) for v in trio)
                lin["hipoteses_e_limitacoes"] = ("modalidade não definida por parte dos autores" if len(ok) < len(CANDS) else "") + \
                    ("; escada/pavimentos não modelados" if c["pavimentos"] > 1 else "") + \
                    ("; Claude: base recorrente convertida por ×1,2 do autor" if fq == "avulsa" else "")
                rows.append(lin)
    grava(f"{pasta}/cenarios_esforco.csv", rows)

    # 9.2 sensibilidade a sub e superdimensionamento (minutos, sem dinheiro)
    sens = []
    for mo in ATIVOS:
        for c in CENS:
            e = est(mo, c)["minutos"]
            if e is None:
                continue
            vend = D.bloco30(e, piso(mo))
            for f in FATORES_ERRO:
                real = e * f
                gap = real - vend
                lin = {"modelo": mo["id"], "cenario": c["id"], "esforco_estimado_min": f1(e), "bloco_vendido_min": vend,
                       "fator_real_sobre_estimado": f, "esforco_real_hipotetico_min": f1(real),
                       "minutos_alem_do_bloco": f1(max(0.0, gap)), "minutos_abaixo_do_bloco": f1(max(0.0, -gap)),
                       "consequencia_tipica": ("extensão, escopo incompleto ou sobrecarga" if gap > 0 else
                                               "término antecipado (D05: remuneração integral se escopo e qualidade cumpridos)" if gap < 0 else "exato")}
                for L in FRONTEIRAS:
                    lin[f"classe_{L}_muda"] = "sim" if classe(real, L) != classe(vend, L) else "nao"
                sens.append(lin)
    grava(f"{pasta}/sensibilidade_erro_dimensionamento.csv", sens)

    # 9.3 composições hipotéticas da demanda
    comp = []
    conv = [r for r in rows if r["modalidade"] == "convencional" and r["frequencia"] == "avulsa"]
    for nome, pesos in COMPOSICOES.items():
        for col in ["esforco_menor_min", "esforco_intermediario_min", "esforco_maior_min", "controle_HIST-V3_min"] + \
                   [f"{m['id']}_min" for m in CANDS]:
            media, frac = 0.0, {L: 0.0 for L in FRONTEIRAS}
            valido = True
            for g, w in pesos.items():
                vs = [float(r[col]) for r in conv if r["grupo_porte"] == g and r[col] != AUS]
                if not vs:
                    valido = False
                    break
                media += w * statistics.mean(vs)
                for L in FRONTEIRAS:
                    frac[L] += w * sum(1 for v in vs if D.bloco30(v) > L) / len(vs)
            lin = {"composicao_hipotetica": nome, "estimativa": col.replace("_min", ""),
                   "esforco_medio_ponderado_min": f1(media) if valido else AUS}
            for L in FRONTEIRAS:
                lin[f"fracao_ponderada_acima_{L}"] = f1(100 * frac[L]) + "%" if valido else AUS
            lin["aviso"] = "pesos hipotéticos (H-LAB); não é distribuição real nem probabilidade"
            comp.append(lin)
    grava(f"{pasta}/composicoes_demanda_resultado.csv", comp)
    with open(os.path.join(SAIDA, pasta, "composicoes_demanda_hipoteticas.json"), "w", encoding="utf-8") as fh:
        json.dump({"aviso": "HIPÓTESES DO LABORATÓRIO. Não são distribuições reais de demanda nem probabilidades.",
                   "grupos_de_porte": GRUPOS_PORTE, "composicoes": COMPOSICOES}, fh, ensure_ascii=False, indent=1)
    print(f"{pasta}/composicoes_demanda_hipoteticas.json")

    # 9.4 registro de premissas e dependências
    prem = [
        ("P-01", "esforço por modelo", "6 candidatos + V3 controle, parâmetros dos autores (v1.1)", "hipótese dos autores", "nenhuma medição real"),
        ("P-02", "frequência", "Claude ×1,2 avulsa; GPT/Instinct neutros; V3 valor único", "regra dos autores", "frequência real da demanda desconhecida"),
        ("P-03", "pesada e pré-mudança", "Claude ×1,75; GPT por componente; V3 coef. 7,5; Instinct AUSENTE", "regra dos autores", "nenhum multiplicador validado"),
        ("P-04", "fronteiras", "8h; 8h30; 9h; 9h30; 10h — analíticas", "deliberação D04", "nenhuma homologada; depende de validação jurídica"),
        ("P-05", "duas profissionais", "sobrecarga 0/10/25% sobre horas-profissional", "H-LAB", "sem dados de duração com equipe"),
        ("P-06", "dois dias", "+15 ou +30 min por visita adicional", "H-LAB (Instinct: 15 min fixos por visita)", "deslocamento real desconhecido"),
        ("P-07", "combinações diárias", "deslocamento 30/60/90; pausa 0/30/60; trajeto 0/60/120", "H-LAB", "dependem da região e da profissional"),
        ("P-08", "erro de dimensionamento", "real = estimado × 0,7…1,3", "H-LAB", "variabilidade real desconhecida"),
        ("P-09", "composição da demanda", "3 composições hipotéticas por porte", "H-LAB", "sem distribuição real de imóveis"),
        ("P-10", "faixas de incerteza", "camada própria de cada autor (U-CLA02, U-GPT02, U-INS02)", "hipótese dos autores", "não são intervalos estatísticos"),
        ("P-11", "arredondamento", "bloco de 30 min, piso 3h", "regra histórica", "decisão comercial, não de esforço"),
        ("P-12", "remuneração, preço, margem", "NÃO definidos", "fora do escopo (IC04)", "decisão do fundador"),
        ("P-13", "pesada × avulsa (Claude)", "1,75 sem ou com ×1,2 (fator 1,75 ou 2,1); faixa do autor 1,5–2,0", "questão aberta (pareceres)", "texto do autor não diz se a pesada parte da base recorrente"),
        ("P-14", "margem implícita do arredondamento", "≈ 11 a 16 min por serviço no bloco de 30 (≈ 25 a 33 min na hora inteira)", "resultado da matriz sintética", "separar da calibração do esforço"),
        ("P-15", "premissa de produto", "escopo integral × janela de tempo com prioridades", "decisão do fundador (não tomada)", "muda o que conta como subdimensionamento"),
        ("P-16", "pagamento no término antecipado", "remuneração integral com escopo e qualidade cumpridos (D05)", "deliberação D05", "condição para o dado de duração ser informativo"),
    ]
    grava(f"{pasta}/premissas_e_dependencias.csv",
          [{"id": a, "tema": b, "valor_ou_faixa": c, "natureza": d, "limitacao": e} for a, b, c, d, e in prem])

# 10. complementos após a leitura dos seis pareceres do Conselho -------------
CONTAGENS_CONSELHO = [  # cenários acima de cada fronteira (minutos brutos), como publicados nos pareceres (base v1.0)
    ("HIST-V3", "convencional", "avulsa", (17, 14, 13, 12, 11)),
    ("CLA02-D", "convencional", "recorrente", (0, 0, 0, 0, 0)),
    ("CLA02-E", "convencional", "recorrente", (3, 2, 2, 1, 1)),
    ("GPT02-E", "convencional", "avulsa", (3, 2, 1, 1, 0)),
    ("INS02-E", "convencional", "avulsa", (3, 1, 1, 1, 1)),
    ("INS02-F", "convencional", "avulsa", (1, 1, 1, 0, 0)),
    ("CLA02-D", "convencional", "avulsa", (1, 1, 1, 0, 0)),
    ("CLA02-E", "convencional", "avulsa", (6, 6, 5, 3, 3)),
    ("HIST-V3", "pesada", "avulsa", (23, 23, 21, 20, 20)),
    ("CLA02-D", "pesada", "recorrente", (16, 14, 10, 7, 6)),
    ("CLA02-E", "pesada", "recorrente", (19, 15, 13, 12, 10)),
    ("GPT02-E", "pesada", "avulsa", (10, 7, 6, 6, 6)),
    ("GPT02-E", "pre_mudanca", "avulsa", (8, 6, 6, 6, 4)),
]


def conferencia_conselho():
    M10 = {m["id"]: m for m in CFG10["modelos"]}
    rows = []
    for mid, md, fq, cons in CONTAGENS_CONSELHO:
        v10 = [D.estimar(M10[mid], c, md, frequencia=fq)["minutos"] for c in CENS]
        v11 = [est(TODOS[mid], c, md, fq)["minutos"] for c in CENS]
        for i, L in enumerate(FRONTEIRAS):
            n10 = sum(1 for x in v10 if x is not None and x > L + 1e-9)
            n11 = sum(1 for x in v11 if x is not None and x > L + 1e-9)
            mud = [c["id"] for c, a, b in zip(CENS, v10, v11)
                   if None not in (a, b) and (a > L + 1e-9) != (b > L + 1e-9)]
            rows.append({"modelo": mid, "modalidade": md, "frequencia": fq, "fronteira_min": L,
                         "conselho_v1.0": cons[i], "laboratorio_v1.0": n10, "laboratorio_v1.1": n11,
                         "conselho_confere_v1.0": "sim" if cons[i] == n10 else "nao",
                         "cenarios_que_mudam_v1.0_para_v1.1": " ".join(mud) or "nenhum",
                         "motivo": ("2ª sala/área de serviço não atribuída ao autor (v1.1)" if mud else "")})
    grava("conferencia_contagens_conselho.csv", rows)


def monotonicidade_sob_variacao():
    """Monotonicidade dos candidatos com cada parâmetro escalar a ±20% e numa combinação adversa (pareceres)."""
    rows = []
    grade = [{"m": float(m), "Q": Q, "B": B, "L": L} for m in range(20, 301, 10)
             for Q in range(0, 6) for B in range(1, 5) for L in range(0, 3)]

    def viol(mo):
        v = {"Q": [], "B": [], "L": [], "m": []}
        for base in grade:
            t0 = est(mo, base)["minutos"]
            if t0 is None:
                continue
            for k, delta in (("Q", 1), ("B", 1), ("L", 1), ("m", 10.0)):
                c2 = dict(base)
                c2[k] += delta
                t1 = est(mo, c2)["minutos"]
                if t1 is not None and t1 < t0 - 1e-9:
                    v[k].append((base, round(t1 - t0, 2)))
        return v

    def variantes(mo):
        p = mo["params"]
        for k, v in p.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool) and v != 0:
                for fator in (0.8, 1.2):
                    m2 = json.loads(json.dumps(mo))
                    m2["params"][k] = v * fator
                    yield f"{k}×{fator}", m2
        if mo["tipo"] == "residual_instinct":
            m2 = json.loads(json.dumps(mo))
            m2["params"]["slope"] *= 1.2
            m2["params"]["Rq"] *= 1.2
            m2["params"]["Q"] *= 0.8
            yield "combinacao_adversa(slope×1.2,Rq×1.2,Q×0.8)", m2

    for mo in CANDS:
        for rot, m2 in variantes(mo):
            v = viol(m2)
            for k, lst in v.items():
                pior = min(lst, key=lambda x: x[1]) if lst else None
                rows.append({"modelo": mo["id"], "variacao": rot, "variavel_incrementada": k, "n_violacoes": len(lst),
                             "pior_reducao_min": pior[1] if pior else 0, "exemplo": "" if not pior else f"{pior[0]}"})
    grava("auditoria_monotonicidade_sob_variacao.csv", rows)


def estudio_instinct():
    """Estúdio/kitnet (Q = 0): o autor não define R; o laboratório usa R de 1 quarto. Sensibilidade com R literal
    = 45 + 20·(0 − 1) = 25 m² (rotulada; não é regra do autor)."""
    rows = []
    for c in [x for x in CENS if x["Q"] == 0]:
        for mid in ("INS02-E", "INS02-F"):
            mo = TODOS[mid]
            lit = json.loads(json.dumps(mo))
            lit["params"]["R0"] = 25
            a = est(mo, c)["minutos"]
            b = est(lit, c)["minutos"]
            rows.append({"cenario": c["id"], "m2": c["m"], "modelo": mid, "R_convencao_lab": 45, "R_literal_formula": 25,
                         "minutos_convencao_lab": f1(a), "minutos_R_literal": f1(b),
                         "diferenca_min": f1(None if None in (a, b) else b - a),
                         "bloco30_convencao": f1(D.bloco30(a), 0), "bloco30_R_literal": f1(D.bloco30(b), 0),
                         "natureza": "sensibilidade H-LAB; o autor não definiu estúdio"})
    grava("sensibilidade_estudio_instinct.csv", rows)


def pesada_claude():
    """Pesada do Claude na faixa do próprio autor (1,5 / 1,75 / 2,0), com e sem o ×1,2 de avulsa por cima.
    O texto do autor não diz se a pesada parte da base recorrente; a composição 1,75 × 1,2 = 2,1 é uma questão aberta."""
    det, res = [], []
    for mid in ("CLA02-D", "CLA02-E"):
        mo = TODOS[mid]
        base = {c["id"]: est(mo, c, "convencional", "recorrente")["minutos"] for c in CENS}
        for f in (1.5, 1.75, 2.0):
            for comp, k in (("sem_x1.2_pesada_ja_cobre_condicao", 1.0), ("com_x1.2_avulsa_motor_atual", 1.2)):
                vals = []
                for c in CENS:
                    x = None if base[c["id"]] is None else base[c["id"]] * f * k
                    vals.append(x)
                    det.append({"modelo": mid, "cenario": c["id"], "multiplicador_pesada": f, "composicao": comp,
                                "fator_total": round(f * k, 3), "minutos_brutos": f1(x), "bloco30": f1(D.bloco30(x), 0)})
                lin = {"modelo": mid, "multiplicador_pesada": f, "composicao": comp, "fator_total": round(f * k, 3)}
                for L in FRONTEIRAS:
                    lin[f"acima_{L}"] = sum(1 for x in vals if x is not None and x > L + 1e-9)
                res.append(lin)
    grava("sensibilidade_pesada_claude.csv", det)
    grava("sensibilidade_pesada_claude_resumo.csv", res)


def margem_arredondamento(mat):
    rows = []
    for mo in ATIVOS:
        for md in MODS:
            for fq in FREQS:
                sel = [r for r in mat if r["modelo"] == mo["id"] and r["modalidade"] == md and r["frequencia"] == fq
                       and r["minutos_brutos"] != AUS]
                if not sel:
                    rows.append({"modelo": mo["id"], "modalidade": md, "frequencia": fq, "n_calculaveis": 0,
                                 "n_piso_3h_decide": AUS, "margem_media_bloco30_min_sem_piso": AUS,
                                 "margem_media_hora_inteira_min_sem_piso": AUS, "margem_max_bloco30_min": AUS})
                    continue
                pi = piso(mo)
                sp = [r for r in sel if float(r["minutos_brutos"]) >= pi]
                mb = [float(r["minutos_bloco30"]) - float(r["minutos_brutos"]) for r in sp]
                mh = [float(r["minutos_hora_inteira"]) - float(r["minutos_brutos"]) for r in sp]
                rows.append({"modelo": mo["id"], "modalidade": md, "frequencia": fq, "n_calculaveis": len(sel),
                             "n_piso_3h_decide": len(sel) - len(sp),
                             "margem_media_bloco30_min_sem_piso": f1(statistics.mean(mb)) if mb else AUS,
                             "margem_media_hora_inteira_min_sem_piso": f1(statistics.mean(mh)) if mh else AUS,
                             "margem_max_bloco30_min": f1(max(mb)) if mb else AUS})
    grava("margem_arredondamento.csv", rows)


if __name__ == "__main__":
    mat = matriz()
    harmonizacao()
    sobreposicoes()
    metragem()
    ambientes_fora_premissa()
    fronteiras(mat)
    duas()
    combinacoes()
    monotonicidade()
    continuidade()
    elasticidade()
    validacao()
    antes_depois()
    ic04()
    conferencia_conselho()
    monotonicidade_sob_variacao()
    estudio_instinct()
    pesada_claude()
    margem_arredondamento(mat)
