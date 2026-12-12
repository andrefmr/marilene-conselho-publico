"""Bloco 3 da IC04-B: B05 economia unitária e B06 escala, sensibilidade e cenários.

Uso: python3 -I lab/bloco3.py   (registro v2.1 e resultados dos Blocos 1 e 2.1)
Saídas em resultados/bloco3/. Toda conclusão é "sob hipóteses H": não há dado de
operação que comprove viabilidade ou inviabilidade (parecer 2, item 7).
"""
from __future__ import annotations

import csv
import sys
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import CONFIG, RESULTADOS, gravar_csv  # noqa: E402
import fronteiras as fr  # noqa: E402
import motor  # noqa: E402
import pagamentos  # noqa: E402
import registro11  # noqa: E402
from registro11 import v  # noqa: E402

OUT = RESULTADOS / "bloco3"
REG = registro11.carregar(CONFIG / "parametros-v2.1.csv")
CAT = pagamentos.catalogo(REG)
Z, UM = D(0), D(1)
NATUREZA = "sob hipóteses H; não comprovado (sem dados de operação)"
EX_DELEG = {"atendimento": "contratado", "gestao_supervisao": "contratado", "financeiro_conciliacao": "contratado",
            "manutencao_tecnologica": "terceiro", "evolucao_tecnologica": "terceiro"}
GRUPO = {"atendimento": "gerente_operador", "gestao_supervisao": "gerente_operador",
         "financeiro_conciliacao": "gerente_operador"}


def d2(x):
    return round(x, 2) if isinstance(x, D) else x


def faixas() -> dict:
    with open(RESULTADOS / "bloco2.1/faixas_exploracao_precos.csv", encoding="utf-8") as f:
        out = {}
        for x in csv.DictReader(f, delimiter=";"):
            h = D(x["horas"])
            out[h] = {"A": D(x["menor_regular_amostra (contraste A)"]), "B_min": D(x["mediana_da_amostra"]),
                      "B_max": D(x["maior_regular_amostra"]), "C": D(x["premium_declarado_C"])}
            out[h]["B_meio"] = (out[h]["B_min"] + out[h]["B_max"]) / 2
        return out


FX = faixas()
DUR = (D(4), D(6), D(8))


def estruturas() -> dict:
    """Estruturas de remuneração comparadas (item 6), todas do registro."""
    return {
        "hora_R08": dict(modelo_repasse="hora", repasse_hora=v(REG, "R08")),
        "visita_mais_hora": dict(modelo_repasse="visita_hora", repasse_visita=v(REG, "R19"), repasse_hora=v(REG, "R20")),
        "minimo_garantido": dict(modelo_repasse="minimo_garantido", minimo_garantido=v(REG, "R21"),
                                 repasse_hora=v(REG, "R08")),
    }


def cen(h, **k):
    return motor.cenario_do_registro(REG, D(h), **k)


def liquido_hora_comprometida(c) -> D:
    return motor.profissional(c, motor.razao(c, CAT))["liquido_hora_comprometida"]


def classificar_preco(pmin: D | None, f: dict) -> str:
    if pmin is None:
        return "sem preço mínimo no domínio"
    if pmin <= f["B_min"]:
        return "cabe na faixa B (até o limite inferior)"
    if pmin <= f["B_max"]:
        return "cabe na faixa B"
    if pmin <= f["C"]:
        return "exige preço entre B e o premium C"
    return "exige preço acima do premium C"


