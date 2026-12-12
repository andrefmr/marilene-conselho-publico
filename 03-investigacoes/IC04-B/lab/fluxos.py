"""Motor de fluxos financeiros da IC04-B (por serviço e por mês).

Cadeia: cliente -> repasse -> receita da Marilene -> descontos e quem os financia
-> custos variáveis -> contribuição -> fixos -> resultado -> caixa.

Princípios:
- cada real pago pela cliente tem exatamente um destino (conservação);
- a receita da Marilene já é líquida do repasse: o repasse nunca é subtraído de novo;
- custo de pagamento incide uma vez por cobrança; custo de repasse, uma vez por lote;
- duas contas: caixa do piloto (horas do fundador como memória, sem desembolso) e
  economia delegável (todas as horas precificadas, fundador = 0). As horas totais
  são as mesmas nas duas contas: nunca fundador + substituto na mesma tarefa;
- base tributária é cenário (T-A receita própria, T-B valor cobrado): o split não a define;
- nada aqui é preço, repasse ou taxa recomendados.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal as D

Z = D(0)
UM = D(1)
CEM = D(100)


def pct(x) -> D:
    return D(x) / CEM


@dataclass
class Servico:
    """Parâmetros de um serviço. Percentuais em pontos (20 = 20%)."""
    # serviço e profissional
    horas_profissional: D = D(4)          # horas-profissional pagas (bloco contratado, D05)
    profissionais: int = 1
    repasse_hora: D = D(30)               # R08
    adicional_fixo_visita: D = Z          # parte fixa por profissional, se houver
    reembolso_transporte: D = D("18.76")  # por profissional (R09)
    reembolso_pago_pela_cliente: bool = True
    gorjeta: D = Z
    # monetização
    modo_receita: str = "pct_total"       # pct_total | pct_servico | fixa | preco_fechado
    taxa_pct: D = D(20)                   # M01
    taxa_fixa: D = D(30)                  # M02
    preco_fechado: D | None = None
    desconto_pct: D = Z
    desconto_financiado_marilene: D = UM  # M03 (fração)
    # pagamento
    gateway: str = "stripe"               # stripe | asaas
    pix_participacao: D = D(80)           # F08
    pix_pct: D = D("1.19")                # F03
    pix_fixo_asaas: D = D("2.15")         # F04
    cartao_pct: D = D("3.99")             # F01 (asaas: 2.99)
    cartao_fixo: D = D("0.39")            # F02 (asaas: 0.49)
    repasse_custo_pct: D = D("0.25")      # F07
    repasse_custo_fixo: D = D("0.67")     # F07
    conta_ativa_mes: D = D(6)             # F06
    servicos_por_repasse: D = D(2)        # serviços da profissional por lote de repasse
    servicos_prof_mes: D = D(10)          # serviços da profissional por mês (R17 × R16)
    perda_contestacao_pct: D = D("0.3")   # F09
    # tecnologia
    mensagens_faturaveis: D = D(10)       # G09
    usd_mensagem: D = D("0.0068")         # G07
    mil_tokens_entrada: D = D(150)        # G04
    mil_tokens_saida: D = D(15)           # G05
    usd_1m_entrada: D = D(1)              # G06
    usd_1m_saida: D = D(5)
    cambio: D = D("5.5")                  # G12
    spread_pct: D = D(2)                  # G13
    iof_pct: D = D("3.5")                 # G14
    # operação
    suporte_min: D = D(25)                # O03/O04
    custo_hora_suporte: D = D(30)         # P01 × P03 / P04 aprox.
    suporte_pelo_fundador: bool = True
    excecao_pct: D = D(8)                 # O01
    perda_excecao: D = D(40)              # O02
    excecao_min: D = D(30)                # O05
    # tributos (cenário)
    base_tributaria: str = "T-A"          # X03
    aliquota_pct: D = D(11)               # X02
    # aquisição (nível 2)
    cac_cliente: D = D(80)                # K-CAC1
    servicos_por_cliente: D = D(4)        # K-RET1
    cac_profissional: D = D(150)          # K-CAC2
    servicos_por_profissional_vida: D = D(40)
    # custos próprios da profissional (para hora líquida)
    alimentacao_dia: D = D(15)            # R10
    materiais_visita: D = Z               # R11
    tributo_proprio_mes: D = D(85)        # R12
    deslocamento_dia_min: D = D(120)      # R13
    administrativo_min: D = D(15)         # R14
    visitas_dia: D = UM                   # R16
    extras: dict = field(default_factory=dict)


def custo_usd_brl(s: Servico, usd: D) -> D:
    return usd * s.cambio * (UM + pct(s.spread_pct)) * (UM + pct(s.iof_pct))


def razao(s: Servico) -> dict:
    """Ledger de um serviço concluído. Retorna todos os componentes em BRL (Decimal)."""
    n = D(s.profissionais)
    valor_prof = s.repasse_hora * s.horas_profissional + s.adicional_fixo_visita * n
    reemb = s.reembolso_transporte * n if s.reembolso_pago_pela_cliente else Z

    if s.modo_receita == "pct_total":
        preco = (valor_prof + reemb) / (UM - pct(s.taxa_pct))
    elif s.modo_receita == "pct_servico":
        preco = valor_prof * (UM + pct(s.taxa_pct)) + reemb
    elif s.modo_receita == "fixa":
        preco = valor_prof + reemb + s.taxa_fixa
    elif s.modo_receita == "preco_fechado":
        if s.preco_fechado is None:
            raise ValueError("preco_fechado exige valor")
        preco = s.preco_fechado
    else:
        raise ValueError(s.modo_receita)
    taxa_bruta = preco - valor_prof - reemb          # parcela contratual da Marilene

    desconto = preco * pct(s.desconto_pct)
    d_marilene = desconto * s.desconto_financiado_marilene
    d_prof = desconto - d_marilene
    cliente_paga = preco - desconto + s.gorjeta
    repasse = valor_prof - d_prof
    receita = taxa_bruta - d_marilene                # receita econômica de intermediação

    # pagamento (uma vez por cobrança, sobre o total cobrado)
    pix = pct(s.pix_participacao)
    if s.gateway == "stripe":
        c_pix = cliente_paga * pct(s.pix_pct)
    else:
        c_pix = s.pix_fixo_asaas
    c_cartao = cliente_paga * pct(s.cartao_pct) + s.cartao_fixo
    processamento = pix * c_pix + (UM - pix) * c_cartao
    # repasse: por lote e por conta ativa, rateado pelos serviços
    a_repassar = repasse + reemb + s.gorjeta
    custo_repasse = (a_repassar * pct(s.repasse_custo_pct)
                     + n * s.repasse_custo_fixo / s.servicos_por_repasse
                     + n * s.conta_ativa_mes / s.servicos_prof_mes)
    contestacao = cliente_paga * pct(s.perda_contestacao_pct)
    mensageria = custo_usd_brl(s, s.mensagens_faturaveis * s.usd_mensagem)
    ia = custo_usd_brl(s, (s.mil_tokens_entrada * s.usd_1m_entrada
                           + s.mil_tokens_saida * s.usd_1m_saida) / D(1000))
    # horas humanas (as mesmas nas duas contas)
    horas_humanas = (s.suporte_min + pct(s.excecao_pct) * s.excecao_min) / D(60)
    custo_humano = horas_humanas * s.custo_hora_suporte
    perdas_excecao = pct(s.excecao_pct) * s.perda_excecao
    # tributos (cenário de base)
    if s.base_tributaria == "T-A":
        base_trib = receita
    elif s.base_tributaria == "T-B":
        base_trib = cliente_paga - s.gorjeta
    else:
        raise ValueError(s.base_tributaria)
    tributos = max(base_trib, Z) * pct(s.aliquota_pct)

    variaveis_sem_humano = (processamento + custo_repasse + contestacao + mensageria
                            + ia + perdas_excecao + tributos)
    contrib_econ = receita - variaveis_sem_humano - custo_humano
    caixa_humano = Z if s.suporte_pelo_fundador else custo_humano
    imputado_fundador = custo_humano if s.suporte_pelo_fundador else Z
    contrib_caixa = receita - variaveis_sem_humano - caixa_humano

    aquis = s.cac_cliente / s.servicos_por_cliente + n * s.cac_profissional / s.servicos_por_profissional_vida
    return {
        "preco_lista": preco, "desconto": desconto, "desconto_marilene": d_marilene,
        "desconto_profissional": d_prof, "cliente_paga": cliente_paga,
        "valor_profissional": valor_prof, "repasse": repasse, "reembolsos": reemb,
        "gorjeta": s.gorjeta, "taxa_bruta": taxa_bruta, "receita_marilene": receita,
        "processamento": processamento, "custo_repasse": custo_repasse,
        "contestacao": contestacao, "mensageria": mensageria, "ia": ia,
        "perdas_excecao": perdas_excecao, "tributos": tributos, "base_tributavel": base_trib,
        "horas_humanas": horas_humanas, "custo_humano": custo_humano,
        "custo_humano_caixa": caixa_humano, "imputado_fundador": imputado_fundador,
        "contribuicao_caixa_piloto": contrib_caixa,
        "contribuicao_economica": contrib_econ,
        "aquisicao_amortizada": aquis,
        "contribuicao_apos_aquisicao": contrib_econ - aquis,
    }


def profissional(s: Servico, r: dict | None = None) -> dict:
    """Bruto, líquido e horas por profissional (iguais entre profissionais do serviço)."""
    r = r or razao(s)
    n = D(s.profissionais)
    bruto = (r["repasse"] + r["reembolsos"] + r["gorjeta"]) / n
    # transporte do dia: ida e volta + meio trajeto por visita adicional [H], rateado
    transporte = (s.reembolso_transporte * (UM + (s.visitas_dia - UM) / 2)) / s.visitas_dia
    custos = (transporte + s.alimentacao_dia / s.visitas_dia + s.materiais_visita
              + s.tributo_proprio_mes / s.servicos_prof_mes)
    liquido = bruto - custos
    h_trab = s.horas_profissional / n
    h_comp = h_trab + (s.deslocamento_dia_min / s.visitas_dia + s.administrativo_min) / D(60)
    return {"bruto": bruto, "custos_proprios": custos, "liquido": liquido,
            "horas_trabalhadas": h_trab, "horas_comprometidas": h_comp,
            "liquido_hora_trabalhada": liquido / h_trab,
            "liquido_hora_comprometida": liquido / h_comp}


@dataclass
class Estrutura:
    """Custos fixos mensais (BRL, exceto onde indicado)."""
    tecnologia_usd: D = D(60)          # G10
    manutencao_h: D = D(12)            # G11
    custo_hora_tecnico: D = D(120)     # P05
    contabilidade: D = D(310)          # P08
    juridico: D = D(300)               # P09
    seguro: D = D(150)                 # P10
    gestao_h: D = D(60)                # P07
    custo_hora_gestao: D = D(50)       # P06
    fundador_executa_gestao_e_tecnica: bool = True   # piloto


def mensal(s: Servico, e: Estrutura, servicos_mes: D) -> dict:
    r = razao(s)
    tec = custo_usd_brl(s, e.tecnologia_usd)
    horas_fixas_custo = e.manutencao_h * e.custo_hora_tecnico + e.gestao_h * e.custo_hora_gestao
    fixos_externos = tec + e.contabilidade + e.juridico + e.seguro
    fixos_econ = fixos_externos + horas_fixas_custo
    fixos_caixa = fixos_externos + (Z if e.fundador_executa_gestao_e_tecnica else horas_fixas_custo)
    memo_fundador = (servicos_mes * r["imputado_fundador"]
                     + (horas_fixas_custo if e.fundador_executa_gestao_e_tecnica else Z))
    c_econ = r["contribuicao_economica"] - r["aquisicao_amortizada"]
    c_caixa = r["contribuicao_caixa_piloto"] - r["aquisicao_amortizada"]
    res_econ = servicos_mes * c_econ - fixos_econ
    res_caixa = servicos_mes * c_caixa - fixos_caixa
    return {
        "servicos_mes": servicos_mes, "gmv": servicos_mes * r["cliente_paga"],
        "receita": servicos_mes * r["receita_marilene"],
        "fixos_economicos": fixos_econ, "fixos_caixa": fixos_caixa,
        "resultado_economico_delegavel": res_econ, "resultado_caixa_piloto": res_caixa,
        "memo_custo_imputado_fundador": memo_fundador,
        "equilibrio_economico_servicos": (fixos_econ / c_econ) if c_econ > 0 else None,
        "equilibrio_caixa_servicos": (fixos_caixa / c_caixa) if c_caixa > 0 else None,
    }


def capital_giro(s: Servico, servicos_mes: D, dias_pix: D = UM, dias_cartao: D = D(30),
                 repasses_mes: D = D("4.33")) -> D:
    """Necessidade de capital de giro (BRL) quando a profissional recebe antes da Marilene.
    Prazo médio de repasse ≈ metade do intervalo entre repasses. [I]"""
    r = razao(s)
    pix = pct(s.pix_participacao)
    prazo_receb = pix * dias_pix + (UM - pix) * dias_cartao
    prazo_repasse = D(30) / repasses_mes / 2
    diario = servicos_mes / D(30) * (r["repasse"] + r["reembolsos"] + r["gorjeta"])
    return diario * max(prazo_receb - prazo_repasse, Z)


def fronteira_linear(f, x0: D, x1: D, tol: D = D("0.0000001")):
    """Raiz de f linear em x (f(x*) = 0). Verifica a linearidade num terceiro ponto.
    Retorna (x*, linear?)."""
    f0, f1 = f(x0), f(x1)
    if f1 == f0:
        return None, True
    xr = x0 - f0 * (x1 - x0) / (f1 - f0)
    x2 = (x0 + x1) / 2
    f2 = f(x2)
    prev = f0 + (f1 - f0) * (x2 - x0) / (x1 - x0)
    # linear no intervalo e raiz confirmada (pisos como tributo ≥ 0 quebram a linearidade)
    ok = abs(f2 - prev) <= tol * max(UM, abs(f2)) and abs(f(xr)) <= D("0.000001")
    return xr, ok
