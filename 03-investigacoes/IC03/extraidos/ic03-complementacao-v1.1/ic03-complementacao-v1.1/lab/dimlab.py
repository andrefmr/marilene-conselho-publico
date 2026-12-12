"""Laboratório de dimensionamento IC03: motor de cálculo.

Python 3, somente a biblioteca padrão. Sem rede e sem aleatoriedade.
Toda a saída é minutos de trabalho de UMA profissional (horas-profissional × 60),
antes de qualquer arredondamento comercial, pausa ou deslocamento.
Um valor None significa 'não definido pelo autor' ou 'fora do domínio', nunca zero.
"""
import json
import math

COMP = ("fixo", "modulos", "area", "quartos", "banheiros", "lavabos")


def carregar_config(caminho):
    with open(caminho, encoding="utf-8") as fh:
        return json.load(fh)


def _q(cen):
    """Quartos para tabelas indexadas por quarto: kitnet (0) = 1; 5+ fica fora do domínio das tabelas."""
    return max(1, int(cen["Q"]))


def _modulos(p, cen, flags=None):
    """Soma dos módulos de ambiente.
    v1.0 (sem 'modulos_regra'): multiplica pela contagem do cenário (comportamento preservado).
    v1.1 'premissa_fixa': o autor definiu a fórmula para 1 sala, 1 cozinha, 1 área de serviço; usa a constante
         e sinaliza 'fora_da_premissa' quando o cenário difere (nada é atribuído ao autor).
    v1.1 'retira_ausente': o autor manda retirar o bloco de um ambiente fora do escopo (Instinct); ambientes a mais
         não têm regra do autor: contados uma vez e sinalizados."""
    regra = p.get("modulos_regra")
    tot = 0.0
    for chave in ("modulos", "modulos_W"):
        for nome, minutos in p.get(chave, {}).items():
            cont = {"sala": cen.get("salas", 1), "cozinha": cen.get("cozinhas", 1),
                    "area_servico": cen.get("areas_servico", 1)}.get(nome, 1)
            if regra == "premissa_fixa":
                if cont != 1 and flags is not None:
                    flags.append(f"fora_da_premissa:{nome}={cont}")
                cont = 1
            elif regra == "retira_ausente":
                if cont > 1 and flags is not None:
                    flags.append(f"ambiente_adicional_sem_regra:{nome}={cont}")
                cont = min(cont, 1)
            tot += minutos * cont
    return tot


def _linear_rooms(p, cen, flags=None):
    B, L, Q = cen["B"], cen["L"], cen["Q"]
    comp = dict.fromkeys(COMP, 0.0)
    comp["fixo"] = p.get("fixo", 0.0)
    comp["modulos"] = _modulos(p, cen, flags)
    comp["quartos"] = p.get("Q", 0.0) * Q
    comp["banheiros"] = p.get("B", 0.0) * B + p.get("B_extra", 0.0) * max(0, B - 1)
    comp["lavabos"] = p.get("L", 0.0) * L
    return comp


