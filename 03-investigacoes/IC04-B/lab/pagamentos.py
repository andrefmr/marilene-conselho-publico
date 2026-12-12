"""Catálogo de pagamentos (Bloco 1.1, parecer 03).

Cada produto define TODOS os seus componentes a partir do registro. Não há
como misturar tarifas de fornecedores: o motor recebe só o nome do produto.
Componentes sem valor verificado entram por substituto H explícito e saem
marcados em `nao_verificados`.

Componentes: cobrança (Pix e cartão), split, conta ativa, repasse (lote),
antecipação e estorno.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal as D

from registro11 import v

Z, UM, CEM = D(0), D(1), D(100)


@dataclass(frozen=True)
class Produto:
    nome: str
    pix_pct: D            # % sobre a cobrança Pix
    pix_fixo: D           # BRL por cobrança Pix
    cartao_pct: D
    cartao_fixo: D
    split_fixo: D         # BRL por transação dividida
    conta_ativa_mes: D    # BRL por profissional com repasse no mês
    repasse_pct: D        # % sobre o valor repassado
    repasse_fixo: D       # BRL por lote de repasse
    franquia_repasses: D | None   # repasses/mês sem tarifa (None = sem franquia)
    estorno_fixo: D       # BRL por estorno
    tarifa_devolvida_no_estorno: bool
    nao_verificados: tuple
    fontes: tuple


def catalogo(reg, ponto: str = "base") -> dict[str, Produto]:
    return {
        "stripe_connect_plataforma": Produto(
            "stripe_connect_plataforma",
            pix_pct=v(reg, "F03"), pix_fixo=Z,
            cartao_pct=v(reg, "F01"), cartao_fixo=v(reg, "F02"),
            split_fixo=Z,  # no Connect o split é o próprio repasse (F06, F07)
            conta_ativa_mes=v(reg, "F06"),
            repasse_pct=v(reg, "F07"), repasse_fixo=v(reg, "F07b"),
            franquia_repasses=None, estorno_fixo=Z, tarifa_devolvida_no_estorno=False,
            nao_verificados=("antecipacao (F17)", "contestacao de cartao (E13a)"),
            fontes=("F01", "F02", "F03", "F06", "F07", "F07b")),
        "asaas_split": Produto(
            "asaas_split",
            pix_pct=Z, pix_fixo=v(reg, "F04"),
            cartao_pct=v(reg, "F05"), cartao_fixo=v(reg, "F05b"),
            split_fixo=v(reg, "F14", ponto),
            conta_ativa_mes=Z,
            repasse_pct=Z, repasse_fixo=v(reg, "F16", ponto),
            franquia_repasses=v(reg, "F18"),
            estorno_fixo=v(reg, "F19"), tarifa_devolvida_no_estorno=False,
            nao_verificados=("split (F13→F14)", "transferencia apos franquia (F15→F16)",
                             "antecipacao (F17)"),
            fontes=("F04", "F05", "F05b", "F14", "F16", "F18", "F19")),
    }


def custos(prod: Produto, cobrado: D, a_repassar: D, n_prof: int, pix_part: D,
           servicos_por_repasse: D, servicos_prof_mes: D, repasses_mes_total: D | None = None) -> dict:
    """Custos de pagamento de UM serviço, rateando lote e conta ativa.
    repasses_mes_total: repasses da conta no mês, para aplicar a franquia (Asaas)."""
    if not (Z <= pix_part <= CEM):
        raise ValueError("participação do Pix fora de 0–100")
    if servicos_por_repasse <= 0 or servicos_prof_mes <= 0:
        raise ValueError("denominadores de rateio devem ser positivos")
    n = D(n_prof)
    p = pix_part / CEM
    cobranca = p * (cobrado * prod.pix_pct / CEM + prod.pix_fixo) \
        + (UM - p) * (cobrado * prod.cartao_pct / CEM + prod.cartao_fixo)
    split = prod.split_fixo
    fator_franquia = UM
    if prod.franquia_repasses is not None and repasses_mes_total:
        excedente = max(repasses_mes_total - prod.franquia_repasses, Z)
        fator_franquia = excedente / repasses_mes_total
    repasse = a_repassar * prod.repasse_pct / CEM \
        + n * prod.repasse_fixo * fator_franquia / servicos_por_repasse
    conta = n * prod.conta_ativa_mes / servicos_prof_mes
    return {"cobranca": cobranca, "split": split, "repasse_lote": repasse,
            "conta_ativa": conta, "total": cobranca + split + repasse + conta,
            "produto": prod.nome, "nao_verificados": prod.nao_verificados}
