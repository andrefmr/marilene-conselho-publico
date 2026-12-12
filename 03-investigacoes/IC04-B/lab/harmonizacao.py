"""Harmonização de unidades e ponte entre o esforço da IC03 e as durações e
preços de tela da IC04-A.

Tudo aqui é [I] (cálculo sobre dados F/D/H). Preço de tela não é preço final;
duração de tela não é duração executada; esforço da IC03 é hipótese dos autores.
"""
from __future__ import annotations

import re
from decimal import Decimal
from pathlib import Path

from comum import SUB_IC03_V11, SUB_IC04A, ler_csv, num

# Unidades canônicas e conversões usadas pelo laboratório
UNIDADES = [
    {"unidade": "min", "canonica": "min", "conversao": "1", "observacao": "tempo em minutos inteiros ou decimais"},
    {"unidade": "h", "canonica": "min", "conversao": "× 60", "observacao": ""},
    {"unidade": "bloco", "canonica": "min", "conversao": "× 30", "observacao": "bloco comercial de 30 min (IC03 P-11), piso 3h"},
    {"unidade": "hora trabalhada", "canonica": "h", "conversao": "horas do bloco contratado", "observacao": "D05: término antecipado com escopo e qualidade não reduz a remuneração"},
    {"unidade": "hora comprometida", "canonica": "h", "conversao": "trabalhada + deslocamento rateado + administrativo/espera", "observacao": "sempre ≥ hora trabalhada"},
    {"unidade": "horas-profissional", "canonica": "h", "conversao": "duração × profissionais × (1 + sobrecarga)", "observacao": "duas profissionais não dividem o tempo pela metade (T05)"},
    {"unidade": "serviço", "canonica": "serviço concluído", "conversao": "1 visita concluída (ou conjunto de visitas de um pedido)", "observacao": "tentativa ≠ serviço concluído"},
    {"unidade": "mês", "canonica": "mês", "conversao": "52/12 = 4,333 semanas", "observacao": ""},
    {"unidade": "profissional ativa", "canonica": "profissional-mês", "conversao": "profissional com ao menos um repasse no mês", "observacao": "base de F06"},
    {"unidade": "repasse", "canonica": "lote", "conversao": "serviços do período ÷ repasses", "observacao": "F07 incide por lote, não por serviço"},
    {"unidade": "mensagem", "canonica": "mensagem entregue faturável", "conversao": "após franquia G08", "observacao": "recebidas não são cobradas"},
    {"unidade": "token", "canonica": "1M tokens", "conversao": "÷ 1.000.000", "observacao": "entrada e saída separadas"},
    {"unidade": "USD", "canonica": "BRL", "conversao": "× câmbio × (1 + spread) × (1 + IOF)", "observacao": "três campos separados (G12 a G14)"},
    {"unidade": "%", "canonica": "fração", "conversao": "÷ 100", "observacao": "3.99 = 3,99% (regra da IC04-A)"},
]

PERFIS_IC03 = {"P01": 30, "P02": 45, "P03": 65, "P04": 90, "P05": 120, "P06": 150, "P07": 200}


def horas(texto: str):
    """'3h', '4h30', '5 horas', '4 h', '6h15' -> Decimal(h). Recusa 'opção máxima'."""
    if not texto or "máxima" in texto:
        return None
    m = re.match(r"\s*(\d+)\s*(?:h|horas)\s*(\d{1,2})?", texto)
    if not m:
        return None
    return Decimal(m.group(1)) + (Decimal(m.group(2)) / 60 if m.group(2) else 0)


def minutos_texto(texto: str):
    m = re.match(r"\s*(\d+)h\s*(\d+)\s*min", texto or "")
    return Decimal(m.group(1)) * 60 + Decimal(m.group(2)) if m else None


def ofertas_tela(ent: Path) -> list[dict]:
    """Linhas de mercado da coleta de SP com preço e duração de tela legíveis."""
    out = []
    for x in ler_csv(ent / SUB_IC04A / "03a-mercado-sp-reaproveitado.csv"):
        preco = num(x["preco_exibido_brl"]) if "partir" not in x["preco_exibido_brl"] else None
        h = horas(x["duracao_relogio_bloco_exibido"])
        prof = x["profissionais"] if x["profissionais"] in ("1", "2") else ""
        out.append({
            "plataforma": x["plataforma"], "modalidade": x["modalidade"],
            "m2": x["area_perfil_m2"],
            "config": f"{x['quartos_perfil']}q{x['banheiros_perfil']}b{x['lavabos_perfil']}L",
            "horas_tela": h, "profissionais": prof, "preco_tela": preco,
            "tempo_estimado_min": minutos_texto(x["tempo_estimado_exibido"]),
            "preco_a_partir_de": "sim" if "partir" in x["preco_exibido_brl"] else "",
            "condicao": x["taxas_descontos"][:80],
        })
    return out


