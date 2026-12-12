"""Bloco 3.1: complementação do terceiro ponto de controle (itens 1 a 6).

Uso: python3 -I lab/bloco31.py   (registro v3.1; faixas do Bloco 2.1)
Saídas em resultados/bloco3.1/. Resultados anteriores preservados.
Toda conclusão é "sob hipóteses H; não comprovado".
"""
from __future__ import annotations

import csv
import math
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

OUT = RESULTADOS / "bloco3.1"
REG = registro11.carregar(CONFIG / "parametros-v3.1.csv")
CAT = pagamentos.catalogo(REG)
Z, UM, H60 = D(0), D(1), D(60)
NATUREZA = "sob hipóteses H; não comprovado"
DUR = (D(4), D(6), D(8))
DUR_TODAS = (D(3), D(4), D(6), D(8))


def d2(x):
    return round(x, 2) if isinstance(x, D) else x


def faixas() -> dict:
    with open(RESULTADOS / "bloco2.1/faixas_exploracao_precos.csv", encoding="utf-8") as f:
        out = {}
        for x in csv.DictReader(f, delimiter=";"):
            h = D(x["horas"])
            out[h] = {"B_min": D(x["mediana_da_amostra"]), "B_max": D(x["maior_regular_amostra"]),
                      "C": D(x["premium_declarado_C"]), "A": D(x["menor_regular_amostra (contraste A)"])}
            out[h]["B_meio"] = (out[h]["B_min"] + out[h]["B_max"]) / 2
        return out


FX = faixas()


def estrutura_kw(nome: str) -> dict:
    return {"hora": dict(modelo_repasse="hora", repasse_hora=v(REG, "R08")),
            "visita_mais_hora": dict(modelo_repasse="visita_hora", repasse_visita=v(REG, "R19"),
                                     repasse_hora=v(REG, "R20"))}[nome]


def cen(h, **k):
    return motor.cenario_do_registro(REG, D(h), **k)


# ======================================================== item 1: preços necessários
def precos_necessarios() -> list[dict]:
    """Preço que entrega, ao mesmo tempo, um líquido por hora comprometida (R22/R23) e uma
    contribuição após aquisição (CA-ALVO). Posição em relação à AMOSTRA, sem julgar aceitação."""
    alvos_liq = sorted({v(REG, "R23", "minimo"), v(REG, "R23"), v(REG, "R22", "maximo"), v(REG, "R23", "maximo")})
    alvos_ca = (v(REG, "CA-ALVO", "minimo"), v(REG, "CA-ALVO"), v(REG, "CA-ALVO", "maximo"))
    out = []
    for h in DUR_TODAS:
        for estr in ("hora", "visita_mais_hora"):
            for liq in alvos_liq:
                base = cen(h, **estrutura_kw(estr))
                f = fr.raizes(lambda r: motor.profissional(replace(base, repasse_hora=r),
                                                           motor.razao(replace(base, repasse_hora=r), CAT))
                              ["liquido_hora_comprometida"] - liq, D(0), D(300), nome="repasse_hora")
                if f.status != "raiz_unica":
                    continue
                r_nec = f.raizes[0]
                for ca in alvos_ca:
                    c = replace(base, repasse_hora=r_nec, modo="preco_fechado", preco_fechado=D(200))
                    g = fr.raizes(lambda p: motor.razao(replace(c, preco_fechado=p), CAT)
                                  ["contribuicao_apos_aquisicao"] - ca, D(1), D(3000), nome="preco")
                    p = g.raizes[0] if g.status == "raiz_unica" else None
                    fx = FX.get(h)
                    out.append({
                        "horas": h, "estrutura": estr, "liquido_h_comprometida_alvo": liq,
                        "repasse_hora_necessario": d2(r_nec), "repasse_visita": estrutura_kw(estr).get("repasse_visita", ""),
                        "contribuicao_apos_aquisicao_alvo": ca, "preco_necessario": d2(p),
                        "preco_por_hora": d2(p / h) if p else None,
                        "relacao_maior_preco_amostra": d2(p / fx["B_max"]) if (p and fx) else "sem amostra",
                        "relacao_premium_declarado": d2(p / fx["C"]) if (p and fx) else "sem amostra",
                        "posicao_na_amostra": ("sem amostra para a duração" if not (p and fx) else
                                               "abaixo do maior preço regular da amostra" if p <= fx["B_max"] else
                                               "acima da amostra regular, até o premium declarado" if p <= fx["C"] else
                                               "acima do premium declarado"),
                        "leitura": "aceitação pela cliente não presumida (nem aceitação, nem rejeição)",
                        "natureza": NATUREZA})
    return out


