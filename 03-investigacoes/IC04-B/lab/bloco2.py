"""Bloco 2 da IC04-B: B01 remuneração, B02 preços, B03 monetização, B04 custos.

Uso: python3 -I lab/bloco2.py   (lê config/parametros-v2.csv e resultados do Bloco 1)
Saídas em resultados/bloco2/. Pontos e grades são cenários H, não propostas.
"""
from __future__ import annotations

import csv
import statistics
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

OUT = RESULTADOS / "bloco2"
REG = registro11.carregar(CONFIG / "parametros-v2.1.csv")  # v2.1 = v2 + hipóteses antes no código (valores iguais)
CAT = pagamentos.catalogo(REG)
DURACOES = (D(3), D(4), D(6), D(8))
Z = D(0)


def d2(x):
    return round(x, 2) if isinstance(x, D) else x


def cen(h, **k):
    return motor.cenario_do_registro(REG, D(h), **k)


# ------------------------------------------------------------------ B02 preços comparáveis
def ofertas_convencionais() -> list[dict]:
    with open(RESULTADOS / "ofertas_tela_harmonizadas.csv", encoding="utf-8") as f:
        linhas = list(csv.DictReader(f, delimiter=";"))
    vistos, out = set(), []
    for x in linhas:
        if not x["modalidade"].startswith("Convencional") or "teste" in x["modalidade"]:
            continue
        if not x["preco_tela"] or not x["horas_tela"] or x["profissionais"] == "2":
            continue
        chave = (x["plataforma"], x["horas_tela"], x["preco_tela"])
        if chave in vistos:
            continue
        vistos.add(chave)
        out.append({"plataforma": x["plataforma"], "horas": D(x["horas_tela"]), "preco": D(x["preco_tela"]),
                    "perfil_m2": x["m2"], "condicao": x["condicao"],
                    "promocao_exibida": "sim" if "Promoção" in x["condicao"] else ""})
    return out


def posicionamentos(ofertas) -> list[dict]:
    """Por duração: A = menor preço regular de tela; B = da mediana ao maior preço de
    plataforma/agência (diretriz aprovada, faixa de exploração); C = premium declarado (D)."""
    premium = {D(4): v(REG, "C09"), D(6): v(REG, "C09b"), D(8): v(REG, "C09c")}
    out = []
    for h in sorted({o["horas"] for o in ofertas}):
        ps = sorted(o["preco"] for o in ofertas if o["horas"] == h)
        if len(ps) < 3:
            continue
        med = D(str(statistics.median(ps)))
        out.append({"horas": h, "n_ofertas": len(ps), "precos": " ".join(str(p) for p in ps),
                    "A_menor_preco": ps[0], "B_min": med, "B_max": ps[-1], "B_meio": (med + ps[-1]) / 2,
                    "C_premium_declarado": premium.get(h), "classe": "I (A, B) / D (C)",
                    "aviso": "preço de tela, escopos e perfis não idênticos; B é diretriz [P], faixa não é preço"})
    return out


# ------------------------------------------------------------------ B01 remuneração
def remuneracao(pos) -> list[dict]:
    out = []
    preco_b = {p["horas"]: p["B_meio"] for p in pos}
    passo = (v(REG, "R08", "maximo") - v(REG, "R08", "minimo")) / 4   # grade de 5 pontos sobre R08
    modelos = [("hora", dict(repasse_hora=v(REG, "R08", "minimo") + passo * k)) for k in range(5)]
    modelos += [("visita_hora", dict(repasse_visita=v(REG, "R19"), repasse_hora=r))
                for r in (v(REG, "R20", "minimo") + 2, v(REG, "R20"), v(REG, "R20", "maximo") - 2)]
    modelos += [("minimo_garantido", dict(minimo_garantido=v(REG, "R21"), repasse_hora=v(REG, "R08")))]
    for h in DURACOES:
        for nome, kw in modelos:
            for desloc in (v(REG, "R13", "minimo"), v(REG, "R13"), v(REG, "R13", "maximo")):
                for visitas in ((D(1), D(2)) if h <= 4 else (D(1),)):
                    c = cen(h, modelo_repasse=nome, deslocamento_dia_min=desloc, visitas_dia=visitas,
                            modo="preco_fechado", preco_fechado=preco_b.get(h, Z) or None, **kw) \
                        if h in preco_b else cen(h, modelo_repasse=nome, deslocamento_dia_min=desloc,
                                                 visitas_dia=visitas, **kw)
                    r = motor.razao(c, CAT)
                    p = motor.profissional(c, r)
                    out.append({
                        "horas": h, "modelo": nome, "repasse_hora": kw.get("repasse_hora"),
                        "repasse_visita": kw.get("repasse_visita", ""), "minimo": kw.get("minimo_garantido", ""),
                        "deslocamento_dia_min": desloc, "visitas_dia": visitas,
                        "preco_cliente": d2(r["cliente_paga"]),
                        "bruto_visita": d2(p["bruto"]), "custos_proprios": d2(p["custos_proprios"]),
                        "liquido_visita": d2(p["liquido"]), "liquido_dia": d2(p["liquido_dia"]),
                        "liquido_h_trabalhada": d2(p["liquido_hora_trabalhada"]),
                        "liquido_h_comprometida": d2(p["liquido_hora_comprometida"]),
                        "bruto_dia_sobre_CCT_234": d2(p["bruto"] * visitas / v(REG, "R01")),
                        "liq_h_trab_sobre_emprego_domestico": d2(p["liquido_hora_trabalhada"] / v(REG, "R18")),
                        "contribuicao_apos_aquisicao": d2(r["contribuicao_apos_aquisicao"]),
                        "contribuicao_economica": d2(r["contribuicao_economica"]),
                        "preco_referencia": "B_meio" if h in preco_b else "comissao_sem_reembolso",
                    })
    return out