def estrutura_preco(ofertas: list[dict]) -> list[dict]:
    """Ajuste preço = fixo + marginal × horas, por fornecedor (convencional, 1 profissional
    ou não informado), com pares (horas, preço) distintos. [I]"""
    pares = {}
    for o in ofertas:
        if not o["modalidade"].startswith("Convencional") or "teste" in o["modalidade"]:
            continue
        if o["profissionais"] == "2" or o["preco_tela"] is None or o["horas_tela"] is None:
            continue
        pares.setdefault(o["plataforma"], set()).add((o["horas_tela"], o["preco_tela"]))
    out = []
    for plat, s in sorted(pares.items()):
        pts = sorted(s)
        if len({h for h, _ in pts}) < 2:
            continue
        n = Decimal(len(pts))
        mx = sum(h for h, _ in pts) / n
        my = sum(p for _, p in pts) / n
        sxx = sum((h - mx) ** 2 for h, _ in pts)
        sxy = sum((h - mx) * (p - my) for h, p in pts)
        b = sxy / sxx
        a = my - b * mx
        res = max(abs(p - (a + b * h)) for h, p in pts)
        out.append({"plataforma": plat, "n_pares": len(pts),
                    "horas": " ".join(str(h.normalize()) for h, _ in pts),
                    "fixo_implicito_brl": round(a, 2), "marginal_brl_h": round(b, 2),
                    "residuo_max_brl": round(res, 2),
                    "preco_4h_ajustado": round(a + 4 * b, 2),
                    "preco_8h_ajustado": round(a + 8 * b, 2),
                    "classe": "I",
                    "aviso": "preço de tela; poucas observações; não é custo nem repasse"})
    return out


def ponte_esforco(ent: Path, ofertas: list[dict]) -> list[dict]:
    """Para P01–P07: esforço IC03 (menor/intermediário/maior) × duração e preço de tela."""
    esf = ler_csv(ent / SUB_IC03_V11 / "resultados-v1.1/ic04/cenarios_esforco.csv", delim=",", bom=False)
    mod_map = {"convencional": "Convencional", "pesada": "Pesada", "pre_mudanca": "Pré-mudança"}
    out = []
    for e in esf:
        if e["cenario"] not in PERFIS_IC03 or e["frequencia"] != "avulsa":
            continue
        m2 = str(PERFIS_IC03[e["cenario"]])
        mod = mod_map[e["modalidade"]]
        e_min = num(e["esforco_menor_min"])
        e_int = num(e["esforco_intermediario_min"])
        e_max = num(e["esforco_maior_min"])
        for o in ofertas:
            if o["m2"] != m2 or not o["modalidade"].startswith(mod) or "teste" in o["modalidade"]:
                continue
            if o["horas_tela"] is None:
                continue
            nprof = Decimal(o["profissionais"]) if o["profissionais"] else Decimal(1)
            hp = o["horas_tela"] * nprof
            out.append({
                "cenario_ic03": e["cenario"], "m2": m2, "config_ic03": e["config"],
                "config_mercado": o["config"],
                "config_igual": "sim" if e["config"] == o["config"] else "não",
                "modalidade": e["modalidade"], "plataforma": o["plataforma"],
                "horas_tela": o["horas_tela"].normalize(),
                "profissionais_tela": o["profissionais"] or "não informado",
                "horas_profissional_tela": hp.normalize(),
                "preco_tela": o["preco_tela"],
                "brl_por_hora_profissional_tela": round(o["preco_tela"] / hp, 2) if o["preco_tela"] else None,
                "esforco_ic03_menor_h": round(e_min / 60, 2) if e_min else None,
                "esforco_ic03_intermediario_h": round(e_int / 60, 2) if e_int else None,
                "esforco_ic03_maior_h": round(e_max / 60, 2) if e_max else None,
                "tela_sobre_intermediario": round(hp * 60 / e_int, 2) if e_int else None,
                "tela_dentro_da_faixa_ic03": ("" if not (e_min and e_max) else
                                              "abaixo" if hp * 60 < e_min else
                                              "acima" if hp * 60 > e_max else "dentro"),
                "donamaid_tempo_estimado_h": round(o["tempo_estimado_min"] / 60, 2) if o["tempo_estimado_min"] else None,
                "aviso": "circular: CLA02-D é a fórmula da Donamaid" if o["plataforma"] == "Donamaid" else "",
            })
    return out