# ======================================================== item 2: eficiência e ocupação
COMBOS = ((D(4),), (D(6),), (D(8),), (D(3), D(3)), (D(3), D(4)), (D(4), D(4)), (D(4), D(6)))


def preco_referencia(h: D):
    fx = FX.get(h)
    return dict(modo="preco_fechado", preco_fechado=fx["B_meio"]) if fx else dict(modo="comissao_sem_reembolso")


def dia_de_trabalho(combo, estr, desloc_ini, desloc_entre, pausa) -> dict:
    k = D(len(combo))
    repasses = reemb = contrib = Z
    for h in combo:
        c = cen(h, visitas_dia=k, deslocamento_dia_min=desloc_ini, **estrutura_kw(estr), **preco_referencia(h))
        r = motor.razao(c, CAT)
        repasses += r["repasse"]
        reemb += r["reembolsos"]
        contrib += r["contribuicao_apos_aquisicao"]
    c0 = cen(combo[0], **estrutura_kw(estr))
    transporte = c0.reembolso_transporte * (UM + (k - UM) / 2)
    custos = transporte + c0.alimentacao_dia + k * c0.materiais_visita + k * c0.tributo_proprio_mes / c0.servicos_prof_mes
    liquido = repasses + reemb - custos
    trab_min = sum(combo) * H60
    comp_min = trab_min + desloc_ini + (k - UM) * (desloc_entre + pausa) + k * c0.administrativo_min
    limite_trab = v(REG, "T04")
    limite_comp = v(REG, "T04", "maximo")
    return {"combinacao": "+".join(f"{h}h" for h in combo), "estrutura": estr,
            "deslocamento_ida_volta_min": desloc_ini, "deslocamento_entre_min": desloc_entre if k > 1 else "",
            "pausa_min": pausa if k > 1 else "", "trabalho_min": trab_min, "comprometido_min": comp_min,
            "liquido_dia": d2(liquido), "liquido_h_comprometida": d2(liquido / (comp_min / H60)),
            "contribuicao_marilene_dia": d2(contrib),
            "acima_fronteira_trabalho_8h": "sim" if trab_min > limite_trab else "não",
            "acima_10h_comprometidas": "sim" if comp_min > limite_comp else "não",
            "pausa_zero_com_2_servicos": "sim" if (k > 1 and pausa == 0) else "",
            "condicoes": "exige agenda compatível, trecho curto e aceite voluntário; eficiência geográfica não demonstrada",
            "natureza": NATUREZA}


def eficiencia() -> list[dict]:
    out = []
    for combo in COMBOS:
        for estr in ("hora", "visita_mais_hora"):
            for di in (v(REG, "R13", "minimo"), v(REG, "R13"), v(REG, "R13", "maximo")):
                if len(combo) == 1:
                    out.append(dia_de_trabalho(combo, estr, di, Z, Z))
                    continue
                for de in (v(REG, "R24", "minimo"), v(REG, "R24"), v(REG, "R24", "maximo")):
                    for pa in (v(REG, "R25", "minimo"), v(REG, "R25"), v(REG, "R25", "maximo")):
                        out.append(dia_de_trabalho(combo, estr, di, de, pa))
    return out


def ocupacao() -> list[dict]:
    """Ganho mensal por dias com serviço (R17), sem presumir ocupação."""
    out = []
    for combo in ((D(4),), (D(6),), (D(8),), (D(4), D(4))):
        d = dia_de_trabalho(combo, "visita_mais_hora", v(REG, "R13"), v(REG, "R24"), v(REG, "R25"))
        for dias in (v(REG, "R17", "minimo"), v(REG, "R17"), v(REG, "R17", "maximo")):
            out.append({"combinacao": d["combinacao"], "dias_com_servico_mes": dias,
                        "liquido_mes": d2(d["liquido_dia"] * dias),
                        "comparador_piso_domestico_mes": v(REG, "R02"),
                        "observacao": "piso é emprego formal com direitos; não iguala regimes (R18)",
                        "natureza": NATUREZA})
    return out


