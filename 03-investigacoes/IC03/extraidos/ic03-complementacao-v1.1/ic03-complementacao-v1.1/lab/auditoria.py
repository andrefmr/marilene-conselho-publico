"""Auditoria matemática dos seis pareceres da IC02.
Compara os valores declarados por cada autor com o recálculo do laboratório.
Uso: python3 -I lab/auditoria.py <raiz> <pasta_saida>
Os valores declarados foram transcritos manualmente do arquivo de pareceres (SHA bacb6f3f…).
Formatos: 'min' = minutos brutos; 'hmm' = h:mm bruto; 'hdec' = horas decimais brutas;
'bloco' = horas já arredondadas pelo autor; 'faixa' = intervalo 'a–b' em horas.
"""
import csv
import os
import sys

RAIZ = os.path.abspath(sys.argv[1])
SAIDA = os.path.abspath(sys.argv[2])
sys.path.insert(0, os.path.join(RAIZ, "lab"))
import dimlab as D  # noqa: E402

CFG = D.carregar_config(os.path.join(RAIZ, "config", "modelos-v1.json"))
M = {m["id"]: m for m in CFG["modelos"]}
P = {"P01": (30, 1, 1, 0), "P02": (45, 1, 1, 0), "P03": (65, 2, 1, 1), "P04": (90, 3, 2, 0),
     "P05": (120, 3, 2, 1), "P06": (150, 3, 3, 1), "P07": (200, 4, 3, 1)}
IDS = list(P)


def cen(pid, **kw):
    m, q, b, l = P[pid]
    c = {"m": float(m), "Q": q, "B": b, "L": l}
    c.update(kw)
    return c


def est(mid, c, **kw):
    return D.estimar(M[mid], c, **kw)["minutos"]


def hmm(s):
    s = s.strip()
    if "h" in s:
        hh, mm = s.split("h")
        return int(hh) * 60 + (int(mm) if mm else 0)
    return None


