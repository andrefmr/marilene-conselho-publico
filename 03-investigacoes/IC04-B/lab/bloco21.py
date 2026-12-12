"""Bloco 2.1: ajustes do segundo parecer (itens 1 a 5). Resultados do Bloco 2 preservados.

Uso: IC04B_ENTRADAS=/caminho/isolado python3 -I lab/bloco21.py
Saídas em resultados/bloco2.1/.
"""
from __future__ import annotations

import re
import statistics
import sys
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import CONFIG, RESULTADOS, SUB_IC04A, dir_entradas, gravar_csv, ler_csv, num  # noqa: E402
import caixa  # noqa: E402
import fronteiras as fr  # noqa: E402
import harmonizacao as hz  # noqa: E402
import motor  # noqa: E402
import pagamentos  # noqa: E402
import registro11  # noqa: E402
from registro11 import v  # noqa: E402

OUT = RESULTADOS / "bloco2.1"
REG = registro11.carregar(CONFIG / "parametros-v2.1.csv")
CAT = pagamentos.catalogo(REG)
Z = D(0)
EX_DELEG = {"atendimento": "contratado", "gestao_supervisao": "contratado", "financeiro_conciliacao": "contratado",
            "manutencao_tecnologica": "terceiro", "evolucao_tecnologica": "terceiro"}
GRUPO_ACUMULADO = {"atendimento": "gerente_operador", "gestao_supervisao": "gerente_operador",
                   "financeiro_conciliacao": "gerente_operador"}


def d2(x):
    return round(x, 2) if isinstance(x, D) else x


# ------------------------------------------------------------- item 1: comparabilidade
def ofertas_classificadas(ent: Path) -> list[dict]:
    """Uma linha por preço: regular, promocional (extraído do texto) ou condição especial."""
    out, vistos = [], set()
    for x in ler_csv(ent / SUB_IC04A / "03a-mercado-sp-reaproveitado.csv"):
        if not x["modalidade"].startswith("Convencional") or "teste" in x["modalidade"]:
            continue
        if x["profissionais"] == "2" or "partir" in x["preco_exibido_brl"]:
            continue
        h = hz.horas(x["duracao_relogio_bloco_exibido"])
        p = num(x["preco_exibido_brl"])
        if h is None or p is None:
            continue
        chave = (x["plataforma"], h, p, x["escopo"])
        if chave in vistos:
            continue
        vistos.add(chave)
        cond = x["taxas_descontos"]
        base = {"plataforma": x["plataforma"], "horas": h, "perfil_m2": x["area_perfil_m2"],
                "escopo_declarado": x["escopo"][:80], "limites": x["status_limites"][:100],
                "equivalencia_duracao": "sim (mesmo bloco)",
                "equivalencia_escopo": "não verificada (faixas de m², cômodos e inclusões diferem)"}
        out.append(base | {"tipo_preco": "regular", "preco": p,
                           "condicao": "preço de tela sem cupom; " + cond[:60]})
        m = re.search(r"Promoção exibida: R\$([\d.,]+)", cond)
        if m:
            out.append(base | {"tipo_preco": "promocional", "preco": num(m.group(1).rstrip(".")),
                               "condicao": cond[m.end():m.end() + 80].strip(". ")})
        m = re.search(r"R\$(\d+) fim de semana", cond)
        if m:
            out.append(base | {"tipo_preco": "condicao_especial", "preco": p + D(m.group(1)),
                               "condicao": "fim de semana"})
    return sorted(out, key=lambda x: (x["horas"], x["tipo_preco"], x["preco"]))


def faixas_exploracao(ofertas: list[dict]) -> list[dict]:
    """Só preços regulares. A mediana é da AMOSTRA coletada (n ≤ 5, conveniência): não é
    preço representativo do mercado. B é faixa de exploração da diretriz, não preço."""
    prem = {D(4): v(REG, "C09"), D(6): v(REG, "C09b"), D(8): v(REG, "C09c")}
    out = []
    for h in sorted({o["horas"] for o in ofertas}):
        reg_ = sorted({(o["plataforma"], o["preco"]) for o in ofertas if o["horas"] == h and o["tipo_preco"] == "regular"},
                      key=lambda t: t[1])
        ps = [p for _, p in reg_]
        if len(ps) < 3:
            continue
        promo = [o["preco"] for o in ofertas if o["horas"] == h and o["tipo_preco"] == "promocional"]
        esp = [o["preco"] for o in ofertas if o["horas"] == h and o["tipo_preco"] == "condicao_especial"]
        med = D(str(statistics.median(ps)))
        perfis = sorted({o["escopo_declarado"] for o in ofertas if o["horas"] == h and o["tipo_preco"] == "regular"})
        out.append({"horas": h, "n_precos_regulares": len(ps), "precos_regulares": " ".join(f"{p}" for p in ps),
                    "fornecedores": " | ".join(f for f, _ in reg_),
                    "menor_regular_amostra (contraste A)": ps[0],
                    "mediana_da_amostra": med, "maior_regular_amostra": ps[-1],
                    "faixa_exploracao_B": f"{med}–{ps[-1]}",
                    "promocionais_excluidos": " ".join(str(p) for p in promo),
                    "condicoes_especiais_excluidas": " ".join(str(p) for p in esp),
                    "premium_declarado_C": prem.get(h),
                    "escopos_declarados": " / ".join(perfis),
                    "representatividade": "NÃO representativa: amostra de conveniência de tela, n ≤ 5",
                    "classe": "I (amostra F/D); B = diretriz [P], faixa não é preço"})
    return out