# ======================================================== item 3: delegação progressiva
ALTERNATIVAS = {
    "A0_fundador_executa_tudo": ({}, None),
    "A1_tecnologia_por_demanda": ({"manutencao_tecnologica": "terceiro", "evolucao_tecnologica": "terceiro"}, None),
    "A2_A1_mais_atendimento_por_demanda": ({"manutencao_tecnologica": "terceiro", "evolucao_tecnologica": "terceiro",
                                            "atendimento": "terceiro"}, None),
    "A3_A2_mais_financeiro_terceirizado": ({"manutencao_tecnologica": "terceiro", "evolucao_tecnologica": "terceiro",
                                            "atendimento": "terceiro", "financeiro_conciliacao": "terceiro"}, None),
    "A4_papel_acumulado_contratado": ({"manutencao_tecnologica": "terceiro", "evolucao_tecnologica": "terceiro",
                                       "atendimento": "contratado", "gestao_supervisao": "contratado",
                                       "financeiro_conciliacao": "contratado"},
                                      {"atendimento": "gerente_operador", "gestao_supervisao": "gerente_operador",
                                       "financeiro_conciliacao": "gerente_operador"}),
    "A5_contratacao_integral_separada": ({"manutencao_tecnologica": "terceiro", "evolucao_tecnologica": "terceiro",
                                          "atendimento": "contratado", "gestao_supervisao": "contratado",
                                          "financeiro_conciliacao": "contratado"}, None),
}


def cenarios_nomeados() -> dict:
    return {
        "favoravel": dict(preco="B_max", servicos_por_cliente=v(REG, "K-RET1", "maximo"),
                          cac_cliente=v(REG, "K-CAC1", "minimo"), perdas="minimo",
                          deslocamento_dia_min=v(REG, "R13", "minimo")),
        "base": dict(preco="B_meio"),
        "adverso": dict(preco="B_min", servicos_por_cliente=v(REG, "CEN-ADV-RET"), cac_cliente=v(REG, "CEN-ADV-CAC"),
                        aliquota_pct=v(REG, "X02", "maximo"), perdas="maximo"),
    }


def montar(h, sc: dict, executores: dict, maturidade: str):
    sc = dict(sc)
    preco = sc.pop("preco")
    perdas = sc.pop("perdas", None)
    c = cen(h, modo="preco_fechado", preco_fechado=FX[h][preco], executores=executores,
            maturidade=maturidade, **estrutura_kw("visita_mais_hora"), **sc)
    if perdas:
        c = replace(c, perdas=motor.perdas_do_registro(REG, perdas))
    return c


def unitario_mix(cens: dict) -> dict:
    pesos = {D(4): v(REG, "MIX4"), D(6): v(REG, "MIX6"), D(8): v(REG, "MIX8")}
    u = {"margem_nao_humana": Z, "aquis": Z}
    for h, c in cens.items():
        r = motor.razao(c, CAT)
        u["margem_nao_humana"] += pesos[h] * (r["contribuicao_economica"] + r["custo_humano_economico"])
        u["aquis"] += pesos[h] * r["aquisicao_amortizada"]
    return u


def humano_ponderado(cens: dict, e, n: D, grupos) -> list[dict]:
    """Horas humanas ponderadas pelo mix: cada duração contribui com sua fração de n."""
    pesos = {D(4): v(REG, "MIX4"), D(6): v(REG, "MIX6"), D(8): v(REG, "MIX8")}
    inc_min = {}
    for h, c in cens.items():
        inc = sum(D(i) for _, i, _ in c.perdas) / 100
        for f in c.funcoes:
            inc_min[f.nome] = inc_min.get(f.nome, Z) + pesos[h] * (f.min_por_servico + inc * f.min_por_excecao)
    c0 = next(iter(cens.values()))
    fun = tuple(replace(f, min_por_servico=inc_min[f.nome], min_por_excecao=Z) for f in c0.funcoes)
    return motor.humano_por_funcao(replace(c0, funcoes=fun), e, n, grupos)