# --------------------------------------------------------------- B05 (item 6): tensão
def tensao() -> list[dict]:
    """Para cada duração e estrutura: atratividade da profissional e preço mínimo da
    Marilene. Inclui a estrutura 'alvo de atratividade' (R22): a remuneração é fixada
    pelo líquido por hora comprometida e o preço é que precisa se ajustar; nunca o
    contrário (não reduzir a remuneração para obter viabilidade)."""
    out = []
    for h in DUR:
        f = FX[h]
        casos = [(nome, kw) for nome, kw in estruturas().items()]
        for alvo in (v(REG, "R22", "minimo"), v(REG, "R22"), v(REG, "R22", "maximo")):
            base = cen(h, modelo_repasse="hora")
            fr_r = fr.raizes(lambda r: liquido_hora_comprometida(replace(base, repasse_hora=r)) - alvo,
                             D(0), D(200), nome="repasse_hora")
            r_nec = fr_r.raizes[0] if fr_r.raizes else None
            casos.append((f"alvo_liquido_{alvo}_por_h_comprometida",
                          dict(modelo_repasse="hora", repasse_hora=r_nec)))
        for nome, kw in casos:
            if kw.get("repasse_hora") is None:
                continue
            c = cen(h, modo="preco_fechado", preco_fechado=f["B_meio"], **kw)
            r = motor.razao(c, CAT)
            p = motor.profissional(c, r)
            ln = {"horas": h, "estrutura": nome, "repasse_hora": d2(kw.get("repasse_hora")),
                  "repasse_visita": kw.get("repasse_visita", ""), "minimo": kw.get("minimo_garantido", ""),
                  "repasse_total_visita": d2(r["repasse"]),
                  "liquido_visita": d2(p["liquido"]), "liquido_h_trabalhada": d2(p["liquido_hora_trabalhada"]),
                  "liquido_h_comprometida": d2(p["liquido_hora_comprometida"]),
                  "contrib_antes_aquisicao_B_meio": d2(r["contribuicao_economica"]),
                  "contrib_apos_aquisicao_B_meio": d2(r["contribuicao_apos_aquisicao"])}
            for nivel in ("antes_aquisicao", "apos_aquisicao"):
                pm = fr.preco_minimo(c, CAT, nivel)
                pmin = pm.raizes[0] if pm.status == "raiz_unica" else None
                ln[f"preco_minimo_{nivel}"] = d2(pmin)
                ln[f"situacao_{nivel}"] = classificar_preco(pmin, f)
            ln["faixa_B"] = f"{f['B_min']}–{f['B_max']}"
            ln["premium_C"] = f["C"]
            ln["natureza"] = NATUREZA
            out.append(ln)
    return out


# --------------------------------------------------------------- B05: cenários unitários
def cenarios_unitarios() -> list[dict]:
    est = estruturas()
    out = []

    def linha(nome, c, nota=""):
        r = motor.razao(c, CAT)
        p = motor.profissional(c, r)
        ce, ca = r["contribuicao_economica"], r["contribuicao_apos_aquisicao"]
        out.append({"cenario": nome, "horas_contratadas": c.horas_contratadas_h, "profissionais": c.profissionais,
                    "preco_cliente": d2(r["cliente_paga"]), "repasse": d2(r["repasse"]),
                    "receita_marilene": d2(r["receita_marilene"]), "contribuicao_economica": d2(ce),
                    "contribuicao_apos_aquisicao": d2(ca),
                    "condicao": "positiva" if ca > 0 else ("equilíbrio" if ca == 0 else "negativa"),
                    "liquido_h_comprometida": d2(p["liquido_hora_comprometida"]),
                    "excesso_absorvido_marilene_h": d2(r["h_excesso_absorvido_marilene"]),
                    "nota": nota, "natureza": NATUREZA})

    for h in DUR:
        f = FX[h]
        for enome, kw in est.items():
            b = cen(h, modo="preco_fechado", preco_fechado=f["B_meio"], **kw)
            linha(f"{h}h {enome} B_meio avulsa (K-RET1=1)", replace(b, servicos_por_cliente=v(REG, "K-RET1", "minimo")))
            linha(f"{h}h {enome} B_meio base (K-RET1=4)", b)
            rec = replace(b, servicos_por_cliente=v(REG, "K-RET1", "maximo"), desconto_pct=v(REG, "C05", "maximo"))
            linha(f"{h}h {enome} B_meio recorrente 20 serv. com desconto C05 11% pago pela Marilene", rec)
            linha(f"{h}h {enome} subdimensionado ×1,3", replace(b, fator_real=v(REG, "T07", "maximo")),
                  "Marilene paga as horas a mais (D05)")
            linha(f"{h}h {enome} superdimensionado ×0,7", replace(b, fator_real=v(REG, "T07", "minimo")),
                  "remuneração integral no término antecipado (D05)")
            linha(f"{h}h {enome} exceções no máximo", replace(b, perdas=motor.perdas_do_registro(REG, "maximo")))
            linha(f"{h}h {enome} base tributária T-B", replace(b, base_tributaria="T-B"))
    # serviço adicional (geladeira): +1h paga e +R$26 cobrados
    for enome, kw in est.items():
        b = cen(4, modo="preco_fechado", preco_fechado=FX[D(4)]["B_meio"] + v(REG, "EX1p"), **kw)
        linha(f"4h + geladeira {enome}", replace(b, horas_contratadas_h=D(4) + v(REG, "EX1t") / 60,
                                                 esforco_estimado_h=D(4) + v(REG, "EX1t") / 60),
              "adicional: +60 min pagos e +R$26 ao cliente (Contrataly, F)")
    # 8h: uma profissional × duas (sobrecarga T05) × dois dias (T06), mesmo preço B de 8h
    h8 = FX[D(8)]["B_meio"]
    for enome, kw in est.items():
        linha(f"8h uma profissional {enome}", cen(8, modo="preco_fechado", preco_fechado=h8, **kw))
        hp2 = D(8) * (UM + v(REG, "T05") / 100)
        linha(f"8h duas profissionais (+{v(REG, 'T05')}%) {enome}",
              cen(hp2, modo="preco_fechado", preco_fechado=h8, profissionais=2, **kw),
              "não divide o tempo pela metade; dois deslocamentos")
        hd = D(8) + v(REG, "T06") / 60
        c2 = cen(hd, modo="preco_fechado", preco_fechado=h8, **kw)
        linha(f"8h em dois dias {enome}", replace(c2, reembolso_transporte=c2.reembolso_transporte * 2,
                                                  servicos_por_repasse=c2.servicos_por_repasse / 2),
              "duas visitas: transporte em dobro e +T06 min")
    # pesada (referência de tela Contrataly P04, 2 profissionais × 6h; esforço IC03 interm. 10,32h)
    for enome, kw in est.items():
        c = cen(D(12), modo="preco_fechado", preco_fechado=D(468), profissionais=2, **kw)
        linha(f"pesada P04 {enome} (preço de tela Contrataly)", replace(c, esforco_estimado_h=D("10.32")),
              "preço de tela de um fornecedor, escopo não comparável (L04); não é faixa B")
    return out