DECL = [
    # autor, letra do autor, id no laboratório, formato, valores P01..P07
    ("Claude", "A", "HIST-V3", "min", [150, 225, 370, 495, 690, 885, 1135]),
    ("Claude", "B", "HIST-V0", "min", [240, 240, 345, 405, 510, 675, 855]),
    ("Claude", "C", "CLA02-C", "min", [96, 144, 223, 318, 429, 555, 715]),
    ("Claude", "D", "CLA02-D", "min", [190, 190, 235, 295, 310, 355, 385]),
    ("Claude", "E", "CLA02-E", "min", [166, 184, 238, 308, 359, 435, 510]),
    ("Claude", "F", "CLA02-F", "min", [108, 162, 231, 311, 382, 465, 545]),
    ("Claude", "G", "CLA02-G", "min", [180, 180, 255, 330, 375, 465, 555]),
    ("GPT Anônimo", "A", "HIST-V3", "hmm", ["2h30", "3h45", "6h10", "8h15", "11h30", "14h45", "18h55"]),
    ("GPT Anônimo", "B", "HIST-V0", "hmm", ["4h00", "4h00", "5h45", "6h45", "8h30", "11h15", "14h15"]),
    ("GPT Anônimo", "C", "GPT02-C", "hmm", ["2h34", "3h01", "3h37", "4h22", "5h16", "6h10", "7h40"]),
    ("GPT Anônimo", "D", "GPT02-D", "hmm", ["3h10", "3h10", "3h55", "4h50", "5h05", "5h45", "6h15"]),
    ("GPT Anônimo", "E", "GPT02-E", "hmm", ["2h53", "3h10", "4h02", "5h04", "5h52", "7h00", "8h10"]),
    ("GPT Anônimo", "F", "GPT02-F", "hmm", ["3h00", "3h10", "4h02", "4h57", "5h34", "6h30", "7h27"]),
    ("Gemini", "A", "HIST-V3", "bloco", [3.0, 4.0, 6.5, 8.5, 11.5, 15.0, 19.0]),
    ("Gemini", "B", "HIST-V0", "bloco", [4.0, 4.0, 6.0, 7.0, 8.5, 11.5, 14.5]),
    ("Gemini", "C", "GEM02-C", "bloco", [3.0, 3.0, 4.0, 5.5, 7.0, 8.5, 11.0]),
    ("Gemini", "D", "GEM02-D", "bloco", [3.0, 3.0, 4.0, 5.0, 5.0, 6.0, 6.5]),
    ("Gemini", "E", "GEM02-E", "bloco", [3.0, 3.5, 4.5, 6.0, 7.0, 8.5, 10.0]),
    ("Gemini", "F", "GEM02-F", "bloco", [3.0, 3.5, 4.5, 6.0, 6.5, 8.0, 9.0]),
    ("Gemini", "G (manut. 0,9×)", "GEM02-G", "bloco_recorrente", [3.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]),
    ("Grok", "A", "HIST-V3", "bloco", [3.0, 4.0, 6.5, 8.5, 10.5, 13.0, 17.0]),
    ("Grok", "B (aprox.)", "HIST-V0", "faixa", ["3–4", "4–4", "5–6", "6–8", "7–9", "8–10", "10–12"]),
    ("Grok", "C", "GRK02-C-R", "faixa", ["2.0–2.5", "2.5–3.5", "4.0–5.0", "5.5–6.5", "6.5–7.5", "7.5–9.0", "9.0–11"]),
    ("Grok", "D", "GRK02-D-R", "faixa", ["2.5–3.5", "2.5–3.5", "4.5–5.5", "5.5–7.0", "6.5–8.0", "7.5–9.0", "9.0–11"]),
    ("Grok", "E", "GRK02-E-R", "faixa", ["2.5–3.5", "3.0–3.5", "4.5–5.5", "5.5–6.5", "6.5–7.5", "7.5–8.5", "9.0–10.5"]),
    ("Grok", "F", "GRK02-F-R", "faixa", ["2.5–3.5", "3.0–3.5", "4.5–5.5", "5.5–6.5", "6.0–7.5", "7.0–8.5", "8.0–10"]),
    ("Perplexity", "A (V3)", "HIST-V3", "hdec", [2.5, 3.75, 6.2, 8.25, 11.5, 14.75, 18.9]),
    ("Perplexity", "B (4,0)", "PPX02-B", "hdec", [2.0, 3.0, 5.1, 6.75, 9.5, 12.25, 15.6]),
    ("Perplexity", "C (3,2)", "PPX02-C", "hdec", [1.6, 2.4, 4.2, 5.55, 7.9, 10.25, 12.9]),
    ("Perplexity", "V0", "HIST-V0", "hdec", [4.0, 4.0, 5.75, 6.75, 8.5, 11.25, 14.25]),
    ("Perplexity", "D", "PPX02-D", "hdec", [3.2, 3.2, 4.0, 4.9, 5.25, 6.0, 6.5]),
    ("Perplexity", "E", "PPX02-E", "hdec", [3.2, 3.2, 4.1, 4.9, 5.75, 7.0, 7.3]),
    ("Perplexity", "F", "PPX02-F", "hdec", [3.2, 3.2, 4.2, 4.9, 6.1, 7.75, 7.5]),
    ("Instinct", "A", "HIST-V3", "hmm", ["2h30", "3h45", "6h10", "8h15", "11h30", "14h45", "18h55"]),
    ("Instinct", "B", "HIST-V0", "hmm", ["4h", "4h", "5h45", "6h45", "8h30", "11h15", "14h15"]),
    ("Instinct", "C", "INS02-C", "hmm", ["2h", "2h45", "3h45", "5h", "6h30", "8h", "10h30"]),
    ("Instinct", "D", "INS02-D", "hmm", ["3h05", "3h05", "3h50", "4h35", "4h55", "5h35", "6h"]),
    ("Instinct", "E", "INS02-E", "hmm", ["2h47", "3h05", "3h50", "4h41", "5h37", "6h53", "7h54"]),
    ("Instinct", "F", "INS02-F", "hmm", ["2h47", "3h05", "3h50", "4h41", "5h34", "6h32", "7h15"]),
]