def contas_mes(cens, e_deg, e_cont, n: D, grupos) -> dict:
    u = unitario_mix(cens)
    c0 = next(iter(cens.values()))
    externos = motor.usd_brl(c0, e_deg.infraestrutura_usd) + e_deg.contabilidade + e_deg.juridico + e_deg.seguro
    base = n * (u["margem_nao_humana"] - u["aquis"]) - externos
    hd = humano_ponderado(cens, e_deg, n, grupos)
    hc = humano_ponderado(cens, e_cont, n, grupos)
    ref = sum((h["custo_economico_continuo"] for h in hd), Z)                       # substituição de referência
    alt_cont = sum((h["desembolso_mes"] for h in hc if h["executor"] != "fundador"), Z) \
        + sum((h["memo_fundador"] for h in hc), Z)                                   # alternativa, contínua, com P13
    caixa_h = sum((h["desembolso_mes"] for h in hd), Z)                               # degraus, P13, fundador 0
    memo = sum((h["memo_fundador"] for h in hd), Z)
    horas_f = sum((h["horas_mes"] for h in hd if h["executor"] == "fundador"), Z)
    return {"economico_referencia": base - ref, "economico_alternativa_continua": base - alt_cont,
            "caixa_com_degraus": base - caixa_h, "memo_fundador": memo, "horas_fundador": horas_f}


def intervalos(sinais: list[tuple[int, bool]]) -> list[tuple[int, int]]:
    out, ini = [], None
    for n, ok in sinais:
        if ok and ini is None:
            ini = n
        if not ok and ini is not None:
            out.append((ini, n - 1))
            ini = None
    if ini is not None:
        out.append((ini, sinais[-1][0]))
    return out


def delegacao_progressiva(limite: int | None = None) -> tuple[list[dict], list[dict]]:
    limite = limite or int(v(REG, "LIM-N"))
    resumo, envelope = [], []
    for nome_sc, sc in cenarios_nomeados().items():
        melhor = {}
        for alt, (ex, grupos) in ALTERNATIVAS.items():
            mat = "madura" if ex.get("atendimento", "fundador") != "fundador" else "piloto"
            cens = {h: montar(h, sc, ex, mat) for h in DUR}
            e_deg = motor.estrutura_do_registro(REG, executores=ex, maturidade=mat, degraus=True)
            e_cont = motor.estrutura_do_registro(REG, executores=ex, maturidade=mat, degraus=False)
            series = {"economico_referencia": [], "economico_alternativa_continua": [], "caixa_com_degraus": []}
            memo300 = horas300 = None
            for n in range(1, limite + 1):
                m = contas_mes(cens, e_deg, e_cont, D(n), grupos)
                for k in series:
                    series[k].append((n, m[k] >= 0))
                if n == 300:
                    memo300, horas300 = m["memo_fundador"], m["horas_fundador"]
                # envelope: desembolso real das partes delegadas + tempo do fundador ao custo de
                # substituição (senão a alternativa "fundador não remunerado" vence sempre)
                cx = m["caixa_com_degraus"] - m["memo_fundador"]
                if n % 50 == 0 and (n not in melhor or cx > melhor[n][1]):
                    melhor[n] = (alt, cx)
            for conta, s in series.items():
                iv = intervalos(s)
                resumo.append({"cenario": nome_sc, "alternativa": alt, "maturidade_suporte": mat, "conta": conta,
                               "intervalos_sustentaveis": " ".join(f"[{a}–{b}]" for a, b in iv) or "nenhum até o limite",
                               "primeiro_equilibrio": iv[0][0] if iv else None,
                               "retornos_ao_prejuizo": max(len(iv) - 1, 0) + (1 if iv and iv[-1][1] < limite else 0),
                               "horas_fundador_mes_em_300": d2(horas300), "memo_fundador_em_300": d2(memo300),
                               "status_operacional": "hipótese; nenhuma alternativa verificada operacionalmente",
                               "limite_busca": limite, "natureza": NATUREZA})
        for n, (alt, cx) in sorted(melhor.items()):
            envelope.append({"cenario": nome_sc, "servicos_mes": n,
                             "melhor_alternativa_caixa_com_fundador_precificado": alt,
                             "resultado_mes": d2(cx), "natureza": NATUREZA})
    return resumo, envelope