# --------------------------------------------------------------- B06: escala
def mix_unitario(cenarios: dict) -> dict:
    """Valores unitários ponderados pelo mix MIX4/6/8 (hipotético)."""
    pesos = {D(4): v(REG, "MIX4"), D(6): v(REG, "MIX6"), D(8): v(REG, "MIX8")}
    acc = {"receita": Z, "var_nao_hum": Z, "aquis": Z, "contrib_econ": Z, "contrib_apos": Z, "gmv": Z}
    for h, c in cenarios.items():
        r = motor.razao(c, CAT)
        w = pesos[h]
        acc["receita"] += w * r["receita_marilene"]
        acc["var_nao_hum"] += w * (r["receita_marilene"] - r["contribuicao_economica"] - r["custo_humano_economico"])
        acc["aquis"] += w * r["aquisicao_amortizada"]
        acc["contrib_econ"] += w * r["contribuicao_economica"]
        acc["contrib_apos"] += w * r["contribuicao_apos_aquisicao"]
        acc["gmv"] += w * r["cliente_paga"]
    return acc


def resultado_mix(cenarios: dict, e, n: D, conta: str, grupos=None) -> D:
    u = mix_unitario(cenarios)
    c0 = next(iter(cenarios.values()))
    hum = motor.humano_por_funcao(c0, e, n, grupos)
    externos = motor.usd_brl(c0, e.infraestrutura_usd) + e.contabilidade + e.juridico + e.seguro
    base = n * (u["receita"] - u["var_nao_hum"]) - externos - n * u["aquis"]
    if conta == "economico_estabilizado":
        return base - sum((h["custo_economico_continuo"] for h in hum), Z)
    if conta == "piloto_fundador_nao_remunerado":
        return base - sum((h["custo_economico_continuo"] for h in hum if h["executor"] != "fundador"), Z)
    if conta == "caixa_estabilizado":
        return base - sum((h["desembolso_mes"] for h in hum), Z)
    raise ValueError(conta)


def menor_escala(cenarios, e, conta, grupos=None, limite=3000):
    """Menor volume (grade de 10) com resultado ≥ 0 na conta pedida. Na conta econômica,
    contribuição unitária ≤ 0 encerra a busca (a escala só piora). Nas contas de piloto e de
    caixa a busca é feita por varredura, porque horas do fundador e degraus mudam a inclinação."""
    u = mix_unitario(cenarios)
    if conta == "economico_estabilizado" and u["contrib_apos"] <= 0:
        return None, "inexistente: contribuição após aquisição ≤ 0 (escala piora o resultado)"
    for n in range(10, limite + 1, 10):
        if resultado_mix(cenarios, e, D(n), conta, grupos) >= 0:
            return n, "existe (grade de 10 em 10)"
    return None, f"inexistente até {limite}/mês"