def matrizes():
    rows = []
    for autor, letra, mid, fmt_, vals in DECL:
        piso = M[mid].get("piso_min", 180)
        for pid, v in zip(IDS, vals):
            kw = {"frequencia": "recorrente"} if fmt_ == "bloco_recorrente" else {}
            calc = est(mid, cen(pid), **kw)
            if calc is None:
                rows.append({"autor": autor, "modelo_autor": letra, "id_laboratorio": mid, "perfil": pid,
                             "declarado": str(v), "recalculado": "AUSENTE (fora do domínio da reconstrução)",
                             "comparacao": "nao_comparavel", "diferenca_min": "AUSENTE", "resultado": "nao_comparavel"})
                continue
            if fmt_ == "min":
                dif = calc - v
                ok = abs(dif) <= 1
                rec = f"{calc:.1f} min"
            elif fmt_ == "hmm":
                dif = calc - hmm(v)
                ok = abs(dif) <= 1
                rec = f"{int(calc // 60)}h{int(round(calc % 60)):02d} ({calc:.1f} min)"
            elif fmt_ == "hdec":
                dif = calc - v * 60
                ok = abs(dif) <= 3  # autor arredonda a 0,05 h
                rec = f"{calc / 60:.3f} h"
            elif fmt_ in ("bloco", "bloco_recorrente"):
                b = D.bloco30(calc, piso) / 60
                dif = (b - v) * 60
                ok = abs(dif) < 1
                rec = f"bloco {b:.1f} h (bruto {calc / 60:.2f} h)"
            else:  # faixa
                a, b = (float(x) for x in v.replace("–", "-").split("-"))
                hcalc = calc / 60
                ok = a - 1e-9 <= hcalc <= b + 1e-9
                dif = 0 if ok else ((hcalc - b) * 60 if hcalc > b else (hcalc - a) * 60)
                rec = f"{hcalc:.2f} h"
            rows.append({"autor": autor, "modelo_autor": letra, "id_laboratorio": mid, "perfil": pid,
                         "declarado": str(v), "recalculado": rec,
                         "comparacao": fmt_, "diferenca_min": f"{dif:.1f}",
                         "resultado": "confere" if ok else "DIVERGE"})
    return rows


def faixas_internas_grok():
    """Verifica se as faixas da tabela do Grok são compatíveis com as faixas dos próprios parâmetros."""
    rows = []
    for pid in IDS:
        m, q, b, l = P[pid]
        dmin = 100 + 20 * q + 35 * b + 12 * l
        dmax = 165 + 30 * q + 50 * b + 20 * l
        cmin = 3.5 * m + 30 * max(0, b - 1) + 15 * l
        cmax = 4.0 * m + 40 * max(0, b - 1) + 20 * l
        rows.append({"perfil": pid, "D_min_pelos_parametros_h": f"{dmin / 60:.2f}", "D_max_pelos_parametros_h": f"{dmax / 60:.2f}",
                     "C_min_pelos_parametros_h": f"{cmin / 60:.2f}", "C_max_pelos_parametros_h": f"{cmax / 60:.2f}",
                     "obs": "C sem redução acima de 100 m² (regra não definida pelo autor)" if m > 100 else ""})
    return rows