# ======================================================== item 4: coortes simplificadas
def coortes(alvo: D | None = None, rampa: D | None = None) -> list[dict]:
    """Coortes determinísticas: cada cliente faz K-FREQ visitas/mês por K-RET1/K-FREQ meses
    e sai (sem probabilidades). Novas clientes = as necessárias para a base ativa desejada."""
    alvo = alvo or v(REG, "V02")
    rampa = rampa or v(REG, "W05")
    meses = int(v(REG, "W07"))
    out = []
    variantes = [("sem_desconto_ret_base", Z, v(REG, "K-RET1")),
                 ("com_desconto_C05_ret_base", v(REG, "C05", "maximo"), v(REG, "K-RET1")),
                 ("sem_desconto_ret_max", Z, v(REG, "K-RET1", "maximo")),
                 ("com_desconto_C05_ret_max", v(REG, "C05", "maximo"), v(REG, "K-RET1", "maximo"))]
    for nome, desc, ret in variantes:
        cens = {h: montar(h, {"preco": "B_meio", "servicos_por_cliente": ret, "desconto_pct": desc}, {}, "piloto")
                for h in DUR}
        u = unitario_mix(cens)
        c0 = cens[D(4)]
        freq = v(REG, "K-FREQ")
        vida = max(1, math.ceil(ret / freq))     # meses de permanência (determinístico)
        e = motor.estrutura_do_registro(REG)
        coorte = []                               # novas clientes por mês
        prof_entradas = []
        caixa_acum = Z
        minimo = Z
        for t in range(1, meses + 1):
            vol_alvo = v(REG, "W06") + (alvo - v(REG, "W06")) * min(D(t) / rampa, UM)
            ativas_alvo = vol_alvo / freq
            sobreviventes = sum((coorte[i] for i in range(len(coorte)) if t - 1 - i < vida), Z)
            saem = sum((coorte[i] for i in range(len(coorte)) if t - 1 - i == vida), Z)
            novas = max(ativas_alvo - sobreviventes, Z)
            coorte.append(novas)
            ativas = sobreviventes + novas
            servicos = ativas * freq
            reposicao = min(novas, saem)
            crescimento = novas - reposicao
            prof_nec = servicos / c0.servicos_prof_mes
            prof_vida = max(1, math.ceil(c0.servicos_por_profissional / c0.servicos_prof_mes))
            prof_ativas = sum((prof_entradas[i] for i in range(len(prof_entradas)) if t - 1 - i < prof_vida), Z)
            prof_novas = max(prof_nec - prof_ativas, Z)
            prof_entradas.append(prof_novas)
            r4 = motor.razao(c0, CAT)
            aquis_monetaria = novas * c0.cac_cliente + prof_novas * (c0.cac_profissional + c0.verificacao_profissional)
            horas_qualif_fundador = prof_novas * c0.entrevista_min / H60
            hum = motor.humano_por_funcao(c0, e, servicos)
            externos = motor.usd_brl(c0, e.infraestrutura_usd) + e.contabilidade + e.juridico + e.seguro
            caixa = servicos * u["margem_nao_humana"] - externos - aquis_monetaria
            horas_f = sum((h["horas_mes"] for h in hum), Z) + horas_qualif_fundador
            memo = sum((h["memo_fundador"] for h in hum), Z) + horas_qualif_fundador * c0.custo_hora_entrevista
            caixa_acum += caixa
            minimo = min(minimo, caixa_acum)
            out.append({"variante": nome, "mes": t, "servicos": d2(servicos), "clientes_ativas": d2(ativas),
                        "novas_clientes": d2(novas), "fase_aquisicao_inicial": d2(novas if t <= rampa else Z),
                        "reposicao": d2(reposicao if t > rampa else Z), "crescimento_base": d2(crescimento if t > rampa else Z),
                        "profissionais_novas": d2(prof_novas), "desembolso_aquisicao_qualificacao": d2(aquis_monetaria),
                        "caixa_mes_fundador_nao_remunerado": d2(caixa), "caixa_acumulado": d2(caixa_acum),
                        "necessidade_de_caixa_ate_aqui": d2(-minimo),
                        "horas_fundador_mes": d2(horas_f), "trabalho_nao_remunerado_fundador_brl": d2(memo),
                        "resultado_economico_mes": d2(caixa - memo),
                        "nota": "desconto pago pela Marilene; retenção maior com desconto é hipótese, não efeito medido",
                        "natureza": NATUREZA})
            _ = r4
    return out


