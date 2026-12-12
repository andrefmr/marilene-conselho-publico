"""Auditoria matemática e metodológica (comando, §8), Bloco 4.

Uso: python3 -I lab/auditoria.py
Saída: resultados/bloco4/auditoria_par8.csv. Só lê o motor, os registros e os CSVs
publicados; não altera nenhum resultado anterior.

Itens do §8: fórmulas, unidades, sinais, arredondamentos, consistência entre tabelas,
dupla contagem, casos extremos e comportamentos esperados.
"""
from __future__ import annotations

import csv
import re
import sys
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import CONFIG, RESULTADOS, gravar_csv  # noqa: E402
import bloco31 as b31  # noqa: E402
import bloco4 as b4  # noqa: E402
import motor  # noqa: E402
import registro11  # noqa: E402

CAT = b31.CAT
Z = D(0)
TOL = D("0.01")
OUT = RESULTADOS / "bloco4" / "auditoria_par8.csv"
LINHAS: list[dict] = []


def reg(item, verificacao, ok, detalhe, achado=""):
    LINHAS.append({"item_par8": item, "verificacao": verificacao,
                   "resultado": "ok" if ok else "ACHADO", "detalhe": detalhe, "tratamento": achado})


def ler(p: Path) -> list[dict]:
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def cenarios_grade():
    """Grade de auditoria: 3 cenários nomeados × 4 durações × 2 estruturas de repasse."""
    for nome, sc in b31.cenarios_nomeados().items():
        for h in b31.DUR_TODAS:
            if h not in b31.FX:
                continue
            for estr in ("hora", "visita_mais_hora"):
                s = dict(sc)
                preco = s.pop("preco")
                perdas = s.pop("perdas", None)
                c = b31.cen(h, modo="preco_fechado", preco_fechado=b31.FX[h][preco], **b31.estrutura_kw(estr), **s)
                if perdas:
                    c = replace(c, perdas=motor.perdas_do_registro(b31.REG, perdas))
                yield f"{nome}/{h}h/{estr}", c


# ------------------------------------------------------------------ fórmulas e dupla contagem
def formulas_e_conservacao():
    n_ok, pior = 0, Z
    for nome, c in cenarios_grade():
        for modo in ("preco_fechado", "comissao_total", "comissao_sem_reembolso", "acrescimo_repasse", "fixa", "hibrido"):
            cc = c if modo == "preco_fechado" else replace(c, modo=modo, preco_fechado=None)
            for prof in (1, 2):
                for desc in (Z, D(10)):
                    x = replace(cc, profissionais=prof, desconto_pct=desc)
                    r = motor.razao(x, CAT)
                    soma = r["repasse"] + r["reembolsos"] + r["gorjeta"] + r["receita_marilene"]
                    dif = abs(soma - r["cliente_paga"])
                    pior = max(pior, dif)
                    n_ok += dif < TOL
    reg("dupla contagem", "conservação do dinheiro na grade cenário × duração × estrutura × modo de monetização × "
        "profissionais × desconto: cobrado = repasse + reembolsos + gorjeta + receita da Marilene",
        pior < TOL, f"{n_ok} combinações; maior diferença {round(pior, 6)}")


def formulas_recalculo_publicado():
    """Recalcula do zero, pelo motor, valores publicados de blocos anteriores."""
    pn = ler(RESULTADOS / "bloco3.1/item1_precos_necessarios.csv")
    pior = Z
    for x in pn:
        c = b31.cen(D(x["horas"]), **b31.estrutura_kw(x["estrutura"]))
        c = replace(c, repasse_hora=D(x["repasse_hora_necessario"]), modo="preco_fechado",
                    preco_fechado=D(x["preco_necessario"]))
        r = motor.razao(c, CAT)
        pior = max(pior, abs(r["contribuicao_apos_aquisicao"] - D(x["contribuicao_apos_aquisicao_alvo"])),
                   abs(motor.profissional(c, r)["liquido_hora_comprometida"] - D(x["liquido_h_comprometida_alvo"])))
    reg("fórmulas", f"preços necessários do Bloco 3.1 entregam os dois alvos ao serem recalculados ({len(pn)} linhas)",
        pior <= D("0.05"), f"maior desvio {round(pior, 4)} (tolerância 0,05 por arredondamento a centavos)")