def componentes(modelo, cen, modalidade="convencional", flags=None):
    """Retorna (dict de componentes em minutos, status, nota)."""
    t, p = modelo["tipo"], modelo["params"]
    m = cen.get("m")
    usa_area = modelo.get("usa_area")
    if m is None and modelo.get("sem_area_regra") == "m_igual_R" and t == "residual_instinct":
        # regra do próprio autor (Instinct G): sem área, usar m = R (termo de área nulo) e faixa ±60
        if flags is not None:
            flags.append("sem_area:regra_do_autor_m_igual_R")
    elif usa_area is True and m is None:
        return None, "sem_area", "modelo exige metragem"
    comp = dict.fromkeys(COMP, 0.0)
    if t == "v3":
        c = p["coef"][modalidade]
        comp["area"] = c * m
        comp["banheiros"] = p["banho_extra"] * max(0, cen["B"] + cen["L"] - 1)
        return comp, "ok", ""
    if t == "v0":
        if cen["Q"] > 4:
            return None, "fora_dominio", "5+ quartos: avaliação manual na V0"
        mod = "pesada" if modalidade != "convencional" else "convencional"
        q = str(_q(cen))
        comp["quartos"] = 60 * p["base_h"][mod][q]
        excesso = max(0.0, m - p["limite_m2"][q])
        comp["area"] = p["min_por_bloco"] * math.ceil(excesso / p["bloco_m2"] - 1e-9) if excesso > 0 else 0.0
        comp["banheiros"] = p["banho_extra"] * max(0, cen["B"] + cen["L"] - 1)
        return comp, "ok", ""
    if t == "linear":
        if p.get("m_max_dominio") and m is not None and m > p["m_max_dominio"]:
            return None, "fora_dominio", f"regra acima de {p['m_max_dominio']} m² não definida pelo autor"
        comp = _linear_rooms(p, cen, flags)
        comp["area"] = p.get("m", 0.0) * (m or 0.0)
        return comp, "ok", ""
    if t == "area_faixas":
        comp = _linear_rooms(p, cen, flags)
        rest, ini, area = m, 0.0, 0.0
        for limite, coef in p["faixas"]:
            fim = m if limite is None else min(m, limite)
            if fim > ini:
                area += (fim - ini) * coef
            if limite is None or m <= limite:
                break
            ini = limite
        comp["area"] = area
        return comp, "ok", ""
    if t == "area_potencia":
        comp = _linear_rooms(p, cen, flags)
        comp["area"] = p["k"] * (m / p["m0"]) ** p["expo"]
        return comp, "ok", ""
    if t == "residual_aesp":
        if cen["Q"] > 4:
            return None, "fora_dominio", "A_esp definida só até 4 quartos"
        comp = _linear_rooms(p, cen, flags)
        d = m - p["aesp"][str(_q(cen))]
        comp["area"] = p["c"] * (d if p.get("simetrico") else max(0.0, d))
        return comp, "ok", ""
    if t == "mult_potencia_aesp":
        if cen["Q"] > 4:
            return None, "fora_dominio", "A_esp definida só até 4 quartos"
        comp = _linear_rooms(p, cen, flags)
        a = p["aesp"][str(_q(cen))]
        fator = (max(m, a) / a) ** p["expo"]
        base = sum(comp.values())
        comp["area"] = base * (fator - 1.0)  # parcela atribuída à área
        return comp, "ok", ""
    if t == "residual_instinct":
        comp = _linear_rooms(p, cen, flags)
        if "aref_tabela" in p:
            if cen["Q"] > 4:
                return None, "fora_dominio", "Aref definida só até 4 quartos"
            R = p["aref_tabela"][str(_q(cen))]
        else:
            R = p["R0"] + p["Rq"] * (_q(cen) - 1)
            if cen["Q"] == 0 and flags is not None:
                # v1.1: o autor não define R para estúdio; R calculado com 1 quarto (convenção do laboratório)
                flags.append("estudio:R_com_1_quarto_convencao_lab")
        if m is None:
            if modelo.get("sem_area_regra") != "m_igual_R":
                return None, "sem_area", "modelo exige metragem"
            m = R
        d = m - R
        if p.get("limiar") is not None and d > p["limiar"]:
            U = p["slope"] * p["limiar"] + p["slope2"] * (d - p["limiar"])
        else:
            U = max(p["cap"], p["slope"] * d)
        comp["area"] = U
        return comp, "ok", ""
    if t == "quartos_limite_blocos":
        if cen["Q"] > 4:
            return None, "fora_dominio", "limites definidos só até 4 quartos"
        comp = _linear_rooms(p, cen, flags)
        if m is not None:
            exc = max(0.0, m - p["limite_m2"][str(_q(cen))])
            comp["area"] = p["min_por_bloco"] * math.ceil(exc / p["bloco_m2"] - 1e-9) if exc > 0 else 0.0
        else:
            return None, "sem_area", "acréscimo de área exige metragem"
        return comp, "ok", ""
    if t == "blocos_quartos":
        if cen["Q"] > 4:
            return None, "fora_dominio", "≥4q: 'equipe' sem duração"
        comp["quartos"] = 60 * p["horas"][str(_q(cen))]
        nota = "4q registrado como 8h; o autor indica '8h+'" if _q(cen) == 4 else ""
        return comp, "ok", nota
    if t == "porte_categorico":
        if cen["Q"] > 4:
            return None, "fora_dominio", "Aref definida só até 4 quartos"
        comp = _linear_rooms(p, cen, flags)
        porte = cen.get("porte")
        if porte is None:
            if m is None:
                porte = "tipico"
            else:
                r = m / p["aref_tabela"][str(_q(cen))]
                porte = "compacto" if r < p["corte_compacto"] else ("amplo" if r > p["corte_amplo"] else "tipico")
        base = sum(comp.values())
        comp["area"] = base * (p["k"][porte] - 1.0)
        return comp, "ok", f"porte={porte}"
    raise ValueError(f"tipo desconhecido: {t}")


def validar_cenario(cen):
    """v1.1: devolve (erros, avisos). Erros impedem o cálculo; avisos não alteram o resultado."""
    erros, avisos = [], []
    for k in ("Q", "B", "L"):
        v = cen.get(k)
        if v is None or isinstance(v, bool) or not isinstance(v, (int, float)) or v != int(v) or v < 0:
            erros.append(f"{k} inválido ({v!r}): inteiro ≥ 0 exigido")
    for k in ("salas", "cozinhas", "areas_servico"):
        v = cen.get(k, 1)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or v != int(v) or v < 0:
            erros.append(f"{k} inválido ({v!r})")
    m = cen.get("m")
    if m is not None:
        if isinstance(m, bool) or not isinstance(m, (int, float)) or m != m or m <= 0:
            erros.append(f"m inválido ({m!r}): número > 0 ou ausente (None)")
    if not erros:
        if cen["B"] == 0:
            avisos.append("nenhum banheiro completo: fora das premissas dos autores")
        if cen["Q"] > 4:
            avisos.append("5+ quartos: fora das matrizes dos autores")
        if m is not None and m < 12 * (cen["Q"] + cen["B"] + 1):
            avisos.append("metragem baixa para a configuração: conferir a informação")
        if m is not None and m > 400:
            avisos.append("acima de 400 m²: fora de qualquer matriz testada")
    return erros, avisos