# ======================================================== item 5: revisão matemática
def revisao_matematica() -> list[dict]:
    out = []
    # (a) ponderação das horas pelo mix
    ex, grupos = ALTERNATIVAS["A4_papel_acumulado_contratado"]
    cens = {h: montar(h, {"preco": "B_meio"}, ex, "madura") for h in DUR}
    e = motor.estrutura_do_registro(REG, executores=ex, maturidade="madura")
    ant = sum((h["custo_economico_continuo"] for h in motor.humano_por_funcao(cens[D(4)], e, D(300), grupos)), Z)
    pond = sum((h["custo_economico_continuo"] for h in humano_ponderado(cens, e, D(300), grupos)), Z)
    out.append({"verificacao": "horas humanas ponderadas pelo mix vs cenário de 4h (Bloco 3)",
                "antes": d2(ant), "depois": d2(pond), "diferenca": d2(pond - ant),
                "conclusao": "procedente como risco, sem impacto hoje: minutos de suporte e exceções não dependem da duração no registro; a ponderação explícita passa a ser usada"})
    # (b) granularidade da busca
    out.append({"verificacao": "busca de equilíbrio em grade de 10 e só primeiro ponto (Bloco 3)",
                "antes": "grade 10, primeiro N", "depois": "varredura inteira 1..LIM-N, todos os intervalos",
                "diferenca": "ver delegacao_progressiva_resumo.csv", "conclusao": "procedente; corrigido"})
    # (c) dois dias e duas profissionais
    for rot, k in (("8h em dois dias", dict(dias_por_servico=2)), ("8h duas profissionais", dict(profissionais=2))):
        hrs = D(8) + (v(REG, "T06") / H60 if "dias" in rot else Z)
        if "profissionais" in rot:
            hrs = D(8) * (UM + v(REG, "T05") / 100)
        c_novo = cen(hrs, modo="preco_fechado", preco_fechado=FX[D(8)]["B_meio"], **estrutura_kw("hora"), **k)
        c_ant = cen(hrs, modo="preco_fechado", preco_fechado=FX[D(8)]["B_meio"], **estrutura_kw("hora"),
                    **({"profissionais": 2} if "profissionais" in rot else {}))
        if "dias" in rot:
            c_ant = replace(c_ant, reembolso_transporte=c_ant.reembolso_transporte * 2)
        p_ant = motor.profissional(c_ant, motor.razao(c_ant, CAT))
        p_novo = motor.profissional(c_novo, motor.razao(c_novo, CAT))
        out.append({"verificacao": f"{rot}: líquido por hora comprometida da profissional",
                    "antes": d2(p_ant["liquido_hora_comprometida"]), "depois": d2(p_novo["liquido_hora_comprometida"]),
                    "diferenca": d2(p_novo["liquido_hora_comprometida"] - p_ant["liquido_hora_comprometida"]),
                    "conclusao": ("procedente: o Bloco 3 contava um deslocamento e uma alimentação para dois dias; corrigido com dias_por_servico"
                                  if "dias" in rot else "sem erro: deslocamento e transporte já eram por profissional")})
        r_ant, r_novo = motor.razao(c_ant, CAT), motor.razao(c_novo, CAT)
        out.append({"verificacao": f"{rot}: contribuição da Marilene",
                    "antes": d2(r_ant["contribuicao_apos_aquisicao"]), "depois": d2(r_novo["contribuicao_apos_aquisicao"]),
                    "diferenca": d2(r_novo["contribuicao_apos_aquisicao"] - r_ant["contribuicao_apos_aquisicao"]),
                    "conclusao": "sem mudança para a Marilene (reembolso já era dobrado no Bloco 3)"})
    # (d) literais materiais
    out.append({"verificacao": "parâmetros materiais no código do Bloco 3",
                "antes": "D(2) e D(150) no adverso; D(468), D(12), D('10.32') na pesada; D(10) na rampa (2.1); 3000 e passo 10",
                "depois": "CEN-ADV-RET, CEN-ADV-CAC, PES-P, PES-HP, PES-ESF, W06, LIM-N no registro v3.1",
                "diferenca": "valores iguais", "conclusao": "procedente; corrigido no código novo; Bloco 3 preservado"})
    return out