# ------------------------------------------------------------------ unidades
def unidades():
    r4 = b4.REG
    probs = []
    for pid, p in r4.items():
        u = p["unidade"]
        vals = [p[k + "_num"] for k in ("minimo", "base", "maximo") if p[k + "_num"] is not None]
        if u.startswith("%") and any(x < 0 or x > 100 for x in vals):
            probs.append(pid)
        if ("BRL" in u or "min" in u or "h/" in u or "meses" in u) and any(x < 0 for x in vals):
            probs.append(pid)
    reg("unidades", "percentuais em [0, 100]; valores monetários, minutos, horas e meses não negativos (registro v4)",
        not probs, f"{len(r4)} parâmetros; problemas: {probs or 'nenhum'}")
    sem_u = [pid for pid, p in r4.items() if not p["unidade"].strip()]
    reg("unidades", "todo parâmetro tem unidade declarada", not sem_u, f"sem unidade: {sem_u or 'nenhum'}")
    # USD × BRL: IA e infraestrutura convertidas uma vez, com spread e IOF
    c = b31.cen(D(4))
    usd = motor.usd_brl(c, D(1))
    esperado = c.cambio * (1 + c.spread_pct / 100) * (1 + c.iof_pct / 100)
    reg("unidades", "conversão USD→BRL = câmbio × (1 + spread) × (1 + IOF), aplicada uma vez",
        abs(usd - esperado) < D("0.0001"), f"US$1 = R${round(usd, 4)}")


# ------------------------------------------------------------------ sinais e comportamentos
def sinais():
    base = b31.montar(D(4), b31.cenarios_nomeados()["base"], {}, "piloto")
    r0 = motor.razao(base, CAT)
    ca0 = r0["contribuicao_apos_aquisicao"]
    l0 = motor.profissional(base, r0)["liquido_hora_comprometida"]
    casos = [
        ("preço maior aumenta a contribuição", dict(preco_fechado=base.preco_fechado + 20), "+", None),
        ("repasse por visita maior reduz a contribuição e aumenta o líquido", dict(repasse_visita=base.repasse_visita + 10), "-", "+"),
        ("CAC maior reduz a contribuição", dict(cac_cliente=base.cac_cliente + 20), "-", None),
        ("retenção maior aumenta a contribuição", dict(servicos_por_cliente=base.servicos_por_cliente + 2), "+", None),
        ("subdimensionamento (T07 > 1) reduz a contribuição sem cobrar da cliente (D05)", dict(fator_real=D("1.2")), "-", "+"),
        ("superdimensionamento (T07 < 1): conclusão antecipada não reduz o repasse (D05); o líquido por hora "
         "comprometida sobe porque o tempo cai", dict(fator_real=D("0.8")), "0", "+"),
        ("alíquota maior reduz a contribuição", dict(aliquota_pct=base.aliquota_pct + 5), "-", None),
        ("deslocamento maior reduz o líquido por hora comprometida", dict(deslocamento_dia_min=base.deslocamento_dia_min + 30), "0", "-"),
    ]
    for desc, k, s_ca, s_liq in casos:
        x = replace(base, **k)
        r = motor.razao(x, CAT)
        dca = r["contribuicao_apos_aquisicao"] - ca0
        dl = motor.profissional(x, r)["liquido_hora_comprometida"] - l0
        ok = _sinal_ok(dca, s_ca) and (s_liq is None or _sinal_ok(dl, s_liq))
        reg("sinais", desc, ok, f"Δcontribuição {round(dca, 2)}; Δlíquido/h {round(dl, 2)}")
    # cliente: subdimensionamento não muda o valor cobrado
    x = replace(base, fator_real=D("1.3"))
    reg("sinais", "erro de dimensionamento da Marilene não é cobrado da cliente (D05)",
        motor.razao(x, CAT)["cliente_paga"] == r0["cliente_paga"], "preço fechado preservado")


def _sinal_ok(d: D, s: str) -> bool:
    return {"+": d > 0, "-": d < 0, "0": abs(d) < TOL}[s]


