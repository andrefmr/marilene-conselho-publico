"""Executa o Bloco 1.1 e grava resultados em resultados/bloco1.1/ (Bloco 1 preservado).
Uso: python3 -I lab/executar_bloco11.py"""
import sys
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import RESULTADOS, gravar_csv  # noqa: E402
import caixa  # noqa: E402
import fronteiras as fr  # noqa: E402
import motor  # noqa: E402
import pagamentos  # noqa: E402
import registro11  # noqa: E402

OUT = RESULTADOS / "bloco1.1"


def d2(x):
    return round(x, 2) if isinstance(x, D) else x


def main():
    reg = registro11.carregar()
    cat = pagamentos.catalogo(reg)
    OUT.mkdir(parents=True, exist_ok=True)
    campos = registro11.CAMPOS
    gravar_csv(OUT / "registro_parametros_v1.1.csv", list(reg.values()), campos)

    # monetização: mesmos repasse e horas, seis regras (parecer 02)
    linhas = []
    for modo in motor.MODOS:
        c = motor.cenario_do_registro(reg, D(4), modo=modo, preco_fechado=D(205))
        r = motor.razao(c, cat)
        linhas.append({"modo": modo, **{k: d2(r[k]) for k in (
            "preco_lista", "cliente_paga", "repasse", "reembolsos", "receita_marilene",
            "comissao_efetiva_sobre_preco_pct", "comissao_efetiva_sobre_servico_pct",
            "acrescimo_efetivo_sobre_repasse_pct", "margem_contribuicao_sobre_receita_pct",
            "contribuicao_economica", "contribuicao_apos_aquisicao")},
            "aviso": "ponto H ilustrativo (4h, registro base); não é proposta"})
    gravar_csv(OUT / "monetizacao_denominadores.csv", linhas)

    # horas (parecer 05)
    linhas = []
    for fator in (D("0.7"), D(1), D("1.3")):
        for resp in ("marilene", "cliente_ampliou_escopo"):
            c = motor.cenario_do_registro(reg, D(4), modo="preco_fechado", preco_fechado=D(205),
                                          fator_real=fator, responsavel_excesso=resp)
            r = motor.razao(c, cat)
            p = motor.profissional(c, r)
            linhas.append({"fator_real": fator, "responsavel_excesso": resp,
                           **{k: d2(r[k]) for k in ("h_esforco_estimado", "h_contratadas", "h_trabalhadas",
                                                    "h_remuneradas", "h_cobradas", "h_excesso_absorvido_marilene",
                                                    "cliente_paga", "repasse", "contribuicao_economica")},
                           "h_comprometidas_prof": d2(p["horas_comprometidas"]),
                           "nota": "preço fechado: ampliação pela cliente exigiria novo orçamento (não modelado como cobrança automática)"
                           if resp != "marilene" else ""})
    gravar_csv(OUT / "horas_e_dimensionamento.csv", linhas)

    # fronteiras (parecer 07)
    linhas = []
    base = motor.cenario_do_registro(reg, D(4))
    pf = replace(base, modo="preco_fechado", preco_fechado=D(205))
    for nome, f in [
        ("repasse_max_antes_aquisicao_P205", fr.repasse_maximo(pf, cat, "antes_aquisicao")),
        ("repasse_max_apos_aquisicao_P205", fr.repasse_maximo(pf, cat, "apos_aquisicao")),
        ("preco_min_antes_aquisicao_r30", fr.preco_minimo(base, cat, "antes_aquisicao")),
        ("preco_min_apos_aquisicao_r30", fr.preco_minimo(base, cat, "apos_aquisicao")),
        ("comissao_min_sem_reembolso_antes", fr.comissao_minima(base, cat, "antes_aquisicao")),
        ("comissao_min_sem_reembolso_apos", fr.comissao_minima(base, cat, "apos_aquisicao")),
        ("comissao_min_total_apos", fr.comissao_minima(replace(base, modo="comissao_total"), cat)),
    ]:
        linhas.append({"fronteira": nome, "variavel": f.variavel, "dominio": f"{f.dominio[0]}–{f.dominio[1]}",
                       "raizes": " ".join(str(x) for x in f.raizes), "status": f.status,
                       "precisao_ok": f.precisao_ok, "aviso": "ponto H ilustrativo"})
    linhas.append({"fronteira": "cac_max_cliente_P205", "variavel": "cac_cliente", "dominio": "",
                   "raizes": d2(fr.cac_maximo(pf, cat)), "status": "linear em CAC", "precisao_ok": True,
                   "aviso": "ponto H ilustrativo"})
    for conta, ex in [("resultado_economico_delegavel", {}),
                      ("resultado_caixa_piloto", {}),
                      ("resultado_caixa_piloto", {k: "contratado" for k in ("atendimento", "gestao_supervisao")}),
                      ("resultado_caixa_piloto", {k: "terceiro" for k in ("manutencao_tecnologica", "evolucao_tecnologica")})]:
        c = replace(pf, funcoes=motor.funcoes_do_registro(reg, "base", ex, "piloto"))
        e = motor.estrutura_do_registro(reg, executores=ex)
        x = fr.equilibrio_mensal(c, e, cat, conta=conta)
        linhas.append({"fronteira": f"equilibrio_{conta}_" + ("_".join(f"{k}={v}" for k, v in ex.items()) or "fundador_executa"),
                       "variavel": "servicos_mes", "dominio": "1–5000", "raizes": x.get("n"),
                       "status": x["status"], "precisao_ok": True, "aviso": "ponto H ilustrativo; não é meta"})
    gravar_csv(OUT / "fronteiras_nao_lineares.csv", linhas)

    # caixa (parecer 06)
    e = motor.estrutura_do_registro(reg)
    linhas = []
    for cc in caixa.cenarios_padrao(reg, D(100)):
        x = caixa.simular(pf, e, cat, cc)
        linhas.append({k: d2(v) for k, v in x.items()} | {"aviso": "100 serviços/mês iniciais, H; não é previsão"})
    gravar_csv(OUT / "caixa_picos.csv", linhas)
    print("Bloco 1.1: resultados em", OUT)


if __name__ == "__main__":
    main()