# ------------------------------------------------------------- item 2: caixa
def caixa_leituras(preco4: D) -> list[dict]:
    out = []
    c = motor.cenario_do_registro(REG, D(4), modo="preco_fechado", preco_fechado=preco4, executores=EX_DELEG)
    e = motor.estrutura_do_registro(REG, executores=EX_DELEG)
    kret = v(REG, "K-RET1")
    kprof = v(REG, "K-RET2")
    for n in (v(REG, "V02", "minimo"), v(REG, "V02"), v(REG, "V02", "maximo")):
        for rotulo, nov_c, nov_p, grupos in [
            ("estabilizada_reposicao", n / kret, n / kprof, None),
            ("estabilizada_reposicao_papel_acumulado", n / kret, n / kprof, GRUPO_ACUMULADO),
            ("aquisicao_inicial_todas_novas", n / v(REG, "K-FREQ"), n / c.servicos_prof_mes, GRUPO_ACUMULADO),
        ]:
            m = motor.mensal_v2(c, e, n, CAT, nov_c, nov_p, grupos)
            out.append({"servicos_mes": n, "leitura": rotulo, **{k: d2(x) for k, x in m.items()},
                        "aviso": "grade H, não demanda; caixa ≠ resultado econômico"})
    return out


def caixa_rampa(preco4: D) -> list[dict]:
    """Necessidade de capital na aquisição inicial (rampa) e no crescimento."""
    c = motor.cenario_do_registro(REG, D(4), modo="preco_fechado", preco_fechado=preco4)
    e = motor.estrutura_do_registro(REG)
    out = []
    for alvo in (v(REG, "V02"), v(REG, "V02", "maximo")):
        for meses in (v(REG, "W05", "minimo"), v(REG, "W05"), v(REG, "W05", "maximo")):
            cresc = ((alvo / D(10)) ** (D(1) / meses) - 1) * 100 if meses > 0 else Z
            cc = caixa.CenarioCaixa(f"rampa_10_a_{alvo}_em_{meses}m", D(10), D(str(round(float(cresc), 4))),
                                    int(30 * (meses + 2)), int(v(REG, "F10")), int(v(REG, "F11")), 7, Z,
                                    D(1) / v(REG, "K-RET1"), D(1) / v(REG, "K-RET2"), volume_max=alvo)
            x = caixa.simular(c, e, CAT, cc)
            out.append({"cenario": cc.nome, "servicos_inicio": 10, "servicos_alvo": alvo, "meses_rampa": meses,
                        "crescimento_pct_mes": d2(D(str(cresc))), "necessidade_de_caixa": d2(x["necessidade_de_caixa"]),
                        "dia_do_pico": x["dia_do_pico"],
                        "aviso": "fundador executa (piloto); aquisição paga no ato; não é previsão"})
    return out


# ------------------------------------------------------------- item 4: fronteiras
def demonstracao_fronteiras() -> list[dict]:
    casos = [
        ("degrau com troca de sinal (não é raiz)", lambda x: D(1) if x > D("2.5") else D(-1), D(0), D(5)),
        ("tangência (raiz dupla fora da grade, sem troca de sinal)", lambda x: (x - D("2.0013")) ** 2, D(0), D(5)),
        ("raiz no limite do domínio", lambda x: x - D(5), D(0), D(5)),
        ("duas raízes", lambda x: (x - 1) * (x - 3), D(0), D(4)),
    ]
    out = []
    for nome, f, a, b in casos:
        r = fr.raizes(f, a, b)
        out.append({"caso": nome, "status": r.status, "raizes": " ".join(map(str, r.raizes)),
                    "descontinuidades": " ".join(map(str, r.descontinuidades)),
                    "tangencias_suspeitas": " ".join(map(str, r.tangencias_suspeitas)),
                    "raiz_no_limite": r.raiz_no_limite})
    return out


# ------------------------------------------------------------- item 5: delegação
def reconciliacao_delegacao(preco4: D) -> list[dict]:
    out = []
    c = motor.cenario_do_registro(REG, D(4), modo="preco_fechado", preco_fechado=preco4, executores=EX_DELEG)
    for degraus in (True, False):
        e = motor.estrutura_do_registro(REG, executores=EX_DELEG, degraus=degraus)
        for n in (v(REG, "V02", "minimo"), v(REG, "V02"), v(REG, "V02", "maximo")):
            for grupos, rot in ((None, "papeis_separados"), (GRUPO_ACUMULADO, "papel_acumulado")):
                for h in motor.humano_por_funcao(c, e, n, grupos):
                    out.append({"servicos_mes": n, "degraus": degraus, "organizacao": rot,
                                **{k: d2(x) for k, x in h.items()}})
    return out


def main():
    ent = dir_entradas()
    OUT.mkdir(parents=True, exist_ok=True)
    gravar_csv(OUT / "registro_parametros_v2.1.csv", list(REG.values()), registro11.CAMPOS)
    of = ofertas_classificadas(ent)
    gravar_csv(OUT / "comparabilidade_ofertas.csv", of)
    fx = faixas_exploracao(of)
    gravar_csv(OUT / "faixas_exploracao_precos.csv", fx)
    preco4 = next(x for x in fx if x["horas"] == 4)
    preco4 = (preco4["mediana_da_amostra"] + preco4["maior_regular_amostra"]) / 2
    gravar_csv(OUT / "caixa_leituras_mensais.csv", caixa_leituras(preco4))
    gravar_csv(OUT / "caixa_rampa_inicial.csv", caixa_rampa(preco4))
    gravar_csv(OUT / "fronteiras_limitacoes.csv", demonstracao_fronteiras())
    gravar_csv(OUT / "delegacao_reconciliacao.csv", reconciliacao_delegacao(preco4))
    print("Bloco 2.1: resultados em", OUT)


if __name__ == "__main__":
    main()