def comportamentos():
    # escala: com contribuição após aquisição ≤ 0, o resultado econômico piora com o volume
    adv = b31.cenarios_nomeados()["adverso"]
    cens = {h: b31.montar(h, adv, {}, "piloto") for h in b31.DUR}
    e = motor.estrutura_do_registro(b31.REG, degraus=True)
    r = [b31.contas_mes(cens, e, e, D(n), None)["economico_referencia"] for n in (100, 300, 1000)]
    reg("comportamentos esperados", "adverso: resultado econômico piora com o volume (escala não salva contribuição negativa)",
        r[0] > r[1] > r[2], f"100/300/1000: {[round(x) for x in r]}")
    # delegação: mesmas horas totais com a mesma maturidade; só muda o executor
    sc = b31.cenarios_nomeados()["base"]
    tot = {}
    for alt in ("A0_fundador_executa_tudo", "A1_tecnologia_por_demanda"):
        ex, g = b31.ALTERNATIVAS[alt]
        cs = {h: b31.montar(h, sc, ex, "piloto") for h in b31.DUR}
        ee = motor.estrutura_do_registro(b31.REG, executores=ex, maturidade="piloto", degraus=True)
        tot[alt] = sum((x["horas_mes"] for x in b31.humano_ponderado(cs, ee, D(300), g)), Z)
    reg("dupla contagem", "fundador e substituto não somam horas na mesma tarefa: A0 e A1 têm as mesmas horas totais",
        abs(tot["A0_fundador_executa_tudo"] - tot["A1_tecnologia_por_demanda"]) < TOL,
        f"{round(tot['A0_fundador_executa_tudo'], 2)} h × {round(tot['A1_tecnologia_por_demanda'], 2)} h")
    # desconto financiado pela Marilene preserva o repasse
    c = b31.montar(D(4), sc, {}, "piloto")
    r0, r1 = motor.razao(c, CAT), motor.razao(replace(c, desconto_pct=D(11)), CAT)
    reg("comportamentos esperados", "desconto financiado pela Marilene preserva o repasse (parecer 1, item 02)",
        r0["repasse"] == r1["repasse"] and r1["receita_marilene"] < r0["receita_marilene"],
        f"repasse {round(r0['repasse'], 2)} = {round(r1['repasse'], 2)}")
    # duas profissionais não reduzem o tempo pela metade (T05 ≥ 0) e custam mais em 8h
    c8 = b31.montar(D(8), sc, {}, "piloto")
    a = motor.razao(c8, CAT)["contribuicao_apos_aquisicao"]
    b = motor.razao(replace(c8, profissionais=2), CAT)["contribuicao_apos_aquisicao"]
    reg("comportamentos esperados", "duas profissionais em 8h custam mais que uma (Bloco 3.1, robusta)", b < a,
        f"{round(a, 2)} × {round(b, 2)}")


# ------------------------------------------------------------------ casos extremos
def extremos():
    c = b31.cen(D(4))
    for desc, k in [("zero dias por serviço", dict(dias_por_servico=0)), ("zero profissionais", dict(profissionais=0)),
                    ("retenção zero", dict(servicos_por_cliente=Z))]:
        try:
            motor.razao(replace(c, **k), CAT)
            ok = False
        except (motor.PremissaInvalida, ZeroDivisionError, ArithmeticError):
            ok = True
        reg("casos extremos", f"premissa inválida é recusada: {desc}", ok, "PremissaInvalida ou erro aritmético explícito")
    # volume zero: só fixos
    sc = b31.cenarios_nomeados()["base"]
    cens = {h: b31.montar(h, sc, {}, "piloto") for h in b31.DUR}
    e = motor.estrutura_do_registro(b31.REG, degraus=True)
    m = b31.contas_mes(cens, e, e, Z, None)
    reg("casos extremos", "volume zero: caixa = − custos externos fixos (sem receita, sem variáveis)",
        m["caixa_com_degraus"] < 0, f"caixa {round(m['caixa_com_degraus'], 2)}")
    # lacuna não vira zero
    try:
        registro11.v(b4.REG, "X01")
        ok = False
    except KeyError:
        ok = True
    reg("casos extremos", "lacuna (classe L) gera erro ao ser lida como número: vazio ≠ zero", ok, "X01")


# ------------------------------------------------------------------ arredondamentos
def arredondamentos():
    ruins = []
    pat = re.compile(r"^-?\d+\.\d{3,}$")
    for p in sorted((RESULTADOS / "bloco4").glob("b0*.csv")):
        for ln in ler(p):
            for k, val in ln.items():
                if val and pat.match(val) and "fator" not in k:
                    ruins.append(f"{p.name}:{k}")
    reg("arredondamentos", "saídas do Bloco 4 com no máximo 2 casas decimais (centavos só na gravação)",
        not ruins, f"{len(set(ruins))} colunas fora do padrão: {sorted(set(ruins))[:3]}")
    # recomposição do desembolso líquido a partir dos valores arredondados publicados
    pior = Z
    for x in ler(RESULTADOS / "bloco4/b07_etapas.csv"):
        rec = D(x["investimento_inicial"]) + D(x["custo_evidencia_monetario"]) + max(-D(x["resultado_caixa_operacional_etapa"]), Z)
        pior = max(pior, abs(rec - D(x["desembolso_liquido_etapa"])))
    reg("arredondamentos", "desembolso líquido publicado recompõe-se pelos componentes publicados",
        pior <= TOL, f"maior diferença {pior}")


