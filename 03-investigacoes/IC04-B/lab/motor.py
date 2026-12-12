"""Motor econômico v1.1 da IC04-B (Bloco 1.1).

Corrige o motor do Bloco 1 (lab/fluxos.py, preservado) conforme o parecer:
- nenhum valor econômico implícito: `Cenario` não tem valores padrão e é
  montado a partir do registro v1.1 (`cenario_do_registro`);
- horas separadas: esforço estimado, contratadas, trabalhadas, remuneradas e
  comprometidas (D05 e responsabilidade da Marilene pelos próprios erros);
- seis regras de monetização com denominadores explícitos;
- desconto financiado pela Marilene preserva o repasse; outro financiamento só
  como contrafactual marcado;
- pagamentos por produto do catálogo (sem misturar fornecedores);
- perdas por categoria exclusiva (cada evento uma vez);
- funções humanas com executor (fundador, contratado, terceiro), inclusive mistas;
- tecnologia separada: IA e mensageria (variáveis) × infraestrutura, manutenção e
  evolução (fixas).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, fields, replace
from decimal import Decimal as D

import pagamentos
from registro11 import v

Z, UM, CEM, H60 = D(0), D(1), D(100), D(60)
MODOS = ("comissao_total", "comissao_sem_reembolso", "acrescimo_repasse", "fixa",
         "hibrido", "preco_fechado")
MODELOS_REPASSE = ("hora", "visita_hora", "minimo_garantido")
EXECUTORES = ("fundador", "contratado", "terceiro")


class PremissaInvalida(ValueError):
    pass


@dataclass(frozen=True)
class Funcao:
    nome: str
    min_por_servico: D      # minutos por serviço concluído
    min_por_excecao: D      # minutos por evento de exceção
    horas_fixas_mes: D
    custo_hora: D           # custo econômico da hora (substituição)
    executor: str           # fundador | contratado | terceiro


@dataclass(frozen=True)
class Cenario:
    # horas (parecer 05)
    esforco_estimado_h: D        # horas-profissional estimadas
    horas_contratadas_h: D       # bloco vendido (horas-profissional)
    fator_real: D                # trabalhadas / estimadas (T07)
    responsavel_excesso: str     # "marilene" (erro de dimensionamento) | "cliente_ampliou_escopo"
    profissionais: int
    dias_por_servico: int        # Bloco 3.1: visitas em dias distintos (deslocamento por dia)
    # remuneração
    modelo_repasse: str
    repasse_hora: D
    repasse_visita: D            # por profissional (modelo visita_hora)
    minimo_garantido: D          # por profissional (modelo minimo_garantido)
    reembolso_transporte: D      # por profissional, pago pela cliente
    gorjeta: D
    # monetização
    modo: str
    comissao_pct: D              # denominador conforme o modo
    acrescimo_pct: D
    taxa_fixa: D
    hibrido_fixo: D
    hibrido_pct: D
    preco_fechado: D | None
    desconto_pct: D
    desconto_fin_marilene: D
    contrafactual: bool
    # pagamentos
    produto_pagamento: str
    pix_participacao: D
    servicos_por_repasse: D
    servicos_prof_mes: D
    perda_fraude_pct: D          # categoria exclusiva de pagamento
    # tecnologia variável
    mensagens: D
    mensagem_brl: D | None       # cobrança em BRL (registro v2, G07b); None = USD convertido
    usd_mensagem: D
    mil_tokens_entrada: D
    mil_tokens_saida: D
    usd_1m_entrada: D
    usd_1m_saida: D
    cambio: D
    spread_pct: D
    iof_pct: D
    # perdas por categoria: {nome: (incidência %, perda BRL/evento)}
    perdas: tuple
    # funções humanas
    funcoes: tuple
    # tributos
    base_tributaria: str
    aliquota_pct: D
    # aquisição e qualificação
    cac_cliente: D
    servicos_por_cliente: D
    cac_profissional: D
    verificacao_profissional: D
    entrevista_min: D
    custo_hora_entrevista: D
    servicos_por_profissional: D
    # profissional (custos próprios e tempo)
    alimentacao_dia: D
    materiais_visita: D
    tributo_proprio_mes: D
    deslocamento_dia_min: D
    administrativo_min: D
    visitas_dia: D
    notas: tuple = field(default=())  # metadados, não econômicos


def usd_brl(c: Cenario, usd: D) -> D:
    return usd * c.cambio * (UM + c.spread_pct / CEM) * (UM + c.iof_pct / CEM)


def validar(c: Cenario) -> None:
    erros = []
    if c.modo not in MODOS:
        erros.append(f"modo {c.modo}")
    if c.modelo_repasse not in MODELOS_REPASSE:
        erros.append(f"modelo de repasse {c.modelo_repasse}")
    if c.profissionais < 1:
        erros.append("profissionais < 1")
    if c.dias_por_servico < 1:
        erros.append("dias_por_servico < 1")
    if c.horas_contratadas_h <= 0 or c.esforco_estimado_h <= 0 or c.fator_real <= 0:
        erros.append("horas devem ser positivas")
    if c.modo in ("comissao_total", "comissao_sem_reembolso") and not (Z <= c.comissao_pct < CEM):
        erros.append("comissão deve estar em [0, 100)")
    if c.modo == "hibrido" and not (Z <= c.hibrido_pct < CEM):
        erros.append("percentual híbrido deve estar em [0, 100)")
    if c.modo == "preco_fechado" and c.preco_fechado is None:
        erros.append("preço fechado sem valor")
    if not (Z <= c.desconto_pct <= CEM) or not (Z <= c.desconto_fin_marilene <= UM):
        erros.append("desconto fora do domínio")
    if c.desconto_fin_marilene != UM and c.desconto_pct > 0 and not c.contrafactual:
        erros.append("desconto que reduz o repasse só como contrafactual marcado (parecer 02)")
    if c.responsavel_excesso not in ("marilene", "cliente_ampliou_escopo"):
        erros.append("responsável pelo excesso inválido")
    if c.base_tributaria not in ("T-A", "T-B"):
        erros.append("base tributária")
    soma_inc = sum(D(i) for _, i, _ in c.perdas)
    if soma_inc > CEM or any(D(i) < 0 for _, i, _ in c.perdas):
        erros.append("incidências de perda fora de 0–100% (categorias exclusivas)")
    for f in c.funcoes:
        if f.executor not in EXECUTORES:
            erros.append(f"executor {f.executor}")
    for nome in ("servicos_por_cliente", "servicos_por_profissional", "servicos_prof_mes",
                 "servicos_por_repasse", "visitas_dia"):
        if getattr(c, nome) <= 0:
            erros.append(f"{nome} deve ser positivo")
    if erros:
        raise PremissaInvalida("; ".join(erros))


def horas(c: Cenario) -> dict:
    trabalhadas = c.esforco_estimado_h * c.fator_real
    # D05: conclusão antecipada não reduz; excesso por erro da Marilene é pago à profissional
    remuneradas = max(c.horas_contratadas_h, trabalhadas)
    cobradas = c.horas_contratadas_h
    if c.responsavel_excesso == "cliente_ampliou_escopo":
        cobradas = max(c.horas_contratadas_h, trabalhadas)
    n = D(c.profissionais)
    dias = D(c.dias_por_servico)
    comprometidas_prof = trabalhadas / n + dias * (c.deslocamento_dia_min / c.visitas_dia + c.administrativo_min) / H60
    return {"esforco_estimado": c.esforco_estimado_h, "contratadas": c.horas_contratadas_h,
            "trabalhadas": trabalhadas, "remuneradas": remuneradas, "cobradas": cobradas,
            "comprometidas_por_profissional": comprometidas_prof,
            "excesso_absorvido_marilene": remuneradas - cobradas}


def _valor_prof(c: Cenario, h: D) -> D:
    n = D(c.profissionais)
    if c.modelo_repasse == "hora":
        return c.repasse_hora * h
    if c.modelo_repasse == "visita_hora":
        return c.repasse_visita * n + c.repasse_hora * h
    return max(c.repasse_hora * h, c.minimo_garantido * n)


def precificar(c: Cenario, vp_cobrado: D, reemb: D) -> D:
    """Preço de lista conforme o modo. Denominadores explícitos (parecer 02)."""
    t = c.comissao_pct / CEM
    if c.modo == "comissao_total":            # comissão / preço total
        return (vp_cobrado + reemb) / (UM - t)
    if c.modo == "comissao_sem_reembolso":    # comissão / (preço − reembolsos)
        return vp_cobrado / (UM - t) + reemb
    if c.modo == "acrescimo_repasse":         # acréscimo / valor da profissional
        return vp_cobrado * (UM + c.acrescimo_pct / CEM) + reemb
    if c.modo == "fixa":
        return vp_cobrado + c.taxa_fixa + reemb
    if c.modo == "hibrido":                   # fixo + pct / (preço − reembolsos)
        return (vp_cobrado + c.hibrido_fixo) / (UM - c.hibrido_pct / CEM) + reemb
    return c.preco_fechado


def razao(c: Cenario, reg_pag) -> dict:
    validar(c)
    hs = horas(c)
    n = D(c.profissionais)
    vp_cobrado = _valor_prof(c, hs["cobradas"])
    vp_devido = _valor_prof(c, hs["remuneradas"])
    reemb = c.reembolso_transporte * n * D(c.dias_por_servico)
    preco = precificar(c, vp_cobrado, reemb)
    desconto = preco * c.desconto_pct / CEM
    d_mar = desconto * c.desconto_fin_marilene
    d_prof = desconto - d_mar
    cobrado = preco - desconto + c.gorjeta
    repasse = vp_devido - d_prof
    receita = preco - vp_devido - reemb - d_mar       # já líquida do repasse
    a_repassar = repasse + reemb + c.gorjeta

    prod = reg_pag[c.produto_pagamento]
    pg = pagamentos.custos(prod, cobrado, a_repassar, c.profissionais, c.pix_participacao,
                           c.servicos_por_repasse, c.servicos_prof_mes)
    fraude = cobrado * c.perda_fraude_pct / CEM
    mensageria = (c.mensagens * c.mensagem_brl if c.mensagem_brl is not None
                  else usd_brl(c, c.mensagens * c.usd_mensagem))
    ia = usd_brl(c, (c.mil_tokens_entrada * c.usd_1m_entrada + c.mil_tokens_saida * c.usd_1m_saida) / D(1000))
    inc_total = sum(D(i) for _, i, _ in c.perdas) / CEM
    perdas = sum(D(i) / CEM * D(p) for _, i, p in c.perdas)
    # horas humanas variáveis por função
    h_var = {f.nome: (f.min_por_servico + inc_total * f.min_por_excecao) / H60 for f in c.funcoes}
    custo_var_func = {f.nome: h_var[f.nome] * f.custo_hora for f in c.funcoes}
    humano_econ = sum(custo_var_func.values(), Z)
    humano_caixa = sum((custo_var_func[f.nome] for f in c.funcoes if f.executor != "fundador"), Z)
    humano_fundador = humano_econ - humano_caixa
    base_trib = receita if c.base_tributaria == "T-A" else cobrado - c.gorjeta
    tributos = max(base_trib, Z) * c.aliquota_pct / CEM

    variaveis = pg["total"] + fraude + mensageria + ia + perdas + tributos
    contrib_econ = receita - variaveis - humano_econ
    contrib_caixa = receita - variaveis - humano_caixa
    qualif_prof = c.cac_profissional + c.verificacao_profissional + c.entrevista_min / H60 * c.custo_hora_entrevista
    aquis = c.cac_cliente / c.servicos_por_cliente + n * qualif_prof / c.servicos_por_profissional
    return {
        "preco_lista": preco, "desconto": desconto, "desconto_marilene": d_mar,
        "desconto_profissional": d_prof, "cliente_paga": cobrado, "valor_prof_cobrado": vp_cobrado,
        "valor_prof_devido": vp_devido, "repasse": repasse, "reembolsos": reemb,
        "gorjeta": c.gorjeta, "receita_marilene": receita,
        "comissao_efetiva_sobre_preco_pct": (receita + d_mar) / preco * CEM if preco else None,
        "comissao_efetiva_sobre_servico_pct": (receita + d_mar) / (preco - reemb) * CEM if preco - reemb else None,
        "acrescimo_efetivo_sobre_repasse_pct": (receita + d_mar) / vp_devido * CEM if vp_devido else None,
        "pag_cobranca": pg["cobranca"], "pag_split": pg["split"], "pag_repasse": pg["repasse_lote"],
        "pag_conta_ativa": pg["conta_ativa"], "pagamentos": pg["total"],
        "pag_nao_verificados": "; ".join(pg["nao_verificados"]),
        "fraude_contestacao": fraude, "mensageria": mensageria, "ia": ia, "perdas_excecao": perdas,
        "tributos": tributos, "base_tributavel": base_trib,
        "horas_humanas": sum(h_var.values(), Z), "custo_humano_economico": humano_econ,
        "custo_humano_caixa": humano_caixa, "imputado_fundador": humano_fundador,
        "contribuicao_economica": contrib_econ, "contribuicao_caixa_piloto": contrib_caixa,
        "margem_contribuicao_sobre_receita_pct": contrib_econ / receita * CEM if receita > 0 else None,
        "aquisicao_amortizada": aquis, "qualificacao_por_profissional": qualif_prof,
        "contribuicao_apos_aquisicao": contrib_econ - aquis,
        **{"h_" + k: x for k, x in hs.items()},
    }


def profissional(c: Cenario, r: dict) -> dict:
    n = D(c.profissionais)
    bruto = (r["repasse"] + r["reembolsos"] + r["gorjeta"]) / n
    dias = D(c.dias_por_servico)
    transporte = dias * c.reembolso_transporte * (UM + (c.visitas_dia - UM) / 2) / c.visitas_dia
    custos = (transporte + dias * c.alimentacao_dia / c.visitas_dia + dias * c.materiais_visita
              + c.tributo_proprio_mes / c.servicos_prof_mes)
    liquido = bruto - custos
    h_trab = r["h_trabalhadas"] / n
    h_rem = r["h_remuneradas"] / n
    h_comp = r["h_comprometidas_por_profissional"]
    return {"bruto": bruto, "custos_proprios": custos, "liquido": liquido,
            "horas_trabalhadas": h_trab, "horas_remuneradas": h_rem, "horas_comprometidas": h_comp,
            "liquido_hora_trabalhada": liquido / h_trab,
            "liquido_hora_comprometida": liquido / h_comp,
            "liquido_dia": liquido * c.visitas_dia}


# ---------------------------------------------------------------- estrutura mensal
@dataclass(frozen=True)
class Estrutura:
    infraestrutura_usd: D
    contabilidade: D
    juridico: D
    seguro: D
    funcoes: tuple          # mesmas Funcao do cenário (horas_fixas_mes)
    horas_produtivas_fte: D
    custo_fte_mes: D        # custo total de um FTE contratado (CLT)
    fator_terceiro: D       # hora terceirizada / hora CLT equivalente
    capacidade_em_degraus: bool


def fixos_mensais(c: Cenario, e: Estrutura, servicos_mes: D, r: dict) -> dict:
    """Fixos com custo humano por executor. Contratado: degraus de FTE (parecer 08)."""
    tec = usd_brl(c, e.infraestrutura_usd)
    externos = tec + e.contabilidade + e.juridico + e.seguro
    horas_por_exec = {x: Z for x in EXECUTORES}
    custo_econ_h = Z
    for f in e.funcoes:
        hv = (f.min_por_servico + (sum(D(i) for _, i, _ in c.perdas) / CEM) * f.min_por_excecao) / H60
        h_tot = f.horas_fixas_mes + hv * servicos_mes
        horas_por_exec[f.executor] += h_tot
        custo_econ_h += f.horas_fixas_mes * f.custo_hora      # variável já está na contribuição
    h_contr = horas_por_exec["contratado"]
    if e.capacidade_em_degraus and h_contr > 0:
        ftes = D(math.ceil(h_contr / e.horas_produtivas_fte))
        caixa_contratado = ftes * e.custo_fte_mes
    else:
        ftes = h_contr / e.horas_produtivas_fte
        caixa_contratado = h_contr * e.custo_fte_mes / e.horas_produtivas_fte
    hora_terc = e.custo_fte_mes / e.horas_produtivas_fte * e.fator_terceiro
    caixa_terceiro = horas_por_exec["terceiro"] * hora_terc
    # no caixa, o contratado é pago por FTE inteiro; a parte variável já descontada na
    # contribuição de caixa é retirada para não contar duas vezes
    var_contr_caixa = sum((((f.min_por_servico + (sum(D(i) for _, i, _ in c.perdas) / CEM) * f.min_por_excecao) / H60)
                           * f.custo_hora * servicos_mes for f in c.funcoes if f.executor != "fundador"), Z)
    fixos_caixa = externos + caixa_contratado + caixa_terceiro - var_contr_caixa
    fixos_econ = externos + custo_econ_h
    return {"tecnologia_infra": tec, "externos": externos, "fixos_economicos": fixos_econ,
            "fixos_caixa": fixos_caixa, "ftes_contratados": ftes,
            "horas_fundador": horas_por_exec["fundador"], "horas_contratado": h_contr,
            "horas_terceiro": horas_por_exec["terceiro"]}


def mensal(c: Cenario, e: Estrutura, servicos_mes: D, reg_pag) -> dict:
    r = razao(c, reg_pag)
    fx = fixos_mensais(c, e, servicos_mes, r)
    ca = r["contribuicao_apos_aquisicao"]
    cc = r["contribuicao_caixa_piloto"] - r["aquisicao_amortizada"]
    res_econ = servicos_mes * ca - fx["fixos_economicos"]
    res_caixa = servicos_mes * cc - fx["fixos_caixa"]
    memo = r["imputado_fundador"] * servicos_mes + sum(
        (f.horas_fixas_mes * f.custo_hora for f in e.funcoes if f.executor == "fundador"), Z)
    return {"servicos_mes": servicos_mes, "gmv": servicos_mes * r["cliente_paga"],
            "memo_custo_imputado_fundador": memo,
            "equilibrio_economico": (fx["fixos_economicos"] / ca) if ca > 0 else None,
            "receita": servicos_mes * r["receita_marilene"],
            "contribuicao_apos_aquisicao_total": servicos_mes * ca,
            "resultado_economico_delegavel": res_econ, "resultado_caixa_piloto": res_caixa,
            **fx}


# ---------------------------------------------------------------- montagem a partir do registro
def funcoes_do_registro(reg, ponto, executor_por_funcao: dict, maturidade: str) -> tuple:
    custo_sac = v(reg, "P01") * v(reg, "P03", ponto) / v(reg, "P04", ponto)
    sup = "O03" if maturidade == "piloto" else "O04"
    return (
        Funcao("atendimento", v(reg, sup, ponto), v(reg, "O05", ponto), Z, custo_sac,
               executor_por_funcao.get("atendimento", "fundador")),
        Funcao("gestao_supervisao", Z, Z, v(reg, "P07", ponto), v(reg, "P06", ponto),
               executor_por_funcao.get("gestao_supervisao", "fundador")),
        Funcao("manutencao_tecnologica", Z, Z, v(reg, "G11", ponto), v(reg, "P05", ponto),
               executor_por_funcao.get("manutencao_tecnologica", "fundador")),
        Funcao("evolucao_tecnologica", Z, Z, v(reg, "G15", ponto), v(reg, "P05", ponto),
               executor_por_funcao.get("evolucao_tecnologica", "fundador")),
        Funcao("financeiro_conciliacao", Z, Z, v(reg, "P12", ponto), v(reg, "P06", ponto),
               executor_por_funcao.get("financeiro_conciliacao", "fundador")),
    )


def perdas_do_registro(reg, ponto) -> tuple:
    nomes = {1: "cancelamento_cliente", 2: "falta_profissional", 3: "retrabalho_garantia", 4: "dano"}
    return tuple((nomes[i], v(reg, f"O1{i}i", ponto), v(reg, f"O1{i}p", ponto)) for i in range(1, 5))


def cenario_do_registro(reg, horas_h: D, ponto: str = "base", maturidade: str = "piloto",
                        executores: dict | None = None, **sobrescritas) -> Cenario:
    """Monta um cenário só com valores do registro v1.1 (ponto: minimo|base|maximo para
    as faixas H; dados publicados ficam no valor publicado). Sobrescritas explícitas
    ficam registradas em `notas`."""
    g = lambda pid: v(reg, pid, ponto if reg[pid]["tipo"] == "faixa_hipotetica" else "base")  # noqa: E731
    executores = executores or {}
    c = Cenario(
        esforco_estimado_h=D(horas_h), horas_contratadas_h=D(horas_h), fator_real=v(reg, "T07"),
        responsavel_excesso="marilene", profissionais=1, dias_por_servico=1,
        modelo_repasse="hora", repasse_hora=g("R08"), repasse_visita=Z, minimo_garantido=Z,
        reembolso_transporte=v(reg, "R09"), gorjeta=Z,
        modo="comissao_sem_reembolso", comissao_pct=g("M01b"), acrescimo_pct=g("M01c"),
        taxa_fixa=g("M02"), hibrido_fixo=g("M04a"), hibrido_pct=g("M04b"),
        preco_fechado=None, desconto_pct=Z, desconto_fin_marilene=v(reg, "M03"), contrafactual=False,
        produto_pagamento="stripe_connect_plataforma", pix_participacao=g("F08"),
        servicos_por_repasse=g("R17") * g("R16") / v(reg, "F12"),
        servicos_prof_mes=g("R17") * g("R16"), perda_fraude_pct=g("F09"),
        mensagens=g("G09"), mensagem_brl=v(reg, "G07b") if "G07b" in reg else None,
        usd_mensagem=v(reg, "G07"), mil_tokens_entrada=g("G04"),
        mil_tokens_saida=g("G05"), usd_1m_entrada=v(reg, "G01", "minimo"),
        usd_1m_saida=v(reg, "G01", "maximo"), cambio=g("G12"), spread_pct=g("G13"), iof_pct=g("G14"),
        perdas=perdas_do_registro(reg, ponto),
        funcoes=funcoes_do_registro(reg, ponto, executores, maturidade),
        base_tributaria="T-A", aliquota_pct=g("X02"),
        cac_cliente=g("K-CAC1"), servicos_por_cliente=g("K-RET1"), cac_profissional=g("K-CAC2"),
        verificacao_profissional=g("S01"), entrevista_min=g("S03"),
        custo_hora_entrevista=v(reg, "P06", ponto), servicos_por_profissional=g("K-RET2"),
        alimentacao_dia=g("R10"), materiais_visita=g("R11"), tributo_proprio_mes=g("R12"),
        deslocamento_dia_min=g("R13"), administrativo_min=g("R14"), visitas_dia=g("R16"),
        notas=tuple(f"{k}={x}" for k, x in sobrescritas.items()),
    )
    return replace(c, **sobrescritas) if sobrescritas else c


def estrutura_do_registro(reg, ponto: str = "base", maturidade: str = "piloto",
                          executores: dict | None = None, degraus: bool = True) -> Estrutura:
    g = lambda pid: v(reg, pid, ponto if reg[pid]["tipo"] == "faixa_hipotetica" else "base")  # noqa: E731
    return Estrutura(
        infraestrutura_usd=g("G10"), contabilidade=v(reg, "P08"), juridico=g("P09"), seguro=g("P10"),
        funcoes=funcoes_do_registro(reg, ponto, executores or {}, maturidade),
        horas_produtivas_fte=g("P04"), custo_fte_mes=v(reg, "P01") * g("P03"),
        fator_terceiro=g("P13"), capacidade_em_degraus=degraus)


def campos_sem_padrao() -> list[str]:
    """Campos econômicos de Cenario com valor padrão (deve ser vazio, exceto 'notas')."""
    from dataclasses import MISSING
    return [f.name for f in fields(Cenario) if f.name != "notas"
            and (f.default is not MISSING or f.default_factory is not MISSING)]


# ================================================================ Bloco 2.1 (parecer 2)
# Indicadores mensais com nomes corretos (item 2) e reconciliação da delegação (item 5).
# As funções `mensal` e `fixos_mensais` acima ficam preservadas para reproduzir os
# Blocos 1.1 e 2. ERRATA: nelas, "resultado_caixa_piloto" usa CAC AMORTIZADO, portanto
# é resultado econômico do piloto com o fundador não remunerado, não desembolso. E os
# degraus de FTE usavam o custo de um atendente (SAC) para todas as funções contratadas,
# o que subestima gestão e tecnologia no caixa.

def humano_por_funcao(c: Cenario, e: Estrutura, servicos_mes: D, grupos: dict | None = None) -> list[dict]:
    """Reconciliação por função: custo econômico contínuo × desembolso em degraus.
    O FTE custa custo_hora × horas produtivas, de modo que a diferença entre as contas é a
    capacidade ociosa do degrau. `grupos` (função -> papel) permite acumular funções
    contratadas num mesmo papel; o papel é pago pela maior hora entre suas funções."""
    inc = sum(D(i) for _, i, _ in c.perdas) / CEM
    var = {f.nome: (f.min_por_servico + inc * f.min_por_excecao) / H60 for f in c.funcoes}
    grupos = grupos or {}
    linhas = []
    for f in e.funcoes:
        horas = f.horas_fixas_mes + var.get(f.nome, Z) * servicos_mes
        linhas.append({"funcao": f.nome, "executor": f.executor, "papel": grupos.get(f.nome, f.nome),
                       "horas_mes": horas, "custo_hora": f.custo_hora,
                       "custo_economico_continuo": horas * f.custo_hora,
                       "ftes": Z, "desembolso_mes": Z, "utilizacao_pct": None,
                       "memo_fundador": horas * f.custo_hora if f.executor == "fundador" else Z})
    papeis = {}
    for ln in linhas:
        if ln["executor"] == "contratado":
            papeis.setdefault(ln["papel"], []).append(ln)
        elif ln["executor"] == "terceiro":
            ln["desembolso_mes"] = ln["custo_economico_continuo"] * e.fator_terceiro
    for papel, lns in papeis.items():
        horas = sum((x["horas_mes"] for x in lns), Z)
        hora = max(x["custo_hora"] for x in lns)
        ftes = D(math.ceil(horas / e.horas_produtivas_fte)) if (e.capacidade_em_degraus and horas > 0) \
            else horas / e.horas_produtivas_fte
        total = ftes * e.horas_produtivas_fte * hora
        for x in lns:  # rateio do desembolso do papel pelas horas
            x["ftes"] = ftes * x["horas_mes"] / horas if horas else Z
            x["desembolso_mes"] = total * x["horas_mes"] / horas if horas else Z
            x["utilizacao_pct"] = horas / (ftes * e.horas_produtivas_fte) * CEM if ftes > 0 else None
    for x in linhas:
        x["capacidade_ociosa_ou_premio"] = x["desembolso_mes"] - x["custo_economico_continuo"] \
            if x["executor"] != "fundador" else Z
    return linhas


def mensal_v2(c: Cenario, e: Estrutura, servicos_mes: D, reg_pag,
              novos_clientes: D, novas_profissionais: D, grupos: dict | None = None) -> dict:
    """Quatro leituras distintas do mesmo mês (parecer 2, item 2):
    - resultado_economico_estabilizado: CAC amortizado, todas as horas pela substituição contínua;
    - resultado_economico_piloto_fundador_nao_remunerado: CAC amortizado, horas do fundador fora;
    - desembolso_efetivo_mes / caixa_operacional_mes: aquisição paga quando ocorre (novas
      clientes e profissionais do mês) e pessoas pagas em degraus de FTE ou por hora (terceiro);
    - operação estabilizada: quando novos_clientes = serviços / (serviços por cliente), o caixa
      e o econômico só diferem por degraus e capacidade ociosa."""
    r = razao(c, reg_pag)
    hum = humano_por_funcao(c, e, servicos_mes, grupos)
    externos = usd_brl(c, e.infraestrutura_usd) + e.contabilidade + e.juridico + e.seguro
    var_sem_hum = r["receita_marilene"] - r["contribuicao_economica"] - r["custo_humano_economico"]
    receita = servicos_mes * r["receita_marilene"]
    variaveis = servicos_mes * var_sem_hum
    hum_econ = sum((h["custo_economico_continuo"] for h in hum), Z)
    hum_desemb = sum((h["desembolso_mes"] for h in hum), Z)
    memo = sum((h["memo_fundador"] for h in hum), Z)
    aquis_amort = servicos_mes * r["aquisicao_amortizada"]
    aquis_efetiva = novos_clientes * c.cac_cliente + novas_profissionais * r["qualificacao_por_profissional"]
    econ_estab = receita - variaveis - hum_econ - externos - aquis_amort
    caixa = receita - variaveis - hum_desemb - externos - aquis_efetiva
    return {
        "servicos_mes": servicos_mes, "receita_marilene": receita, "variaveis_nao_humanos": variaveis,
        "externos_fixos": externos, "humano_economico_continuo": hum_econ, "humano_desembolso": hum_desemb,
        "capacidade_ociosa_ou_premio": hum_desemb - (hum_econ - memo),
        "aquisicao_amortizada": aquis_amort, "aquisicao_efetiva_no_mes": aquis_efetiva,
        "resultado_economico_estabilizado": econ_estab,
        "resultado_economico_piloto_fundador_nao_remunerado": econ_estab + memo,
        "memo_custo_imputado_fundador": memo,
        "caixa_operacional_mes": caixa,
        "desembolso_efetivo_mes": variaveis + hum_desemb + externos + aquis_efetiva,
        "ftes_contratados": sum((h["ftes"] for h in hum), Z),
    }