def cenarios_nomeados() -> dict:
    """Quatro cenários com combinações explícitas (sem fatorial)."""
    est = estruturas()["visita_mais_hora"]
    return {
        "favoravel": dict(preco="B_max", kw=est | dict(servicos_por_cliente=v(REG, "K-RET1", "maximo"),
                                                         cac_cliente=v(REG, "K-CAC1", "minimo"),
                                                         suporte="minimo", perdas="minimo",
                                                         deslocamento_dia_min=v(REG, "R13", "minimo"))),
        "base": dict(preco="B_meio", kw=est),
        "adverso": dict(preco="B_min", kw=est | dict(servicos_por_cliente=D(2), cac_cliente=D(150),
                                                       aliquota_pct=v(REG, "X02", "maximo"), perdas="maximo",
                                                       suporte="maximo")),
        "severo": dict(preco="B_min", kw=est | dict(servicos_por_cliente=v(REG, "K-RET1", "minimo"),
                                                      cac_cliente=v(REG, "K-CAC1", "maximo"),
                                                      base_tributaria="T-B", aliquota_pct=v(REG, "X02", "maximo"),
                                                      perdas="maximo", suporte="maximo",
                                                      fator_real=v(REG, "T07", "maximo"))),
    }


def montar(h, preco_rot, kw, executores=None):
    """Operação delegada usa o suporte da operação madura (O04); fundador executando, o do piloto (O03)."""
    maturidade = "madura" if executores else "piloto"
    sup_id = "O04" if executores else "O03"
    kw = dict(kw)
    perdas = kw.pop("perdas", None)
    suporte = kw.pop("suporte", None)
    ponto_sup = suporte or "base"
    c = cen(h, modo="preco_fechado", preco_fechado=FX[h][preco_rot], executores=executores,
            ponto="base", maturidade=maturidade, **kw)
    if perdas:
        c = replace(c, perdas=motor.perdas_do_registro(REG, perdas))
    if suporte:
        fun = motor.funcoes_do_registro(REG, "base", executores or {}, maturidade)
        fun = tuple(replace(f, min_por_servico=v(REG, sup_id, ponto_sup)) if f.nome == "atendimento" else f for f in fun)
        c = replace(c, funcoes=fun)
    return c


def escala() -> tuple[list[dict], list[dict]]:
    niveis, resumo = [], []
    for nome, sc in cenarios_nomeados().items():
        for org, ex, grupos in (("fundador_executa", {}, None),
                                ("delegada_papel_acumulado", EX_DELEG, GRUPO)):
            cens = {h: montar(h, sc["preco"], sc["kw"], ex) for h in DUR}
            e = motor.estrutura_do_registro(REG, executores=ex, maturidade="madura" if ex else "piloto")
            u = mix_unitario(cens)
            c4 = cens[D(4)]
            cac_max = fr.cac_maximo(c4, CAT)
            contas = (["piloto_fundador_nao_remunerado", "economico_estabilizado"] if org == "fundador_executa"
                      else ["caixa_estabilizado", "economico_estabilizado"])
            for conta in contas:
                n, st = menor_escala(cens, e, conta, grupos)
                linha = {"cenario": nome, "organizacao": org, "conta": conta,
                         "preco_referencia": sc["preco"],
                         "nivel1_contrib_economica_mix": d2(u["contrib_econ"]),
                         "nivel2_contrib_apos_aquisicao_mix": d2(u["contrib_apos"]),
                         "nivel2_cac_max_cliente_4h": d2(cac_max),
                         "nivel3_menor_escala_servicos_mes": n, "nivel3_status": st,
                         "clientes_ativas_necessarias": d2(D(n) / v(REG, "K-FREQ")) if n else "",
                         "profissionais_ativas_necessarias": d2(D(n) / c4.servicos_prof_mes) if n else "",
                         "natureza": NATUREZA}
                resumo.append(linha)
            for n in (v(REG, "V02", "minimo"), v(REG, "V02"), v(REG, "V02", "maximo"), D(600), D(1000)):
                for conta in contas:
                    niveis.append({"cenario": nome, "organizacao": org, "conta": conta, "servicos_mes": n,
                                   "resultado_mes": d2(resultado_mix(cens, e, n, conta, grupos)),
                                   "gmv_mes": d2(n * u["gmv"]), "natureza": NATUREZA})
    return resumo, niveis