# ------------------------------------------------------------------ consistência entre tabelas
def consistencia():
    # Bloco 4 (aquisição efetiva de reposição) × Bloco 3.1 (aquisição amortizada) no regime estável
    sc = b31.cenarios_nomeados()["base"]
    ex, g = b31.ALTERNATIVAS["A0_fundador_executa_tudo"]
    cens = {h: b31.montar(h, sc, ex, "piloto") for h in b31.DUR}
    e = motor.estrutura_do_registro(b31.REG, executores=ex, maturidade="piloto", degraus=True)
    m31 = b31.contas_mes(cens, e, e, D(130), g)["caixa_com_degraus"]
    x4 = b4.mensal("base", "A0_fundador_executa_tudo", D(130))
    c4 = cens[D(4)]
    entrevista = D(130) / c4.servicos_por_profissional * c4.entrevista_min / D(60) * c4.custo_hora_entrevista
    reg("consistência entre tabelas", "caixa estável do Bloco 4 = caixa com degraus do Bloco 3.1 + entrevista da profissional "
        "(130/mês, A0, base)", abs(m31 + entrevista - x4["caixa_mes"]) < TOL,
        f"3.1 {round(m31, 2)} + entrevista {round(entrevista, 2)} = B4 {round(x4['caixa_mes'], 2)}")
    # achado A2: o motor (aquisição amortizada) e a simulação de caixa contam a entrevista feita pelo fundador
    # como caixa (P06), enquanto as coortes do 3.1 a contam como trabalho do fundador. Impacto no equilíbrio:
    eq31 = next(n for n in range(1, 400) if b31.contas_mes(cens, e, e, D(n), g)["caixa_com_degraus"] >= 0)
    eq4 = next(n for n in range(1, 400) if b4.mensal("base", "A0_fundador_executa_tudo", D(n))["caixa_mes"] >= 0)
    reg("consistência entre tabelas", "entrevista da profissional feita pelo fundador classificada do mesmo modo em todos os blocos",
        False, f"motor e caixa (Blocos 1.1 a 3.1): caixa a R$50/h; coortes (3.1) e Bloco 4: trabalho do fundador. "
        f"Equilíbrio de caixa A0 base: {eq31}/mês (3.1) × {eq4}/mês (classificação do B4); "
        f"R${round(c4.entrevista_min / D(60) * c4.custo_hora_entrevista / c4.servicos_por_profissional, 2)} por serviço",
        "achado A2: classificação conservadora nos blocos anteriores; resultados publicados preservados; "
        "Bloco 4 usa a classificação das coortes; não muda nenhuma conclusão qualitativa")
    # primeiro equilíbrio do 3.1 (127) dentro da grade de 10 do Bloco 3 (130)
    it3 = {(x["cenario"], x["alternativa"], x["conta"]): x for x in ler(RESULTADOS / "bloco3.1/item3_delegacao_progressiva_resumo.csv")}
    b3 = {(x["cenario"], x["organizacao"], x["conta"]): x for x in ler(RESULTADOS / "bloco3/b06_escala_resumo_cenarios.csv")}
    p31 = int(it3[("base", "A0_fundador_executa_tudo", "caixa_com_degraus")]["primeiro_equilibrio"])
    p3 = int(b3[("base", "fundador_executa", "piloto_fundador_nao_remunerado")]["nivel3_menor_escala_servicos_mes"])
    reg("consistência entre tabelas", "equilíbrio de caixa A0 base: varredura inteira (3.1) dentro do passo da grade de 10 (Bloco 3)",
        p3 - 10 < p31 <= p3, f"3.1: {p31}; Bloco 3: {p3}")
    # registros: IDs comuns com os mesmos valores entre v2.1 → v3.1 → v4
    regs = {n: registro11.carregar(CONFIG / f"parametros-{n}.csv") for n in ("v2.1", "v3.1", "v4")}
    for a, b in (("v2.1", "v3.1"), ("v3.1", "v4")):
        dif = [pid for pid in regs[a] if pid in regs[b] and any(
            regs[a][pid][k] != regs[b][pid][k] for k in ("minimo", "base", "maximo", "classe"))]
        reg("consistência entre tabelas", f"IDs comuns {a} → {b} sem mudança de valor ou classe", not dif,
            f"divergentes: {dif or 'nenhum'}")
    # frase "CAC máximo": fronteira do mix (B4) < CAC máximo da cliente de 4h (Bloco 3) — medidas diferentes
    fr = {(x["parametro"], x["cenario"][:4]): x for x in ler(RESULTADOS / "bloco4/b08_fronteiras_decisao.csv")}
    cac_mix = D(fr[("K-CAC1", "base")]["fronteira"])
    cac4 = D(b3[("base", "fundador_executa", "piloto_fundador_nao_remunerado")]["nivel2_cac_max_cliente_4h"])
    reg("consistência entre tabelas", "CAC máximo do mix (Bloco 4) menor que o CAC máximo da cliente só de 4h (Bloco 3): "
        "medidas diferentes, ambas coerentes", cac_mix < cac4,
        f"mix {cac_mix} × 4h {cac4}", "rotular sempre a base (mix × 4h) ao citar o CAC máximo")
    # manifesto dos resultados publicados
    man = (CONFIG / "MANIFESTO-RESULTADOS.sha256").read_text(encoding="utf-8").split("\n")
    import hashlib
    ok = dif = 0
    for ln in man:
        if not ln.strip():
            continue
        h, nome = ln.split(maxsplit=1)
        p = RESULTADOS / nome.lstrip("*").lstrip("./")
        if hashlib.sha256(p.read_bytes()).hexdigest() == h:
            ok += 1
        else:
            dif += 1
    reg("consistência entre tabelas", "CSVs publicados dos Blocos 1 a 3.1 intactos (manifesto)", dif == 0,
        f"{ok} idênticos, {dif} diferentes")