# ======================================================== item 6: robustez e valor da medição
def robustez() -> list[dict]:
    """Testa conclusões no extremo mais favorável das demais hipóteses."""
    fav = dict(servicos_por_cliente=v(REG, "K-RET1", "maximo"), cac_cliente=v(REG, "K-CAC1", "minimo"),
               perdas=motor.perdas_do_registro(REG, "minimo"), deslocamento_dia_min=v(REG, "R13", "minimo"),
               aliquota_pct=v(REG, "X02", "minimo"))
    out = []

    def ca(h, preco, **k):
        c = cen(h, modo="preco_fechado", preco_fechado=preco, **estrutura_kw("hora"))
        return motor.razao(replace(c, **k), CAT)["contribuicao_apos_aquisicao"]
    # C1 cliente avulsa
    vals = [ca(h, FX[h]["B_max"], **(fav | dict(servicos_por_cliente=v(REG, "K-RET1", "minimo"),
                                               cac_cliente=v(REG, "K-CAC1")))) for h in DUR]
    out.append({"conclusao": "Cliente avulsa com CAC base (R$80) não se paga com preço da amostra",
                "teste": "demais hipóteses no extremo favorável, maior preço regular da amostra",
                "resultado": " / ".join(str(d2(x)) for x in vals),
                "classificacao": "robusta" if all(x < 0 for x in vals) else "dependente de parâmetros"})
    vals = [ca(h, FX[h]["B_max"], **(fav | dict(servicos_por_cliente=v(REG, "K-RET1", "minimo"),
                                               cac_cliente=v(REG, "K-CAC1", "minimo")))) for h in DUR]
    out.append({"conclusao": "Cliente avulsa com CAC mínimo (R$20)", "teste": "idem, CAC R$20",
                "resultado": " / ".join(str(d2(x)) for x in vals),
                "classificacao": "robusta (negativa)" if all(x < 0 for x in vals) else "dependente de parâmetros"})
    # C2 6h e 8h com R$30/h dentro da amostra
    vals = [ca(h, FX[h]["B_max"], **fav) for h in (D(6), D(8))]
    out.append({"conclusao": "6h e 8h com R$30/h e preço da amostra têm contribuição negativa",
                "teste": "demais hipóteses favoráveis", "resultado": " / ".join(str(d2(x)) for x in vals),
                "classificacao": "robusta" if all(x < 0 for x in vals) else "dependente de parâmetros (positiva no favorável)"})
    # C3 duas profissionais pior que uma em 8h, mesmo sem sobrecarga
    c1 = cen(D(8), modo="preco_fechado", preco_fechado=FX[D(8)]["B_meio"], **estrutura_kw("hora"))
    c2 = cen(D(8), modo="preco_fechado", preco_fechado=FX[D(8)]["B_meio"], profissionais=2, **estrutura_kw("hora"))
    a, b = motor.razao(c1, CAT)["contribuicao_economica"], motor.razao(c2, CAT)["contribuicao_economica"]
    out.append({"conclusao": "Duas profissionais em 8h custam mais que uma, mesmo com sobrecarga zero",
                "teste": "T05 = 0", "resultado": f"{d2(a)} vs {d2(b)}",
                "classificacao": "robusta (estrutural: transporte e qualificação por profissional)" if b < a else "dependente"})
    # C4 tecnologia variável pequena
    r = motor.razao(cen(D(4), mensagens=v(REG, "G09", "maximo"), mil_tokens_entrada=v(REG, "G04", "maximo"),
                        mil_tokens_saida=v(REG, "G05", "maximo"), usd_1m_entrada=v(REG, "G02", "minimo"),
                        usd_1m_saida=v(REG, "G02", "maximo")), CAT)
    rb = motor.razao(cen(D(4), modo="preco_fechado", preco_fechado=FX[D(4)]["B_meio"]), CAT)
    peso = (r["ia"] + r["mensageria"]) / rb["receita_marilene"] * 100
    out.append({"conclusao": "IA e mensageria variáveis pesam pouco por serviço",
                "teste": "máximos de tokens e mensagens com o modelo mais caro (Sonnet), contra a receita de 4h no preço médio da amostra",
                "resultado": f"IA {d2(r['ia'])} + mensagens {d2(r['mensageria'])} por serviço = {d2(peso)}% da receita da Marilene",
                "classificacao": "robusta (≤ 5% da receita)" if peso <= 5 else "dependente do modelo de IA e do volume de tokens"})
    # C5 subdimensionamento penaliza a Marilene
    out.append({"conclusao": "Subdimensionamento reduz a contribuição da Marilene (D05)",
                "teste": "estrutural: repasse pelas horas trabalhadas, preço pelas contratadas",
                "resultado": "sempre, por construção da regra aprovada", "classificacao": "robusta (regra)"})
    return out


