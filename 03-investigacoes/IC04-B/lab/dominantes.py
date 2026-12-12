"""Triagem preliminar de variáveis potencialmente dominantes (Bloco 1).

Uma variável por vez, do mínimo ao máximo do registro, em torno de um ponto
ilustrativo H. Mede a amplitude da contribuição econômica por serviço (após
aquisição) e do resultado mensal delegável numa grade de volume (V01 base).

ATENÇÃO: é teste de estrutura do modelo, não resultado econômico. O ponto
ilustrativo não é preço, repasse nem taxa propostos. Bloco 3 refaz com rigor.
"""
from __future__ import annotations

from dataclasses import replace
from decimal import Decimal as D

from fluxos import Estrutura, Servico, mensal, razao
from registro import valor

# variável do Servico/Estrutura -> (id do registro, objeto)
VARIAVEIS = [
    ("repasse_hora", "R08", "s"), ("taxa_pct", "M01", "s"), ("pix_participacao", "F08", "s"),
    ("perda_contestacao_pct", "F09", "s"), ("mensagens_faturaveis", "G09", "s"),
    ("mil_tokens_entrada", "G04", "s"), ("cambio", "G12", "s"), ("suporte_min", "O03", "s"),
    ("excecao_pct", "O01", "s"), ("perda_excecao", "O02", "s"), ("aliquota_pct", "X02", "s"),
    ("cac_cliente", "K-CAC1", "s"), ("servicos_por_cliente", "K-RET1", "s"),
    ("cac_profissional", "K-CAC2", "s"), ("tecnologia_usd", "G10", "e"),
    ("manutencao_h", "G11", "e"), ("gestao_h", "P07", "e"), ("custo_hora_gestao", "P06", "e"),
    ("custo_hora_tecnico", "P05", "e"),
]


def ponto_ilustrativo(reg) -> tuple[Servico, Estrutura]:
    s = Servico()
    for campo, pid, obj in VARIAVEIS:
        if obj == "s":
            s = replace(s, **{campo: valor(reg, pid)})
    # custo da hora de suporte = salário SAC × multiplicador ÷ horas produtivas [I/H]
    s = replace(s, custo_hora_suporte=valor(reg, "P01") * valor(reg, "P03") / valor(reg, "P04"))
    e = Estrutura()
    for campo, pid, obj in VARIAVEIS:
        if obj == "e":
            e = replace(e, **{campo: valor(reg, pid)})
    return s, e


def triagem(reg, servicos_mes: D | None = None) -> list[dict]:
    s0, e0 = ponto_ilustrativo(reg)
    n = servicos_mes or valor(reg, "V01")
    base_c = razao(s0)["contribuicao_apos_aquisicao"]
    base_m = mensal(s0, e0, n)["resultado_economico_delegavel"]
    out = []
    cenarios_trib = [("base_tributaria:T-B", replace(s0, base_tributaria="T-B"), e0)]
    for campo, pid, obj in VARIAVEIS:
        vals = {}
        for ponto in ("minimo", "maximo"):
            v = valor(reg, pid, ponto)
            s, e = (replace(s0, **{campo: v}), e0) if obj == "s" else (s0, replace(e0, **{campo: v}))
            vals[ponto] = (razao(s)["contribuicao_apos_aquisicao"],
                           mensal(s, e, n)["resultado_economico_delegavel"])
        out.append(_linha(pid, campo, reg[pid]["unidade"], valor(reg, pid, "minimo"),
                          valor(reg, pid, "maximo"), vals, base_c, base_m))
    # preço fechado (posicionamento B, C08) e erro de dimensionamento sob preço fechado (T07):
    # a Marilene paga as horas a mais quando subdimensiona (não transfere à cliente nem à
    # profissional) e mantém o pagamento integral no término antecipado (D05).
    pf = replace(s0, modo_receita="preco_fechado", preco_fechado=valor(reg, "C08"))
    for pid, rot, smin, smax in [
        ("C08", "preco_fechado (modo preço fechado)",
         replace(pf, preco_fechado=valor(reg, "C08", "minimo")),
         replace(pf, preco_fechado=valor(reg, "C08", "maximo"))),
        ("T07", "erro de dimensionamento sob preço fechado C08 base",
         replace(pf, horas_profissional=pf.horas_profissional * max(valor(reg, "T07", "minimo"), D(1))),
         replace(pf, horas_profissional=pf.horas_profissional * max(valor(reg, "T07", "maximo"), D(1)))),
    ]:
        bc = razao(pf)["contribuicao_apos_aquisicao"]
        bm = mensal(pf, e0, n)["resultado_economico_delegavel"]
        vals = {"minimo": (razao(smin)["contribuicao_apos_aquisicao"], mensal(smin, e0, n)["resultado_economico_delegavel"]),
                "maximo": (razao(smax)["contribuicao_apos_aquisicao"], mensal(smax, e0, n)["resultado_economico_delegavel"])}
        out.append(_linha(pid, rot, reg[pid]["unidade"], valor(reg, pid, "minimo"),
                          valor(reg, pid, "maximo"), vals, bc, bm))
    for rot, s, e in cenarios_trib:
        c = razao(s)["contribuicao_apos_aquisicao"]
        m = mensal(s, e, n)["resultado_economico_delegavel"]
        out.append(_linha("X03", rot, "categoria", "T-A", "T-B",
                          {"minimo": (base_c, base_m), "maximo": (c, m)}, base_c, base_m))
    for i, x in enumerate(sorted(out, key=lambda x: -abs(D(x["amplitude_resultado_mensal"]))), 1):
        x["posicao_resultado_mensal"] = i
    out.sort(key=lambda x: -abs(D(x["amplitude_contribuicao_servico"])))
    for i, x in enumerate(out, 1):
        x["posicao"] = i
    return out


def _linha(pid, campo, unid, vmin, vmax, vals, base_c, base_m):
    cmin, mmin = vals["minimo"]
    cmax, mmax = vals["maximo"]
    return {
        "posicao": 0, "posicao_resultado_mensal": 0, "parametro": pid, "variavel": campo, "unidade": unid,
        "valor_min": vmin, "valor_max": vmax,
        "contrib_servico_no_min": round(cmin, 2), "contrib_servico_no_max": round(cmax, 2),
        "contrib_servico_base": round(base_c, 2),
        "amplitude_contribuicao_servico": round(abs(cmax - cmin), 2),
        "muda_sinal_contribuicao": "sim" if (cmin > 0) != (cmax > 0) else "não",
        "resultado_mensal_no_min": round(mmin, 2), "resultado_mensal_no_max": round(mmax, 2),
        "amplitude_resultado_mensal": round(abs(mmax - mmin), 2),
        "classe": "H", "aviso": "triagem de estrutura em ponto ilustrativo, não resultado",
    }