def afirmacoes():
    A = []

    def add(autor, afirm, declarado, calculado, ok, obs=""):
        A.append({"autor": autor, "afirmacao": afirm, "declarado": declarado, "recalculado": calculado,
                  "resultado": "confere" if ok else "DIVERGE", "observacao": obs})

    p4 = cen("P04")
    # Claude: sensibilidade em 90 m²
    for nome, var, decl in (("+20 m²", {"m": 110.0}, [100, 60, 64, 0, 24, 40, 30]),
                            ("+1 banheiro", {"B": 3}, [45, 45, 30, 45, 40, 35, 30]),
                            ("+1 lavabo", {"L": 1}, [45, 45, 15, 15, 15, 15, 15]),
                            ("+1 quarto mesma área", {"Q": 4}, [0, 120, 0, 30, 15, 0, 60])):
        for mid, d in zip(["HIST-V3", "HIST-V0", "CLA02-C", "CLA02-D", "CLA02-E", "CLA02-F", "CLA02-G"], decl):
            calc = est(mid, dict(p4, **var)) - est(mid, p4)
            add("Claude", f"Sensibilidade 90 m², {nome}, {mid}", f"{d:+d}", f"{calc:+.1f}", abs(calc - d) <= 1)
    e65, e120 = est("CLA02-E", cen("P03")), est("CLA02-E", cen("P05"))
    for nome, f, d65, d120 in (("avulsa ×1,2", 1.2, 5.0, 7.5), ("pesada ×1,5", 1.5, 6.0, 9.0),
                               ("pesada ×1,75", 1.75, 7.0, 10.5), ("pesada ×2,0", 2.0, 8.0, 12.0)):
        c65, c120 = D.bloco30(e65 * f) / 60, D.bloco30(e120 * f) / 60
        add("Claude", f"Modelo E {nome}: 65 m² / 120 m² (bloco)", f"{d65} / {d120}", f"{c65} / {c120}", c65 == d65 and c120 == d120)
    add("Claude", "1q de 90 m²: D dá 3,5h", "3.5", f"{D.bloco30(est('CLA02-D', cen('P04', Q=1, B=1)))/60}",
        D.bloco30(est("CLA02-D", cen("P04", Q=1, B=1))) / 60 == 3.5)
    b1 = D.bloco30(est("HIST-V0", cen("P04", Q=4, B=1)), 240) / 60
    g1 = D.bloco30(est("CLA02-G", cen("P04", Q=4, B=1))) / 60
    g2 = D.bloco30(est("CLA02-G", cen("P04", Q=4, B=2))) / 60
    f1 = D.bloco30(est("CLA02-F", cen("P04", Q=4, B=1))) / 60
    f2 = D.bloco30(est("CLA02-F", cen("P04", Q=4, B=2))) / 60
    add("Claude", "4q em 90 m²: B 8h, G 6,5h, F 5,5h (banheiros não informados)", "8 / 6,5 / 5,5",
        f"com 1 banheiro: B {b1} / G {g1} / F {f1}; com 2: G {g2} / F {f2}",
        False, "B só confere com 1 banheiro; G e F só conferem com 2 banheiros: premissa inconsistente no mesmo exemplo")
    # GPT: pesada por componentes
    decl_p = ["4h08", "4h31", "5h42", "7h16", "8h23", "10h06", "11h42"]
    decl_pre = ["3h57", "4h22", "5h23", "6h47", "7h57", "9h39", "11h10"]
    for pid, dp, dq in zip(IDS, decl_p, decl_pre):
        cp, cq = est("GPT02-E", cen(pid), modalidade="pesada"), est("GPT02-E", cen(pid), modalidade="pre_mudanca")
        add("GPT Anônimo", f"Pesada por componentes {pid}", dp, f"{cp:.1f} min", abs(cp - hmm(dp)) <= 1)
        add("GPT Anônimo", f"Pré-mudança por componentes {pid}", dq, f"{cq:.1f} min", abs(cq - hmm(dq)) <= 1)
    g = est("GPT02-E", cen("P03"))
    for nome, calc, d in (("+20 m²", est("GPT02-E", cen("P03", m=85.0)) - g, 22), ("+50 m²", est("GPT02-E", cen("P03", m=115.0)) - g, 55),
                          ("condição leve −10%", est("GPT02-E", cen("P03"), condicao="leve"), hmm("3h37")),
                          ("condição exigente +25%", est("GPT02-E", cen("P03"), condicao="acumulada"), hmm("5h02"))):
        add("GPT Anônimo", f"Sensibilidade E 65 m², {nome}", str(d), f"{calc:.1f}", abs(calc - d) <= 1)
    # Gemini
    gf = est("GEM02-F", cen("P03"))
    add("Gemini", "F em 65 m² = 262 min", "262", f"{gf:.1f}", abs(gf - 262) <= 1)
    add("Gemini", "+25 m² (65→90) = +35 min", "+35", f"{est('GEM02-F', cen('P03', m=90.0)) - gf:+.1f}",
        abs(est("GEM02-F", cen("P03", m=90.0)) - gf - 35) <= 1)
    add("Gemini", "Acumulada 1,15× = +39 min", "+39", f"{gf * 0.15:+.1f}", abs(gf * 0.15 - 39) <= 1)
    add("Gemini", "200 m² pesada (1,40×) = 727 min, 12,5h", "727 / 12.5",
        f"{est('GEM02-G', cen('P07'), modalidade='pesada'):.1f} / {D.bloco30(est('GEM02-G', cen('P07'), modalidade='pesada'))/60}",
        abs(est("GEM02-G", cen("P07"), modalidade="pesada") - 727) <= 1)
    add("Gemini", "V3 pesada 200 m² = 27,5h", "27.5", f"{D.bloco30(est('HIST-V3', cen('P07'), modalidade='pesada'))/60}",
        D.bloco30(est("HIST-V3", cen("P07"), modalidade="pesada")) / 60 == 27.5)
    add("Gemini", "Sem metragem: inferir 1q 45, 2q 65, 3q 95, 4q 150", "conversão nova", "difere da histórica (2q 60, 3q 90)",
        False, "conversão apresentada como inferência automática sem fonte; não é a regra histórica")
    # Grok
    add("Grok", "V3: 150 m² ≈ 12,5h; 200 m² ≈ 16,7h (diagnóstico)", "12.5 / 16.7",
        f"{est('HIST-V3', cen('P06'))/60:.2f} / {est('HIST-V3', cen('P07'))/60:.2f}", False,
        "os números do autor correspondem só à parcela de área (m×5), sem o termo de banheiro que ele mesmo declara")
    # Perplexity
    pe = est("PPX02-E", cen("P04"))
    for m_, d in ((110.0, 315), (130.0, 335)):
        c = est("PPX02-E", cen("P04", m=m_))
        add("Perplexity", f"E em {m_:.0f} m² (3q/2b)", str(d), f"{c:.1f}", abs(c - d) <= 1)
    for b_, d in ((1, 250), (2, 295), (3, 340)):
        c = est("PPX02-E", cen("P04", B=b_))
        add("Perplexity", f"E com {b_} banheiro(s) (90 m²)", str(d), f"{c:.1f}", abs(c - d) <= 1)
    c1 = est("PPX02-E", cen("P03"))
    c2 = est("PPX02-E", cen("P03", B=2, L=0))
    add("Perplexity", "Modelo E, 65 m²: 245 min (lavabo 20) e 270 (lavabo como banheiro)", "245 / 270", f"{c1:.1f} / {c2:.1f}",
        abs(c1 - 245) <= 1 and abs(c2 - 270) <= 1)
    for pid, f, d in (("P07", 1.5, 11.0), ("P07", 1.75, 12.8), ("P05", 1.5, 8.6), ("P06", 1.5, 10.5), ("P04", 1.75, 8.6)):
        c = est("PPX02-E", cen(pid)) * f / 60
        add("Perplexity", f"E pesada ×{f} em {pid}", f"{d} h", f"{c:.2f} h", abs(c - d) <= 0.06)
    add("Perplexity", "V3 manda 'de 4 a 7 perfis' para 2 diaristas", "4 a 7", "4 perfis (>8h e ≤16h: 3; >16h manual: 1)", False,
        "faixa '4 a 7' não corresponde ao cálculo; são 4 de 7 acima de 8h")
    # Instinct
    i3 = cen("P03")
    for mid, d in (("HIST-V3", 100), ("HIST-V0", 60), ("INS02-C", 60), ("INS02-D", 0), ("INS02-E", 24), ("INS02-F", 24)):
        c = est(mid, dict(i3, m=85.0)) - est(mid, i3)
        add("Instinct", f"+20 m² (65→85), {mid}", f"{d:+d}", f"{c:+.1f}", abs(c - d) <= 1)
    for mid, d in (("INS02-C", 48.75), ("INS02-D", 53.75), ("INS02-E", 53.75), ("INS02-F", 53.75)):
        c = est(mid, i3, condicao="acumulada") - est(mid, i3)
        add("Instinct", f"Acúmulo s=1,25, {mid}", f"+{d}", f"{c:+.2f}", abs(c - d) <= 0.01)
    v = est("HIST-V3", cen("P04", B=1))
    add("Instinct", "90 m² 3q/1b na V3 = 7h30; +30 → 8h; +45 → 8h15", "450 / 480 / 495", f"{v:.0f} / {v + 30:.0f} / {v + 45:.0f}",
        v == 450)
    a, b = est("HIST-V0", cen("P03", m=80.0, L=0)), est("HIST-V0", cen("P03", m=81.0, L=0))
    add("Instinct", "V0, 2q: 80 → 81 m² acrescenta 1h", "+60", f"{b - a:+.0f}", b - a == 60)
    return A