def fronteiras_remuneracao(pos) -> list[dict]:
    out = []
    for p in pos:
        for rot, preco in (("A", p["A_menor_preco"]), ("B_min", p["B_min"]), ("B_max", p["B_max"]),
                           ("C", p["C_premium_declarado"])):
            if preco is None:
                continue
            c = cen(p["horas"], modo="preco_fechado", preco_fechado=preco)
            linha = {"horas": p["horas"], "posicionamento": rot, "preco": preco}
            for nivel in ("antes_aquisicao", "apos_aquisicao"):
                f = fr.repasse_maximo(c, CAT, nivel)
                linha[f"repasse_max_h_{nivel}"] = f.raizes[0] if f.status == "raiz_unica" else f.status
            for desc, k in (("cliente_recorrente_K-RET1_max", dict(servicos_por_cliente=v(REG, "K-RET1", "maximo"))),
                            ("cliente_avulsa_K-RET1_min", dict(servicos_por_cliente=v(REG, "K-RET1", "minimo")))):
                f = fr.repasse_maximo(replace(c, **k), CAT, "apos_aquisicao")
                linha[f"repasse_max_h_{desc}"] = f.raizes[0] if f.status == "raiz_unica" else f.status
            out.append(linha)
    return out


# ------------------------------------------------------------------ B03 monetização
def monetizacao(pos) -> list[dict]:
    faixa = {p["horas"]: (p["B_min"], p["B_max"]) for p in pos}
    out = []
    for h in DURACOES:
        for modo in ("comissao_total", "comissao_sem_reembolso", "acrescimo_repasse", "fixa", "hibrido"):
            c = cen(h, modo=modo)
            r = motor.razao(c, CAT)
            fb = faixa.get(h)
            dentro = "" if not fb else ("abaixo" if r["preco_lista"] < fb[0] else
                                         "acima" if r["preco_lista"] > fb[1] else "dentro")
            out.append({"horas": h, "modo": modo, "preco_lista": d2(r["preco_lista"]),
                        "posicao_vs_faixa_B": dentro, "receita_marilene": d2(r["receita_marilene"]),
                        "comissao_efetiva_sobre_preco_pct": d2(r["comissao_efetiva_sobre_preco_pct"]),
                        "comissao_efetiva_sobre_servico_pct": d2(r["comissao_efetiva_sobre_servico_pct"]),
                        "acrescimo_efetivo_sobre_repasse_pct": d2(r["acrescimo_efetivo_sobre_repasse_pct"]),
                        "contribuicao_economica": d2(r["contribuicao_economica"]),
                        "contribuicao_apos_aquisicao": d2(r["contribuicao_apos_aquisicao"]),
                        "margem_contrib_sobre_receita_pct": d2(r["margem_contribuicao_sobre_receita_pct"]),
                        "tributos_T-A": d2(r["tributos"]),
                        "tributos_T-B": d2(motor.razao(replace(c, base_tributaria="T-B"), CAT)["tributos"])})
    return out


# ------------------------------------------------------------------ B04 custos
CLASSIF = {  # item -> (categoria, classificação)
    "infraestrutura (hospedagem, banco, monitoramento)": ("Tecnologia", "fixo"),
    "IA (tokens)": ("Tecnologia", "variável"),
    "mensageria WhatsApp (BRL)": ("Tecnologia", "variável"),
    "manutenção tecnológica": ("Tecnologia", "fixo"),
    "evolução tecnológica": ("Tecnologia", "semivariável (decisão)"),
    "cobrança (Pix/cartão)": ("Financeiro", "variável"),
    "split, repasse por lote e conta ativa": ("Financeiro", "semivariável"),
    "fraude e contestação de pagamento": ("Financeiro", "variável"),
    "conciliação financeira": ("Financeiro", "fixo"),
    "aquisição de clientes (CAC amortizado)": ("Comercial", "variável (investimento por coorte)"),
    "aquisição de profissionais (amortizada)": ("Comercial", "variável (investimento por coorte)"),
    "atendimento por serviço e por exceção": ("Operacional", "variável"),
    "perdas por exceção (4 categorias)": ("Operacional", "variável"),
    "verificação documental e entrevista (na qualificação)": ("Segurança", "variável por profissional nova"),
    "adequação inicial de dados e jurídico": ("Segurança", "investimento"),
    "contabilidade": ("Administrativo", "fixo"),
    "jurídico recorrente": ("Administrativo", "fixo"),
    "seguro": ("Administrativo", "fixo"),
    "tributos sobre a receita (T-A)": ("Administrativo", "variável"),
    "gestão e supervisão (substituição do fundador)": ("Administrativo", "fixo"),
}