def estimar(modelo, cen, modalidade="convencional", condicao="normal", frequencia=None,
            extras_min=0.0, variante_pesada=0, validar=False):
    """Minutos de horas-profissional (bruto). Retorna dict com minutos, status, nota e flags.
    validar=True (v1.1) recusa entradas inválidas com status 'entrada_invalida' em vez de calcular."""
    flags = []
    if validar:
        erros, avisos = validar_cenario(cen)
        if erros:
            return {"minutos": None, "status": "entrada_invalida", "nota": "; ".join(erros),
                    "modalidade_definida": None, "flags": []}
        flags.extend("aviso:" + a for a in avisos)
    comp, status, nota = componentes(modelo, cen, modalidade, flags)
    out = {"minutos": None, "status": status, "nota": nota, "modalidade_definida": True, "flags": flags}
    if comp is None:
        return out
    mod = modelo.get("modalidade", {"tipo": "indefinido"})
    if modalidade != "convencional":
        if mod["tipo"] == "indefinido" or mod.get(modalidade) == "indefinido":
            out.update(status="modalidade_indefinida", modalidade_definida=False,
                       nota="o autor não definiu esta modalidade")
            return out
        if mod["tipo"] == "multiplicador":
            f = mod[modalidade]
            if variante_pesada and "variantes_pesada" in mod:
                f = mod["variantes_pesada"][variante_pesada]
            comp = {k: v * f for k, v in comp.items()}
        elif mod["tipo"] == "componentes":
            fm = mod[modalidade]
            comp = {k: v * fm.get({"modulos": "fixo"}.get(k, k), 1.0) for k, v in comp.items()}
    cond = modelo.get("condicao")
    if condicao != "normal":
        if not cond or condicao not in cond:
            out.update(status="condicao_indefinida", nota=f"o autor não definiu a condição '{condicao}'")
            return out
        f = cond[condicao]
        if cond["aplica_em"] == "total":
            comp = {k: v * f for k, v in comp.items()}
        else:
            comp = {k: (v * f if k in cond["aplica_em"] else v) for k, v in comp.items()}
    total = sum(comp.values())
    freq = modelo.get("frequencia")
    regra_f = modelo.get("frequencia_regra")
    if frequencia is not None and regra_f in ("neutra_autor", "valor_unico_historico"):
        flags.append("frequencia:" + regra_f)  # o autor/regra não altera o tempo pela frequência
    elif frequencia is not None and regra_f == "indefinida":
        out.update(status="frequencia_indefinida", nota="o autor não definiu ajuste de frequência")
        return out
    elif frequencia is not None and freq:
        base = freq[modelo.get("base_frequencia", "avulsa")]
        if regra_f == "multiplicador_autor" and frequencia not in freq:
            out.update(status="frequencia_indefinida", nota=f"frequência '{frequencia}' sem coeficiente do autor")
            return out
        total *= freq.get(frequencia, base) / base
    total += extras_min
    out["minutos"] = total
    out["componentes"] = comp
    return out


# ---------- arredondamentos e encaminhamento ----------
def bloco30(minutos, piso=180):
    if minutos is None:
        return None
    return max(piso, 30 * math.ceil(minutos / 30 - 1e-9))


def hora_inteira(minutos, piso=180):
    if minutos is None:
        return None
    return max(piso, 60 * math.ceil(minutos / 60 - 1e-9))


def encaminhamento_historico(minutos):
    """Regra histórica: até 8h, 1 profissional; acima, 2 no dia ou 1 em 2 dias; acima de 16h, manual."""
    if minutos is None:
        return None
    if minutos <= 480:
        return "1_profissional"
    if minutos <= 960:
        return "2_profissionais_ou_2_dias"
    return "manual"


def faixa_incerteza(camada, minutos, sem_area=False, modalidade="convencional"):
    if minutos is None:
        return (None, None)
    if camada["tipo"] == "relativa":
        lo, hi = camada["inferior"], camada["superior"]
        if modalidade != "convencional" and "pesada" in camada:
            lo, hi = camada["pesada"]
        return (minutos * lo, minutos * hi)
    u = camada["sem_area_min"] if sem_area else camada["mais_min"]
    return (max(camada["piso_inferior_min"], minutos - u), minutos + u)


def mercado(ref, cen):
    return ref["fixo"] + ref["Q"] * max(1, cen["Q"]) + ref["B"] * cen["B"] + ref["L"] * cen["L"]