def contagens_8h():
    out = []
    decl = {("Claude", "HIST-V3"): 4, ("Claude", "HIST-V0"): 3, ("Claude", "CLA02-C"): 2, ("Claude", "CLA02-D"): 0,
            ("Claude", "CLA02-E"): 1, ("Claude", "CLA02-F"): 1, ("Claude", "CLA02-G"): 1,
            ("GPT Anônimo", "HIST-V3"): 4, ("GPT Anônimo", "HIST-V0"): 3, ("GPT Anônimo", "GPT02-E"): 1,
            ("GPT Anônimo", "GPT02-C"): 0, ("GPT Anônimo", "GPT02-D"): 0, ("GPT Anônimo", "GPT02-F"): 0,
            ("Instinct", "HIST-V3"): 4, ("Instinct", "HIST-V0"): 3, ("Instinct", "INS02-C"): 1,
            ("Instinct", "INS02-D"): 0, ("Instinct", "INS02-E"): 0, ("Instinct", "INS02-F"): 0}
    for (autor, mid), d in decl.items():
        n = sum(1 for pid in IDS if est(mid, cen(pid)) > 480)
        out.append({"autor": autor, "afirmacao": f"perfis convencionais acima de 8h (bruto), {mid}", "declarado": str(d),
                    "recalculado": str(n), "resultado": "confere" if n == d else "DIVERGE", "observacao": ""})
    return out


def grava(nome, rows):
    with open(os.path.join(SAIDA, nome), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(nome, len(rows), "divergências:", sum(1 for r in rows if r.get("resultado") == "DIVERGE"))


if __name__ == "__main__":
    os.makedirs(SAIDA, exist_ok=True)
    grava("auditoria_matrizes.csv", matrizes())
    grava("auditoria_afirmacoes.csv", afirmacoes() + contagens_8h())
    grava("grok_faixas_dos_parametros.csv", faixas_internas_grok())