def custos(pos, volumes=None) -> list[dict]:
    volumes = volumes or (v(REG, "V02", "minimo"), v(REG, "V02", "maximo"))
    out = []
    preco = next(p["B_meio"] for p in pos if p["horas"] == 4)  # ponto de cálculo, não preço
    for n in volumes:
        for conta, ex in (("desembolso_piloto", {}),
                          ("integral_delegavel", {k: "contratado" for k in ("atendimento", "gestao_supervisao", "financeiro_conciliacao")}
                           | {k: "terceiro" for k in ("manutencao_tecnologica", "evolucao_tecnologica")})):
            c = cen(4, modo="preco_fechado", preco_fechado=preco, executores=ex)
            e = motor.estrutura_do_registro(REG, executores=ex)
            r = motor.razao(c, CAT)
            fx = motor.fixos_mensais(c, e, n, r)
            func = {f.nome: f for f in e.funcoes}
            hora = lambda nome: func[nome].horas_fixas_mes * func[nome].custo_hora  # noqa: E731
            pago = conta == "integral_delegavel"
            val = {
                "infraestrutura (hospedagem, banco, monitoramento)": fx["tecnologia_infra"],
                "IA (tokens)": n * r["ia"], "mensageria WhatsApp (BRL)": n * r["mensageria"],
                "manutenção tecnológica": hora("manutencao_tecnologica") if pago else Z,
                "evolução tecnológica": hora("evolucao_tecnologica") if pago else Z,
                "cobrança (Pix/cartão)": n * r["pag_cobranca"],
                "split, repasse por lote e conta ativa": n * (r["pag_split"] + r["pag_repasse"] + r["pag_conta_ativa"]),
                "fraude e contestação de pagamento": n * r["fraude_contestacao"],
                "conciliação financeira": hora("financeiro_conciliacao") if pago else Z,
                "aquisição de clientes (CAC amortizado)": n * c.cac_cliente / c.servicos_por_cliente,
                "aquisição de profissionais (amortizada)": n * c.cac_profissional / c.servicos_por_profissional,
                "atendimento por serviço e por exceção": n * r["custo_humano_economico"] if pago else Z,
                "perdas por exceção (4 categorias)": n * r["perdas_excecao"],
                "verificação documental e entrevista (na qualificação)": n * (c.verificacao_profissional + c.entrevista_min / 60 * c.custo_hora_entrevista) / c.servicos_por_profissional,
                "adequação inicial de dados e jurídico": v(REG, "S04") / v(REG, "W04"),
                "contabilidade": e.contabilidade, "jurídico recorrente": e.juridico, "seguro": e.seguro,
                "tributos sobre a receita (T-A)": n * r["tributos"],
                "gestão e supervisão (substituição do fundador)": hora("gestao_supervisao") if pago else Z,
            }
            for item, x in val.items():
                cat, cl = CLASSIF[item]
                out.append({"servicos_mes": n, "conta": conta, "categoria": cat, "item": item,
                            "classificacao": cl, "brl_mes": d2(x), "brl_por_servico": d2(x / n),
                            "nota": ("fundador executa: sem desembolso; ver memória econômica"
                                     if not pago and item in ("manutenção tecnológica", "evolução tecnológica",
                                                              "conciliação financeira", "atendimento por serviço e por exceção",
                                                              "gestão e supervisão (substituição do fundador)") else
                                     f"investimento amortizado em {v(REG, 'W04')} meses (W04, H)" if "adequação" in item else "")})
            if pago:
                out.append({"servicos_mes": n, "conta": conta, "categoria": "Administrativo",
                            "item": "degraus de FTE no caixa (contratados)", "classificacao": "semivariável (degraus)",
                            "brl_mes": d2(fx["ftes_contratados"] * e.custo_fte_mes),
                            "brl_por_servico": d2(fx["ftes_contratados"] * e.custo_fte_mes / n),
                            "nota": f"{fx['ftes_contratados']} FTE; no caixa substitui as linhas de atendimento, gestão e conciliação"})
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    gravar_csv(OUT / "registro_parametros_v2.csv", list(REG.values()), registro11.CAMPOS)
    of = ofertas_convencionais()
    gravar_csv(OUT / "b02_ofertas_comparaveis.csv", sorted(of, key=lambda x: (x["horas"], x["preco"])))
    pos = posicionamentos(of)
    gravar_csv(OUT / "b02_posicionamentos.csv", pos)
    gravar_csv(OUT / "b01_remuneracao.csv", remuneracao(pos))
    gravar_csv(OUT / "b01_fronteiras_remuneracao.csv", fronteiras_remuneracao(pos))
    gravar_csv(OUT / "b03_monetizacao.csv", monetizacao(pos))
    gravar_csv(OUT / "b04_custos.csv", custos(pos))
    print("Bloco 2: resultados em", OUT)


if __name__ == "__main__":
    main()