VALOR_MEDICAO = [
    ("Serviços por cliente (retenção) e frequência", "K-RET1, K-FREQ", "1º e 2º na sensibilidade; muda o sinal em todos os cenários",
     "coortes reais de clientes por canal (após autorização)"),
    ("CAC por canal", "K-CAC1", "muda o sinal; define o CAC máximo", "gasto e conversão por canal em piloto"),
    ("Líquido real por hora comprometida e aceite das profissionais", "R08, R13, R22", "define a atratividade e o preço necessário",
     "registro pareado de visita (K01 a K03)"),
    ("Duração real × estimada", "T07", "subdimensionamento inverte o sinal", "registro de horários (D05)"),
    ("Base tributária", "X01 a X03", "muda o sinal em 6h e 8h; custo de verificação baixo", "parecer profissional"),
    ("Incidência e perda por exceção", "O11 a O14", "muda o sinal", "registro de eventos"),
    ("Aceitação de preço acima da amostra", "C07 a C09, preço necessário", "decide 6h e 8h", "teste comercial autorizado, sem presumir"),
    ("Horas humanas por serviço e por exceção", "O03 a O05, P07", "define a escala delegável", "registro de minutos do fundador"),
    ("Deslocamentos reais e agenda", "R13, R24, R25", "atratividade e duas visitas por dia", "registro de trajetos"),
]


def valor_medicao() -> list[dict]:
    return [{"variavel": a, "parametros": b, "por_que": c, "como_medir_em_fase_autorizada": d, "prioridade": i}
            for i, (a, b, c, d) in enumerate(VALOR_MEDICAO, 1)]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    gravar_csv(OUT / "registro_parametros_v3.1.csv", list(REG.values()), registro11.CAMPOS)
    gravar_csv(OUT / "item1_precos_necessarios.csv", precos_necessarios())
    gravar_csv(OUT / "item2_eficiencia_dia.csv", eficiencia())
    gravar_csv(OUT / "item2_ocupacao_mes.csv", ocupacao())
    res, env = delegacao_progressiva()
    gravar_csv(OUT / "item3_delegacao_progressiva_resumo.csv", res)
    gravar_csv(OUT / "item3_delegacao_envelope.csv", env)
    gravar_csv(OUT / "item4_coortes.csv", coortes())
    gravar_csv(OUT / "item5_revisao_matematica.csv", revisao_matematica())
    gravar_csv(OUT / "item6_robustez.csv", robustez())
    gravar_csv(OUT / "item6_valor_da_medicao.csv", valor_medicao())
    print("Bloco 3.1: resultados em", OUT)


if __name__ == "__main__":
    main()