def sensibilidade(n: D | None = None) -> list[dict]:
    """Uma variável por vez em torno do cenário base (mix, papel acumulado delegado, caixa)."""
    n = n or v(REG, "V02", "maximo")
    est = estruturas()["visita_mais_hora"]
    base_kw = dict(est)
    variaveis = [
        ("preço", "preco", ("B_min", "B_max")),
        ("repasse por visita R19", "repasse_visita", (v(REG, "R19", "minimo"), v(REG, "R19", "maximo"))),
        ("repasse por hora R20", "repasse_hora", (v(REG, "R20", "minimo"), v(REG, "R20", "maximo"))),
        ("serviços por cliente K-RET1", "servicos_por_cliente", (v(REG, "K-RET1", "minimo"), v(REG, "K-RET1", "maximo"))),
        ("CAC cliente K-CAC1", "cac_cliente", (v(REG, "K-CAC1", "minimo"), v(REG, "K-CAC1", "maximo"))),
        ("alíquota X02", "aliquota_pct", (v(REG, "X02", "minimo"), v(REG, "X02", "maximo"))),
        ("base tributária", "base_tributaria", ("T-A", "T-B")),
        ("erro de dimensionamento T07", "fator_real", (v(REG, "T07", "minimo"), v(REG, "T07", "maximo"))),
        ("perdas por exceção", "perdas", ("minimo", "maximo")),
        ("suporte por serviço (O04, operação madura delegada)", "suporte", ("minimo", "maximo")),
        ("participação Pix F08", "pix_participacao", (v(REG, "F08", "minimo"), v(REG, "F08", "maximo"))),
        ("produto de pagamento", "produto_pagamento", ("stripe_connect_plataforma", "asaas_split")),
    ]
    e = motor.estrutura_do_registro(REG, executores=EX_DELEG, maturidade="madura")

    def res(preco, kw):
        cens = {h: montar(h, preco, kw, EX_DELEG) for h in DUR}
        return (mix_unitario(cens)["contrib_apos"],
                resultado_mix(cens, e, n, "caixa_estabilizado", GRUPO),
                resultado_mix(cens, e, n, "economico_estabilizado", GRUPO))
    b = res("B_meio", base_kw)
    out = []
    for rot, campo, (lo, hi) in variaveis:
        vals = []
        for x in (lo, hi):
            if campo == "preco":
                vals.append(res(x, base_kw))
            else:
                vals.append(res("B_meio", base_kw | {campo: x}))
        out.append({"variavel": rot, "valor_baixo": lo, "valor_alto": hi,
                    "contrib_apos_aquisicao_mix_baixo": d2(vals[0][0]), "contrib_apos_aquisicao_mix_alto": d2(vals[1][0]),
                    "contrib_base": d2(b[0]), "amplitude_contribuicao": d2(abs(vals[1][0] - vals[0][0])),
                    "muda_sinal": "sim" if (vals[0][0] > 0) != (vals[1][0] > 0) else "não",
                    "caixa_mes_baixo": d2(vals[0][1]), "caixa_mes_alto": d2(vals[1][1]),
                    "economico_mes_baixo": d2(vals[0][2]), "economico_mes_alto": d2(vals[1][2]),
                    "servicos_mes": n, "natureza": NATUREZA})
    out.sort(key=lambda x: -x["amplitude_contribuicao"])
    for i, x in enumerate(out, 1):
        x["posicao"] = i
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    gravar_csv(OUT / "b05_tensao_atratividade_sustentabilidade.csv", tensao())
    gravar_csv(OUT / "b05_cenarios_unitarios.csv", cenarios_unitarios())
    resumo, niveis = escala()
    gravar_csv(OUT / "b06_escala_resumo_cenarios.csv", resumo)
    gravar_csv(OUT / "b06_escala_resultados_por_volume.csv", niveis)
    gravar_csv(OUT / "b06_sensibilidade_uma_variavel.csv", sensibilidade())
    print("Bloco 3: resultados em", OUT)


if __name__ == "__main__":
    main()