def mix_duracoes():
    m = b4.sensibilidade_mix()
    ca = m["contrib_por_duracao"]
    reg("comportamentos esperados", "variável fora do ranking de sensibilidade do Bloco 3 que muda o sinal: mix de durações",
        m["muda_sinal"] == "não",
        "contribuição após aquisição, base, A0: " + "; ".join(f"{h}h {round(x, 2)}" for h, x in ca.items())
        + f"; mix 50/35/15 {round(m['contrib_mix_registro'], 2)}",
        "achado A5: mix de durações é variável dominante não ranqueada; incluída no B08 como M15")


def metodologicas():
    """Verificações metodológicas automatizáveis (as demais estão no documento de auditoria)."""
    reg4 = b4.REG
    k_imput = [pid for pid in reg4 if pid.startswith("K") and pid[1:2].isdigit() and reg4[pid]["base_num"] is not None]
    reg("metodologia", "parâmetros K da IC04-A não imputados (vazio = desconhecido)", not k_imput,
        f"K com valor: {k_imput or 'nenhum'}")
    sem_classe = [pid for pid, p in reg4.items() if p["classe"] not in ("F", "D", "I", "H", "L")]
    reg("metodologia", "todo parâmetro com classe F/D/I/H/L", not sem_classe, f"{len(reg4)} parâmetros")
    prob = []
    for p in sorted(RESULTADOS.rglob("*.csv")):
        txt = p.read_text(encoding="utf-8").lower()
        if re.search(r"probabilidade de \d|chance de \d|\d+% de chance", txt):
            prob.append(p.name)
    reg("metodologia", "nenhuma probabilidade atribuída nos resultados", not prob, f"arquivos: {prob or 'nenhum'}")
    nat = [p.name for p in sorted((RESULTADOS / "bloco4").glob("b0*.csv")) if "não comprovado" not in p.read_text(encoding="utf-8")]
    reg("metodologia", "toda saída do B07/B08 marcada 'sob hipóteses H; não comprovado'", not nat, f"sem marca: {nat or 'nenhum'}")


def main():
    formulas_e_conservacao()
    formulas_recalculo_publicado()
    unidades()
    sinais()
    comportamentos()
    extremos()
    arredondamentos()
    consistencia()
    mix_duracoes()
    metodologicas()
    gravar_csv(OUT, LINHAS)
    achados = [x for x in LINHAS if x["resultado"] != "ok"]
    print(f"Auditoria: {len(LINHAS)} verificações, {len(achados)} achados")
    for x in achados:
        print(" -", x["verificacao"], "|", x["detalhe"])
    return LINHAS


if __name__ == "__main__":
    main()
