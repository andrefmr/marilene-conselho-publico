"""Fronteiras não lineares e por trechos (Bloco 1.1, parecer 07).

Corrige a alegação do Bloco 1 de que as funções eram lineares: o preço com
divisão por (1 − taxa) não é linear na taxa, o piso de tributo (≥ 0), o mínimo
garantido e os degraus de FTE criam trechos.

Método: varredura do domínio declarado em busca de mudanças de sinal, seguida de
bisseção em cada intervalo. Retorna TODAS as raízes, com verificação de domínio,
existência e precisão. O domínio da fronteira não é a faixa H do registro
(parecer 01): faixas H são grades de exploração, não limites.
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from decimal import Decimal as D

import motor

TOL_X = D("0.0001")
TOL_F = D("0.001")


@dataclass
class Fronteira:
    variavel: str
    dominio: tuple
    raizes: list
    sinal_no_inicio: int
    sinal_no_fim: int
    status: str          # raiz_unica | multiplas_raizes | sem_raiz_sempre_positiva | sem_raiz_sempre_negativa
    precisao_ok: bool
    descontinuidades: list = field(default_factory=list)   # saltos com troca de sinal (não são raízes)
    tangencias_suspeitas: list = field(default_factory=list)  # mínimos de |f| perto de zero sem troca de sinal
    raiz_no_limite: bool = False                            # raiz em a ou b (fronteira pode estar fora)


LIMITACOES = (
    "A varredura só detecta raízes onde f troca de sinal entre pontos da grade. "
    "Raízes duplas (tangência) e pares de raízes mais próximos que o passo podem escapar; "
    "por isso mínimos locais de |f| perto de zero são sinalizados como tangências suspeitas. "
    "Saltos (degraus, pisos) com troca de sinal são classificados como descontinuidade, não raiz. "
    "Raiz no limite do domínio indica que a fronteira pode estar fora dele: ampliar o domínio."
)


def _sinal(x: D) -> int:
    return (x > 0) - (x < 0)


def raizes(f, a: D, b: D, n: int = 400, tol_x: D = TOL_X, tol_f: D = TOL_F, nome: str = "x") -> Fronteira:
    if not a < b:
        raise ValueError("domínio inválido: a < b")
    passo = (b - a) / n
    xs = [a + passo * i for i in range(n + 1)]
    fs = []
    for x in xs:
        try:
            fs.append(f(x))
        except (motor.PremissaInvalida, ZeroDivisionError, ArithmeticError) as e:
            raise ValueError(f"f fora do domínio em {nome}={x}: {e}") from e
    incl = [abs(fs[i + 1] - fs[i]) / passo for i in range(n)]
    rs, desc, tang = [], [], []
    for i in range(n):
        f0, f1 = fs[i], fs[i + 1]
        if f0 == 0 and 0 < i:
            rs.append(xs[i])
            continue
        if _sinal(f0) * _sinal(f1) < 0:
            lo, hi, flo, fhi = xs[i], xs[i + 1], f0, f1
            while hi - lo > tol_x:
                mid = (lo + hi) / 2
                fm = f(mid)
                if _sinal(fm) == _sinal(flo):
                    lo, flo = mid, fm
                else:
                    hi, fhi = mid, fm
            viz = [incl[j] for j in (i - 1, i + 1) if 0 <= j < n]
            tipica = max(viz) if viz else incl[i]
            salto = abs(fhi - flo)
            if salto > tol_f and salto / (hi - lo) > 100 * max(tipica, D("0.000001")):
                desc.append(((lo + hi) / 2, flo, fhi))
            else:
                rs.append((lo + hi) / 2)
    raiz_lim = False
    for x0, f0 in ((xs[0], fs[0]), (xs[-1], fs[-1])):
        if abs(f0) <= tol_f:
            rs.append(x0)
            raiz_lim = True
    for i in range(1, n):
        if abs(fs[i]) < abs(fs[i - 1]) and abs(fs[i]) < abs(fs[i + 1]) \
                and _sinal(fs[i - 1]) == _sinal(fs[i + 1]) == _sinal(fs[i]) \
                and abs(fs[i]) <= max(tol_f, incl[i] * passo):
            tang.append(xs[i])
    rs = sorted(set(round(r, 4) for r in rs))
    prec = all(abs(f(r)) <= max(tol_f, abs(f(r + tol_x) - f(r - tol_x))) for r in rs)
    if not rs and desc:
        st = "descontinuidade_sem_raiz"
    elif not rs:
        st = "sem_raiz_sempre_positiva" if fs[0] > 0 else "sem_raiz_sempre_negativa"
    else:
        st = "raiz_unica" if len(rs) == 1 else "multiplas_raizes"
    return Fronteira(nome, (a, b), rs, _sinal(fs[0]), _sinal(fs[-1]), st, prec,
                     [round(d[0], 4) for d in desc], [round(t, 4) for t in tang], raiz_lim)


# --- fronteiras econômicas: antes da aquisição, após aquisição e após fixos -------------
NIVEIS = {"antes_aquisicao": "contribuicao_economica",
          "apos_aquisicao": "contribuicao_apos_aquisicao"}


def repasse_maximo(c, cat, nivel="apos_aquisicao", dominio=(D(0), D(150))) -> Fronteira:
    k = NIVEIS[nivel]
    return raizes(lambda r: motor.razao(replace(c, repasse_hora=r), cat)[k], *dominio, nome="repasse_hora")


def preco_minimo(c, cat, nivel="apos_aquisicao", dominio=(D(1), D(2000))) -> Fronteira:
    k = NIVEIS[nivel]
    c = replace(c, modo="preco_fechado")
    return raizes(lambda p: motor.razao(replace(c, preco_fechado=p), cat)[k], *dominio, nome="preco_fechado")


def comissao_minima(c, cat, nivel="apos_aquisicao", dominio=(D(0), D("99"))) -> Fronteira:
    """Não linear: P = Vp/(1 − t) + Rb."""
    k = NIVEIS[nivel]
    return raizes(lambda t: motor.razao(replace(c, comissao_pct=t), cat)[k], *dominio, nome="comissao_pct")


def cac_maximo(c, cat) -> D | None:
    """CAC da cliente que zera a contribuição após aquisição (linear em CAC)."""
    r = motor.razao(replace(c, cac_cliente=D(0)), cat)
    x = r["contribuicao_apos_aquisicao"] * c.servicos_por_cliente
    return x if x > 0 else None


def equilibrio_mensal(c, e, cat, conta="resultado_economico_delegavel", n_max=5000, capacidade=None):
    """Menor volume N (inteiro) com resultado ≥ 0, varrendo degraus. None se não existe
    até n_max ou até a capacidade informada. Não apresenta equilíbrio sem contribuição positiva."""
    r = motor.razao(c, cat)
    cont = r["contribuicao_apos_aquisicao"] if conta == "resultado_economico_delegavel" else \
        r["contribuicao_caixa_piloto"] - r["aquisicao_amortizada"]
    if cont <= 0:
        return {"status": "inexistente_contribuicao_nao_positiva", "n": None}
    limite = min(n_max, capacidade) if capacidade else n_max
    ant = None
    for n in range(1, limite + 1):
        res = motor.mensal(c, e, D(n), cat)[conta]
        if res >= 0:
            return {"status": "existe", "n": n, "resultado_em_n": res, "anterior": ant}
        ant = res
    return {"status": "inexistente_ate_limite", "n": None, "limite": limite}
