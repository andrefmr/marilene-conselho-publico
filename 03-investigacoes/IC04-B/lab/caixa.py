"""Fluxo de caixa diário e picos de necessidade (Bloco 1.1, parecer 06).

Separa o CAC amortizado (economia unitária) do desembolso efetivo de aquisição
(caixa): no caixa, a aquisição sai quando a cliente ou a profissional entra.
Simula dia a dia: recebimentos com prazo de liquidação por meio de pagamento,
repasses em lote, fixos no dia 1 de cada mês, estornos em choque e crescimento.
Retorna o saldo mínimo acumulado (pico de necessidade) e o dia em que ocorre.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal as D

import motor

Z, UM, CEM = D(0), D(1), D(100)


@dataclass(frozen=True)
class CenarioCaixa:
    nome: str
    servicos_mes_inicial: D
    crescimento_pct_mes: D        # W02
    dias: int
    dias_pix: int                 # F10
    dias_cartao: int              # F11
    intervalo_repasse_dias: int   # 1 = diário, 7 = semanal
    choque_estorno_pct: D         # W03, aplicado no mês 2
    clientes_novos_por_servico: D # fração de serviços de clientes novos (1/K-RET1)
    profissionais_novas_por_servico: D
    pix_override: D | None = None  # participação do Pix forçada no cenário
    volume_max: D | None = None    # teto do volume mensal (fim da rampa)


def simular(c: motor.Cenario, e: motor.Estrutura, cat, cc: CenarioCaixa) -> dict:
    if cc.pix_override is not None:
        from dataclasses import replace
        c = replace(c, pix_participacao=cc.pix_override)
    r = motor.razao(c, cat)
    pix = c.pix_participacao / CEM
    receb_unit = r["cliente_paga"] - r["pagamentos"]    # tarifas retidas na liquidação
    repasse_unit = r["repasse"] + r["reembolsos"] + r["gorjeta"]
    var_saida = (r["fraude_contestacao"] + r["mensageria"] + r["ia"] + r["perdas_excecao"]
                 + r["tributos"] + r["custo_humano_caixa"])
    entradas = [Z] * (cc.dias + 40)
    saidas = [Z] * (cc.dias + 40)
    a_repassar = Z
    saldo, minimo, dia_min = Z, Z, 0
    for d in range(cc.dias):
        mes = d // 30
        volume_mes = cc.servicos_mes_inicial * (UM + cc.crescimento_pct_mes / CEM) ** mes
        if cc.volume_max is not None:
            volume_mes = min(volume_mes, cc.volume_max)
        n = volume_mes / D(30)
        entradas[d + cc.dias_pix] += n * receb_unit * pix
        entradas[d + cc.dias_cartao] += n * receb_unit * (UM - pix)
        a_repassar += n * repasse_unit
        saidas[d] += n * var_saida
        # aquisição efetiva (caixa), não amortizada
        saidas[d] += n * cc.clientes_novos_por_servico * c.cac_cliente
        saidas[d] += n * cc.profissionais_novas_por_servico * r["qualificacao_por_profissional"]
        if d % 30 == 0:
            fx = motor.fixos_mensais(c, e, volume_mes, r)
            saidas[d] += fx["fixos_caixa"]
            if mes == 1 and cc.choque_estorno_pct > 0:
                saidas[d] += volume_mes * r["cliente_paga"] * cc.choque_estorno_pct / CEM
        if (d + 1) % cc.intervalo_repasse_dias == 0:
            saidas[d] += a_repassar
            a_repassar = Z
        saldo += entradas[d] - saidas[d]
        if saldo < minimo:
            minimo, dia_min = saldo, d
    return {"cenario": cc.nome, "saldo_minimo": minimo, "dia_do_pico": dia_min,
            "necessidade_de_caixa": -minimo, "saldo_final": saldo}


def cenarios_padrao(reg, servicos_mes: D) -> list[CenarioCaixa]:
    from registro11 import v
    novos_c = UM / v(reg, "K-RET1")
    novos_p = UM / v(reg, "K-RET2")
    base = dict(servicos_mes_inicial=servicos_mes, dias=120, clientes_novos_por_servico=novos_c,
                profissionais_novas_por_servico=novos_p)
    return [
        CenarioCaixa("base_pix_80_semanal", crescimento_pct_mes=Z, dias_pix=1, dias_cartao=30,
                     intervalo_repasse_dias=7, choque_estorno_pct=Z, **base),
        CenarioCaixa("cartao_100_repasse_diario", crescimento_pct_mes=Z, dias_pix=1, dias_cartao=30,
                     intervalo_repasse_dias=1, choque_estorno_pct=Z, pix_override=Z, **base),
        CenarioCaixa("crescimento_W02_base", crescimento_pct_mes=v(reg, "W02"), dias_pix=1,
                     dias_cartao=30, intervalo_repasse_dias=7, choque_estorno_pct=Z, **base),
        CenarioCaixa("crescimento_W02_max_repasse_diario", crescimento_pct_mes=v(reg, "W02", "maximo"),
                     dias_pix=2, dias_cartao=30, intervalo_repasse_dias=1, choque_estorno_pct=Z, **base),
        CenarioCaixa("choque_estorno_W03_max", crescimento_pct_mes=Z, dias_pix=1, dias_cartao=30,
                     intervalo_repasse_dias=7, choque_estorno_pct=v(reg, "W03", "maximo"), **base),
    ]
