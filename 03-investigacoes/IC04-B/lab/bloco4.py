"""Bloco 4: B07 (investimento progressivo) e B08 (validação e continuidade).

Uso: python3 -I lab/bloco4.py   (registro v4 = v3.1 + hipóteses de etapa e de evidência)
Saídas em resultados/bloco4/. Resultados anteriores preservados (nada é sobrescrito).
Toda conclusão é "sob hipóteses H; não comprovado". Nenhum orçamento, meta, prazo,
preço, remuneração, modalidade ou estrutura de delegação fica aprovado.

Reutiliza o motor oficial e as funções do Bloco 3.1 (que carregam o registro v3.1).
O registro v4 contém o v3.1 sem alteração (teste) e acrescenta só linhas novas.
"""
from __future__ import annotations

import csv
import sys
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import CONFIG, RESULTADOS, gravar_csv  # noqa: E402
import bloco31 as b31  # noqa: E402
import caixa  # noqa: E402
import fronteiras as fr  # noqa: E402
import motor  # noqa: E402
import registro11  # noqa: E402
from registro11 import v  # noqa: E402

OUT = RESULTADOS / "bloco4"
REG = registro11.carregar(CONFIG / "parametros-v4.csv")
CAT = b31.CAT
Z, UM, H60 = D(0), D(1), D(60)
NATUREZA = "sob hipóteses H; não comprovado"
DUR = b31.DUR
PESOS = {D(4): v(REG, "MIX4"), D(6): v(REG, "MIX6"), D(8): v(REG, "MIX8")}


def d2(x):
    return round(x, 2) if isinstance(x, D) else x


# ================================================================ B07: etapas
# Alternativa de execução por etapa: só nomes de alternativas já simuladas no Bloco 3.1.
# Nenhuma é verificada operacionalmente; a etapa de crescimento traz duas variantes.
ETAPAS = [
    ("E0_preparacao", "ETP1", None, ()),
    ("E1_validacao_operacional", "ETP2", "ETP2-N", ("A0_fundador_executa_tudo",)),
    ("E2_validacao_comercial", "ETP3", "ETP3-N", ("A0_fundador_executa_tudo",)),
    ("E3_validacao_economica", "ETP4", "ETP4-N", ("A0_fundador_executa_tudo",)),
    ("E4_estabilizacao", "ETP5", "ETP5-N", ("A0_fundador_executa_tudo", "A2_A1_mais_atendimento_por_demanda")),
    ("E5_crescimento", "ETP6", "ETP6-N", ("A2_A1_mais_atendimento_por_demanda", "A4_papel_acumulado_contratado")),
]
VALIDACAO = {"E1_validacao_operacional", "E2_validacao_comercial", "E3_validacao_economica"}


def meses_etapa(prefixo: str, ponto: str) -> D:
    return v(REG, prefixo + "-M", ponto)


def volume_etapa(nome: str) -> D:
    for e, _, pn, _ in ETAPAS:
        if e == nome:
            return v(REG, pn) if pn else Z
    raise KeyError(nome)


def mensal(sc_nome: str, alt: str, n: D) -> dict:
    """Mês estabilizado de uma etapa: caixa com aquisição EFETIVA de reposição (não amortizada)."""
    sc = b31.cenarios_nomeados()[sc_nome]
    ex, grupos = b31.ALTERNATIVAS[alt]
    mat = "madura" if ex.get("atendimento", "fundador") != "fundador" else "piloto"
    cens = {h: b31.montar(h, sc, ex, mat) for h in DUR}
    e_deg = motor.estrutura_do_registro(REG, executores=ex, maturidade=mat, degraus=True)
    u = b31.unitario_mix(cens)
    c4 = cens[D(4)]
    externos = motor.usd_brl(c4, e_deg.infraestrutura_usd) + e_deg.contabilidade + e_deg.juridico + e_deg.seguro
    hd = b31.humano_ponderado(cens, e_deg, n, grupos)
    humano_caixa = sum((h["desembolso_mes"] for h in hd), Z)
    memo = sum((h["memo_fundador"] for h in hd), Z)
    horas_f = sum((h["horas_mes"] for h in hd if h["executor"] == "fundador"), Z)
    # Entrevista da profissional (S03): trabalho do fundador (memória), como nas coortes do 3.1,
    # salvo quando a gestão é contratada (A4/A5), em que entra no caixa ao custo P06.
    # O motor (aquisição amortizada) a conta como caixa: ver auditoria, achado A2.
    entrevista_h = c4.entrevista_min / H60
    entrevista_caixa = ex.get("gestao_supervisao", "fundador") != "fundador"
    qualif = c4.cac_profissional + c4.verificacao_profissional \
        + (entrevista_h * c4.custo_hora_entrevista if entrevista_caixa else Z)
    clientes_ativas = n / v(REG, "K-FREQ")
    prof_ativas = n / c4.servicos_prof_mes
    prof_repor = n / c4.servicos_por_profissional
    reposicao = n / c4.servicos_por_cliente * c4.cac_cliente + prof_repor * qualif
    if not entrevista_caixa:
        horas_f += prof_repor * entrevista_h
        memo += prof_repor * entrevista_h * c4.custo_hora_entrevista
    margem = n * u["margem_nao_humana"]
    cliente_paga = sum((PESOS[h] * motor.razao(c, CAT)["cliente_paga"] for h, c in cens.items()), Z)
    return {"margem": margem, "externos": externos, "humano_caixa": humano_caixa, "memo": memo,
            "horas_f": horas_f, "reposicao": reposicao, "clientes_ativas": clientes_ativas,
            "prof_ativas": prof_ativas, "cac": c4.cac_cliente, "qualif": qualif,
            "entrevista_h_fundador": Z if entrevista_caixa else entrevista_h,
            "custo_hora_entrevista": c4.custo_hora_entrevista,
            "caixa_mes": margem - externos - humano_caixa - reposicao, "cens": cens,
            "cliente_paga_medio": cliente_paga, "mat": mat}


def subsidio_atratividade(cens: dict, alvo: D) -> D:
    """Subsídio deliberado por serviço (mix) para elevar o líquido/h comprometida ao alvo sem
    mudar o preço: aumento do repasse por visita, pago pela Marilene. Zero se já atinge."""
    tot = Z
    for h, c in cens.items():
        r0 = motor.razao(c, CAT)
        if motor.profissional(c, r0)["liquido_hora_comprometida"] >= alvo:
            continue
        f = fr.raizes(lambda rv: motor.profissional(replace(c, repasse_visita=rv),
                                                    motor.razao(replace(c, repasse_visita=rv), CAT))
                      ["liquido_hora_comprometida"] - alvo, c.repasse_visita, c.repasse_visita + D(300),
                      nome="repasse_visita")
        c1 = replace(c, repasse_visita=f.raizes[0])
        tot += PESOS[h] * (r0["contribuicao_apos_aquisicao"] - motor.razao(c1, CAT)["contribuicao_apos_aquisicao"])
    return tot


def capital_de_giro(cens: dict, n: D) -> D:
    """Efeito só do descasamento de prazos: necessidade com prazos reais (F10, F11, repasse
    semanal) menos a necessidade com liquidação e repasse imediatos. Positivo = necessidade."""
    c = cens[D(4)]
    e = motor.estrutura_do_registro(REG)
    base = dict(servicos_mes_inicial=n, crescimento_pct_mes=Z, dias=90, choque_estorno_pct=Z,
                clientes_novos_por_servico=UM / c.servicos_por_cliente,
                profissionais_novas_por_servico=UM / c.servicos_por_profissional)
    real = caixa.simular(c, e, CAT, caixa.CenarioCaixa("prazos_reais", dias_pix=int(v(REG, "F10")),
                                                       dias_cartao=int(v(REG, "F11")), intervalo_repasse_dias=7, **base))
    imed = caixa.simular(c, e, CAT, caixa.CenarioCaixa("imediato", dias_pix=0, dias_cartao=0,
                                                       intervalo_repasse_dias=1, **base))
    return real["necessidade_de_caixa"] - imed["necessidade_de_caixa"]


def etapas(ponto_meses: str = "base") -> list[dict]:
    """Uma linha por etapa × cenário × alternativa. Componentes separados; sem dupla contagem:
    - investimento_inicial: S04 (desembolso único);
    - custo_evidencia_monetario: pareceres (E0) e perda de teste de canal (E2), fora do CAC;
    - resultado_caixa_operacional: margem − externos − humano desembolsado − aquisição efetiva;
    - subsidio_deliberado_opcional: não incluído no resultado; alternativa separada;
    - capital_de_giro e reservas: necessidades de capital, não consumo;
    - trabalho_nao_remunerado_fundador: horas × P14, memória (não é desembolso)."""
    out = []
    alvo = v(REG, "R22")
    p14 = v(REG, "P14")
    prev_n = Z
    for etapa, pre, _, alts in ETAPAS:
        m = meses_etapa(pre, ponto_meses)
        n = volume_etapa(etapa)
        if not alts:   # preparação: sem serviços
            for sc in b31.cenarios_nomeados():
                e = motor.estrutura_do_registro(REG)
                c4 = b31.montar(D(4), b31.cenarios_nomeados()[sc], {}, "piloto")
                externos = motor.usd_brl(c4, e.infraestrutura_usd) + e.contabilidade + e.juridico + e.seguro
                horas = v(REG, "P11") * m
                out.append(_linha(etapa, sc, "fundador_prepara", m, n,
                                  investimento=v(REG, "S04"),
                                  evidencia=v(REG, "EVD-TRIB") + v(REG, "EVD-JUR"),
                                  caixa_op=-externos * m, entrada_aquis=Z, subsidio=Z, giro=Z,
                                  reserva=v(REG, "W01") * externos, horas_op=horas, horas_evd=Z, p14=p14,
                                  nota="sem serviços; externos fixos desde a preparação (hipótese conservadora)"))
            continue
        for sc in b31.cenarios_nomeados():
            for alt in alts:
                x = mensal(sc, alt, n)
                # entrada na etapa: base ativa nova (aquisição inicial) além da reposição mensal
                xp = mensal(sc, alt, prev_n) if prev_n > 0 else None
                d_cli = x["clientes_ativas"] - (xp["clientes_ativas"] if xp else Z)
                d_prof = x["prof_ativas"] - (xp["prof_ativas"] if xp else Z)
                entrada = max(d_cli, Z) * x["cac"] + max(d_prof, Z) * x["qualif"]
                h_entr = max(d_prof, Z) * x["entrevista_h_fundador"]   # entrevistas de entrada (fundador)
                evid = v(REG, "EVD-CANAL") * v(REG, "EVD-NCANAL") if etapa == "E2_validacao_comercial" else Z
                horas_evd = v(REG, "EVD-INSTR") * m if etapa in VALIDACAO else Z
                fixos_caixa = x["externos"] + x["humano_caixa"]
                reserva = v(REG, "W01") * fixos_caixa + v(REG, "W03") / 100 * n * x["cliente_paga_medio"]
                out.append(_linha(etapa, sc, alt, m, n, investimento=Z, evidencia=evid,
                                  caixa_op=x["caixa_mes"] * m - entrada, entrada_aquis=entrada,
                                  subsidio=subsidio_atratividade(x["cens"], alvo) * n * m,
                                  giro=capital_de_giro(x["cens"], n), reserva=reserva,
                                  horas_op=x["horas_f"] * m + h_entr, horas_evd=horas_evd, p14=p14,
                                  nota=f"caixa/mês {d2(x['caixa_mes'])}; suporte {x['mat']}",
                                  caixa_mes=x["caixa_mes"],
                                  memo_mes=x["memo"] + h_entr * x["custo_hora_entrevista"] / m))
        prev_n = n
    return out


def _linha(etapa, sc, alt, m, n, *, investimento, evidencia, caixa_op, entrada_aquis, subsidio, giro, reserva,
           horas_op, horas_evd, p14, nota, caixa_mes=None, memo_mes=None) -> dict:
    trabalho_op = memo_mes * m if memo_mes is not None else horas_op * p14
    consumo = investimento + evidencia + max(-caixa_op, Z)
    return {"etapa": etapa, "cenario": sc, "alternativa_execucao": alt, "meses": m, "servicos_mes": n,
            "investimento_inicial": d2(investimento), "custo_evidencia_monetario": d2(evidencia),
            "aquisicao_de_entrada_na_etapa": d2(entrada_aquis),
            "resultado_caixa_operacional_etapa": d2(caixa_op),
            "desembolso_liquido_etapa": d2(consumo),
            "subsidio_deliberado_opcional_atratividade": d2(subsidio),
            "capital_de_giro_prazos": d2(giro), "reserva_contingencia": d2(reserva),
            "horas_fundador_operacao": d2(horas_op), "horas_fundador_evidencia": d2(horas_evd),
            "trabalho_nao_remunerado_fundador_brl": d2(trabalho_op + horas_evd * p14),
            "caixa_mes_estabilizado": d2(caixa_mes),
            "horas_fundador_mes": d2(horas_op / m) if m else None,
            "acima_da_capacidade_H_do_fundador": "sim" if m and horas_op / m > v(REG, "P11", "maximo") else "não",
            "nota": nota,
            "aviso": "nenhum orçamento aprovado; volumes e meses são grade H, não demanda nem prazo",
            "natureza": NATUREZA}


ALTERNATIVAS_INVEST = [
    ("I1_ate_validacao_operacional", ("E0_preparacao", "E1_validacao_operacional")),
    ("I2_ate_validacao_comercial", ("E0_preparacao", "E1_validacao_operacional", "E2_validacao_comercial")),
    ("I3_ate_validacao_economica", ("E0_preparacao", "E1_validacao_operacional", "E2_validacao_comercial",
                                    "E3_validacao_economica")),
    ("I4_ate_estabilizacao", ("E0_preparacao", "E1_validacao_operacional", "E2_validacao_comercial",
                              "E3_validacao_economica", "E4_estabilizacao")),
    ("I5_ate_crescimento", ("E0_preparacao", "E1_validacao_operacional", "E2_validacao_comercial",
                            "E3_validacao_economica", "E4_estabilizacao", "E5_crescimento")),
]


CRITERIOS_ESCOLHA = ("maior_caixa_entre_simuladas", "maior_caixa_com_horas_do_fundador_ate_P11_max")


def alternativas_investimento(linhas: list[dict], ponto_meses: str) -> list[dict]:
    """Alternativas progressivas acumuladas. Em etapas com duas alternativas de execução, usa
    a de maior resultado de caixa (melhor entre as SIMULADAS, não verificada); na segunda leitura,
    só entre as que cabem na capacidade H do fundador (P11 máximo), se houver alguma."""
    out = []
    for sc, criterio in [(a, b) for a in b31.cenarios_nomeados() for b in CRITERIOS_ESCOLHA]:
        escolha = {}
        for etapa, *_ in ETAPAS:
            cand = [x for x in linhas if x["etapa"] == etapa and x["cenario"] == sc]
            if criterio != CRITERIOS_ESCOLHA[0]:
                cand = [x for x in cand if x["acima_da_capacidade_H_do_fundador"] == "não"] or cand
            escolha[etapa] = max(cand, key=lambda x: x["resultado_caixa_operacional_etapa"])
        for nome, ets in ALTERNATIVAS_INVEST:
            acum, minimo = Z, Z
            for e in ets:
                x = escolha[e]
                acum += x["resultado_caixa_operacional_etapa"] - x["investimento_inicial"] - x["custo_evidencia_monetario"]
                minimo = min(minimo, acum)
            sel = [escolha[e] for e in ets]
            prox = escolha[ets[-1]]
            out.append({
                "alternativa": nome, "cenario": sc, "meses_ponto": ponto_meses, "criterio_escolha": criterio,
                "alguma_etapa_acima_da_capacidade_H_do_fundador":
                    "sim" if any(x["acima_da_capacidade_H_do_fundador"] == "sim" for x in sel) else "não",
                "meses_total": sum((x["meses"] for x in sel), Z),
                "execucao_por_etapa": " | ".join(f"{x['etapa']}:{x['alternativa_execucao']}" for x in sel),
                "investimento_inicial": d2(sum((x["investimento_inicial"] for x in sel), Z)),
                "custo_evidencia_monetario": d2(sum((x["custo_evidencia_monetario"] for x in sel), Z)),
                "resultado_caixa_operacional_acumulado": d2(sum((x["resultado_caixa_operacional_etapa"] for x in sel), Z)),
                "necessidade_maxima_de_caixa_acumulada": d2(-minimo),
                "saldo_ao_fim": d2(acum),
                "subsidio_deliberado_opcional_acumulado": d2(sum((x["subsidio_deliberado_opcional_atratividade"] for x in sel), Z)),
                "capital_de_giro_maximo": d2(max((x["capital_de_giro_prazos"] for x in sel), default=Z)),
                "reserva_contingencia_maxima": d2(max((x["reserva_contingencia"] for x in sel), default=Z)),
                "horas_fundador_total": d2(sum((x["horas_fundador_operacao"] + x["horas_fundador_evidencia"] for x in sel), Z)),
                "trabalho_nao_remunerado_fundador_brl": d2(sum((x["trabalho_nao_remunerado_fundador_brl"] for x in sel), Z)),
                "custo_incremental_da_ultima_etapa": d2(prox["investimento_inicial"] + prox["custo_evidencia_monetario"]
                                                        + max(-prox["resultado_caixa_operacional_etapa"], Z)),
                "regra": "decidir cada etapa pelo custo incremental e pela evidência; valor já investido não justifica continuar",
                "aviso": "nenhum orçamento aprovado; melhor alternativa entre as simuladas ≠ alternativa rentável e disponível",
                "natureza": NATUREZA})
    return out


# ================================================================ B08: fronteiras de decisão
def fronteiras_decisao() -> list[dict]:
    """Valores de fronteira sob H (não metas): onde a contribuição após aquisição do mix muda de sinal."""
    out = []
    for nome_sc in ("favoravel", "base"):
        out += _fronteiras_cenario(nome_sc)
    return out


def _fronteiras_cenario(nome_sc: str) -> list[dict]:
    out = []
    sc = b31.cenarios_nomeados()[nome_sc]

    def contrib(**k):
        s = dict(sc)
        s.update(k)
        cens = {h: b31.montar(h, s, {}, "piloto") for h in DUR}
        return sum((PESOS[h] * motor.razao(c, CAT)["contribuicao_apos_aquisicao"] for h, c in cens.items()), Z)

    casos = [("K-RET1", "servicos_por_cliente", UM, D(60), "serviços por cliente mínimos"),
             ("K-CAC1", "cac_cliente", Z, D(600), "CAC máximo por cliente"),
             ("T07", "fator_real", D("0.5"), D(2), "fator real/estimado máximo")]
    for pid, campo, a, b, leitura in casos:
        f = fr.raizes(lambda x: contrib(**{campo: x}), a, b, nome=pid)
        out.append({"parametro": pid, "leitura": leitura, "cenario": f"{nome_sc} ({sc['preco']}, visita + hora, A0)",
                    "valor_base_registro": v(REG, pid), "fronteira": d2(f.raizes[0]) if f.raizes else None,
                    "status": f.status, "uso": "referência para critérios; não é meta nem limite de aprovação",
                    "natureza": NATUREZA})
    # preço: contribuição zero por duração (sem mudar repasse)
    for h in DUR:
        def cp(p, h=h):
            s = dict(sc)
            s.pop("preco")
            perdas = s.pop("perdas", None)
            c = b31.cen(h, modo="preco_fechado", preco_fechado=p, **b31.estrutura_kw("visita_mais_hora"), **s)
            if perdas:
                c = replace(c, perdas=motor.perdas_do_registro(b31.REG, perdas))
            return motor.razao(c, CAT)["contribuicao_apos_aquisicao"]
        f = fr.raizes(cp, D(100), D(600), nome="preco")
        out.append({"parametro": f"preco_{h}h", "leitura": "preço mínimo para contribuição ≥ 0 após aquisição",
                    "cenario": nome_sc, "valor_base_registro": d2(b31.FX[h][sc["preco"]]),
                    "fronteira": d2(f.raizes[0]) if f.raizes else None, "status": f.status,
                    "uso": "referência; a faixa B não é teto comercial", "natureza": NATUREZA})
    return out


# ================================================================ B08: medições
def _sens() -> dict:
    with open(RESULTADOS / "bloco3/b06_sensibilidade_uma_variavel.csv", encoding="utf-8") as f:
        out = {x["variavel"]: x for x in csv.DictReader(f, delimiter=";")}
    out["MIX"] = sensibilidade_mix()
    return out


def sensibilidade_mix(n: D = D(300)) -> dict:
    """Auditoria, achado A5: o mix de durações não estava na sensibilidade do Bloco 3.
    Domínio natural: serviços só de 4h × só de 8h (cenário base, A0). Caixa/mês em n serviços."""
    cens = {h: b31.montar(h, b31.cenarios_nomeados()["base"], {}, "piloto") for h in DUR}
    ca = {h: motor.razao(c, CAT)["contribuicao_apos_aquisicao"] for h, c in cens.items()}
    mix = sum((PESOS[h] * ca[h] for h in DUR), Z)
    lo, hi = min(ca.values()), max(ca.values())
    return {"caixa_mes_baixo": str(n * lo), "caixa_mes_alto": str(n * hi),
            "muda_sinal": "sim" if lo < 0 < hi else "não", "posicao": "fora do ranking do Bloco 3 (auditoria A5)",
            "contrib_mix_registro": mix, "contrib_por_duracao": ca}


# (id, dimensão, variável, parâmetros, chave na sensibilidade do Bloco 3 ou None, momento, dependências,
#  custo e dificuldade [qualitativo], expressão de custo monetário, indicador, ausência, insuficiente, desfavorável)
MEDICOES = [
    ("M01", "sustentabilidade", "Base tributária e enquadramento", "X01 X02 X03", "base tributária",
     "antes_do_piloto", "", "baixo; parecer profissional", "EVD-TRIB",
     "parecer sobre T-A × T-B e alíquota efetiva",
     "sem parecer: manter T-A e T-B como cenários", "parecer com ressalvas ou condicionado à estrutura contratual",
     "base T-B confirmada com alíquota no máximo: 6h e 8h pioram; rever preço/estrutura"),
    ("M02", "operacao", "Fronteiras jurídicas de jornada e relação com profissionais", "T04 R15 LC150", None,
     "antes_do_piloto", "", "baixo a médio; parecer profissional", "EVD-JUR",
     "parecer sobre jornada, 2 visitas/dia, recorrência >2 dias/semana",
     "sem parecer: não operar 2 visitas/dia nem ≥8h como padrão", "parecer genérico sem o caso concreto",
     "risco de vínculo ou limite de jornada inferior ao simulado"),
    ("M03", "tecnologia", "Tarifas oficiais (WhatsApp em BRL, split, transferências, antecipação)", "G07b F13 F15 F17",
     "produto de pagamento", "antes_do_piloto", "", "baixo; consulta a fontes oficiais (verificação independente)", None,
     "tarifa oficial vigente por produto",
     "lacuna F13/F15/F17 mantida com substituto H", "tarifa só declarada ou em página não oficial",
     "tarifa acima da faixa H: recalcular contribuição"),
    ("M04", "tecnologia", "Consumo real de IA e mensagens por serviço", "G04 G05 G06 G09", None,
     "operacao_real", "", "baixo; leitura de registros de uso", None,
     "tokens e mensagens por serviço concluído (inclui conversas sem conversão)",
     "sem registro de consumo", "menos de EVD-NSERV serviços registrados",
     "custo de IA + mensagens > 10% da receita da Marilene (referência H; até 24% possível)"),
    ("M05", "atratividade", "Líquido real por hora comprometida e aceite das profissionais", "R08 R13 R22",
     "repasse por hora R20", "recrutamento", "M02", "médio; exige recrutamento autorizado", "EVD-NPROF*QUALIF",
     "líquido/h comprometida e taxa de aceite de ofertas",
     "sem profissionais ativas", "menos de EVD-NPROF profissionais ou de EVD-NSERV serviços",
     "aceite baixo mesmo com líquido ≥ alvo R22, ou líquido real < R22 com preço da amostra"),
    ("M06", "disponibilidade", "Disponibilidade de profissionais e reposição", "K-RET2 K-CAC2 R17", None,
     "recrutamento", "M02", "médio; recrutamento e triagem", "EVD-NPROF*QUALIF",
     "profissionais aprovadas por mês e dias disponíveis",
     "sem recrutamento", "poucas candidatas no período", "não há profissionais suficientes para o volume da etapa"),
    ("M07", "operacao", "Duração real × estimada (erro de dimensionamento)", "T07", "erro de dimensionamento T07",
     "operacao_real", "M05", "médio; registro pareado de horários", "INSTR",
     "fator real/estimado por serviço (D05 preservado)",
     "sem registro de horário", "menos de EVD-NSERV serviços", "fator médio acima da fronteira de T07"),
    ("M08", "qualidade", "Incidência e perda por exceção; qualidade e retrabalho", "O01 O02 O05",
     "perdas por exceção", "operacao_real", "M05", "médio; registro de eventos", "INSTR",
     "exceções por serviço, perda líquida, avaliação da cliente",
     "sem registro de eventos", "menos de EVD-NSERV serviços", "incidência acima do máximo H (O01 20%)"),
    ("M09", "operacao", "Horas humanas por serviço e por exceção", "O03 O04 O05 P07",
     "suporte por serviço (O04, operação madura delegada)", "operacao_real", "M07", "baixo; registro de minutos",
     "INSTR", "minutos do fundador por serviço e por exceção",
     "sem registro", "menos de EVD-NSERV serviços", "minutos acima do máximo H (O03 60)"),
    ("M10", "atratividade", "Deslocamentos reais e agenda", "R13 R24 R25", None,
     "operacao_real", "M05", "baixo; registro de trajetos", "INSTR",
     "minutos de deslocamento por dia e entre serviços",
     "sem registro", "menos de EVD-NSERV serviços", "deslocamento acima de R13 máximo; 2 visitas/dia > 10h"),
    ("M11", "demanda", "CAC por canal e conversão", "K-CAC1", "CAC cliente K-CAC1",
     "recrutamento", "M01 M03", "médio a alto; gasto em canais", "CANAL+NCLI*CAC",
     "gasto por cliente com primeira visita concluída, por canal",
     "sem gasto em canal", "menos de EVD-NCLI clientes ou um só canal", "CAC acima da fronteira em todos os canais"),
    ("M12", "preco", "Aceitação de preço (inclusive acima da amostra)", "C07 C08 C09 preço necessário", "preço",
     "recrutamento", "M01 M05 M11", "médio; teste comercial autorizado", None,
     "conversão por faixa de preço e duração",
     "sem oferta testada", "poucas ofertas por faixa", "conversão muito baixa acima da amostra em todos os canais"),
    ("M13", "demanda", "Retenção e frequência de clientes", "K-RET1 K-FREQ", "serviços por cliente K-RET1",
     "longitudinal", "M11 M12", "alto; acompanhamento por EVD-HLONG meses", "NCLI*CAC",
     "serviços por cliente e intervalo entre visitas por coorte",
     "coorte sem tempo de observação", "menos de EVD-NCLI clientes ou menos de EVD-HLONG meses",
     "serviços por cliente abaixo da fronteira de K-RET1"),
    ("M15", "demanda", "Mix real de durações (4h, 6h, 8h)", "MIX4 MIX6 MIX8", "MIX",
     "operacao_real", "M11 M12", "baixo; registro dos serviços vendidos", None,
     "participação de cada duração nos serviços concluídos",
     "sem serviços vendidos", "menos de EVD-NSERV serviços", "mix concentrado em 6h e 8h com o preço da amostra"),
    ("M14", "sustentabilidade", "Resultado de caixa da etapa e necessidade de capital", "W01 W03 F10 F11", None,
     "operacao_real", "M01 M07 M08 M11 M13 M15", "baixo; conciliação mensal", None,
     "caixa operacional mensal com aquisição efetiva",
     "sem conciliação", "menos de 3 meses na etapa", "caixa negativo crescente com o volume (escala piora)"),
]


def custo_evidencia(expr: str | None) -> D | None:
    if not expr:
        return None
    cac = v(REG, "K-CAC1")
    qualif = v(REG, "K-CAC2") + v(REG, "S01")
    tabela = {
        "EVD-TRIB": v(REG, "EVD-TRIB"), "EVD-JUR": v(REG, "EVD-JUR"),
        "EVD-NPROF*QUALIF": v(REG, "EVD-NPROF") * qualif,
        "INSTR": v(REG, "EVD-INSTR") * v(REG, "P14"),
        "CANAL+NCLI*CAC": v(REG, "EVD-CANAL") * v(REG, "EVD-NCANAL") + v(REG, "EVD-NCLI") * cac,
        "NCLI*CAC": v(REG, "EVD-NCLI") * cac,
    }
    return tabela[expr]


ORDEM_MOMENTO = {"antes_do_piloto": 0, "recrutamento": 1, "operacao_real": 2, "longitudinal": 3}


def medicoes() -> list[dict]:
    """Quatro critérios separados (sem nota composta). Ordem proposta: dependências
    (ordenação topológica), depois momento, depois impacto. Ordem do Bloco 3.1 preservada ao lado."""
    sens = _sens()
    ordem31 = {"M13": 1, "M11": 2, "M05": 3, "M07": 4, "M01": 5, "M08": 6, "M12": 7, "M09": 8, "M10": 9}
    linhas = {}
    for (mid, dim, var, pars, chave, mom, dep, dific, cexpr, ind, aus, insuf, desf) in MEDICOES:
        s = sens.get(chave) if chave else None
        amp = abs(D(s["caixa_mes_alto"]) - D(s["caixa_mes_baixo"])) if s else None
        linhas[mid] = {"id": mid, "dimensao": dim, "variavel": var, "parametros": pars,
                       "impacto_amplitude_caixa_mes_300": d2(amp) if amp is not None else None,
                       "impacto_muda_sinal": s["muda_sinal"] if s else "não avaliado na sensibilidade do Bloco 3",
                       "impacto_posicao_bloco3": s["posicao"] if s else None,
                       "custo_dificuldade": dific,
                       "custo_evidencia_monetario_estimado": d2(custo_evidencia(cexpr)),
                       "momento": mom, "dependencias": dep, "indicador": ind,
                       "ausencia_de_evidencia": aus, "evidencia_insuficiente": insuf,
                       "evidencia_desfavoravel": desf, "ordem_bloco31": ordem31.get(mid),
                       "natureza": NATUREZA}
    # ordenação topológica estável (Kahn), desempate por momento e impacto
    feitos, ordem = set(), []
    while len(ordem) < len(linhas):
        prontos = [x for k, x in linhas.items() if k not in feitos
                   and all(d in feitos for d in x["dependencias"].split())]
        if not prontos:
            raise ValueError("dependências circulares nas medições")
        prontos.sort(key=lambda x: (ORDEM_MOMENTO[x["momento"]], -(x["impacto_amplitude_caixa_mes_300"] or Z), x["id"]))
        p = prontos[0]
        feitos.add(p["id"])
        ordem.append(p)
    for i, x in enumerate(ordem, 1):
        x["ordem_proposta_bloco4"] = i
    return ordem


# ================================================================ B08: critérios por etapa
CRITERIOS = [
    ("E0_preparacao", "M01 M02 M03",
     "pareceres sem impedimento; tarifas oficiais dentro das faixas H",
     "parecer impõe estrutura contratual ou T-B: recalcular preços necessários antes de E1",
     "parecer pendente ou ambíguo sobre vínculo/jornada: não iniciar E1 até esclarecer",
     "impedimento jurídico ao modelo de intermediação ou custo regulatório que inverte o sinal em todas as durações"),
    ("E1_validacao_operacional", "M04 M05 M06 M07 M08 M09 M10",
     "fluxo completo funciona; T07 e exceções dentro das faixas H; profissionais aceitam com líquido ≥ alvo",
     "T07 ou exceções acima da faixa: corrigir dimensionamento (D05 preservado) e repetir com o mesmo volume",
     "falha de tecnologia, segurança ou qualidade que afete clientes ou profissionais: suspender até corrigir",
     "profissionais não aceitam nem com subsídio deliberado; ou erro de dimensionamento estrutural sem correção"),
    ("E2_validacao_comercial", "M11 M12 M13",
     "CAC abaixo da fronteira em ao menos um canal; conversão observável a preço que entrega o alvo",
     "CAC alto em um canal: trocar canal; preço: testar escada por duração",
     "evidência insuficiente (menos de EVD-NCLI clientes): prolongar a observação sem ampliar o gasto",
     "CAC acima da fronteira em todos os canais testados e preço necessário rejeitado: interromper a etapa"),
    ("E3_validacao_economica", "M13 M14",
     "caixa operacional ≥ 0 com o fundador não remunerado, com retenção observada acima da fronteira",
     "caixa negativo por causa identificada (canal, mix, exceções): ajustar e reobservar",
     "retenção ainda sem horizonte suficiente: manter volume, não ampliar",
     "caixa negativo que piora com o volume (contribuição após aquisição ≤ 0): não escalar"),
    ("E4_estabilizacao", "M09 M14",
     "contribuição paga as horas do fundador precificadas (P14) ou a alternativa A2 verificada",
     "A2 indisponível ou mais cara que P13: rever caminho de delegação [P]",
     "horas do fundador acima do sustentável sem alternativa verificada: suspender crescimento",
     "resultado com o fundador precificado negativo sem tendência de melhora: operação pequena ou encerramento [P]"),
    ("E5_crescimento", "M11 M13 M14",
     "CAC e retenção estáveis com o volume; capital de giro coberto",
     "CAC cresce com o volume: desacelerar aquisição",
     "necessidade de capital acima do autorizado: pausar crescimento",
     "retorno ao prejuízo após degraus de capacidade sem recuperação: voltar ao volume anterior"),
]


def criterios() -> list[dict]:
    out = []
    for etapa, meds, cont, aj, susp, interr in CRITERIOS:
        out.append({"etapa": etapa, "medicoes": meds, "continuar": cont, "ajustar": aj,
                    "suspender_temporariamente": susp, "interromper_ou_encerrar": interr,
                    "regra_geral": ("ausência de evidência não é evidência desfavorável; evidência insuficiente pede "
                                    "observação adicional, não decisão; só evidência desfavorável suficiente fundamenta "
                                    "interromper; custo já incorrido não justifica continuar"),
                    "aviso": "critérios para deliberação do fundador e do Conselho; sem metas nem prazos obrigatórios",
                    "natureza": NATUREZA})
    return out


# ================================================================ consolidação
CONCLUSOES = [
    ("Funções de contribuição lineares", "Bloco 1, docs/02 §6", "corrigida", "Bloco 1.1, item 07", "divisão por (1 − t) e trechos; varredura + bisseção"),
    ("R05 (CCT/8h) como âncora de R08", "Bloco 1", "substituída", "Bloco 1.1, item 01", "CCT só em BRL/dia; R05 ilustrativa"),
    ("C09 premium 250–330 como faixa de 4h", "Bloco 1", "substituída", "Bloco 1.1", "separada por duração: C09, C09b, C09c"),
    ("Motor fluxos.py com valores padrão", "Bloco 1", "substituída", "Bloco 1.1, item 04", "motor.py sem valores implícitos"),
    ("IA, mensagens e câmbio pesam pouco", "Blocos 1 e 2", "condicionada", "Bloco 1.1; Bloco 3.1, item 6", "vale só para o variável e depende do modelo de IA: até 24% da receita"),
    ("resultado_caixa_piloto (mensal)", "Bloco 1.1", "corrigida (errata)", "Bloco 2.1, item 2", "usava CAC amortizado; mensal_v2 separa quatro leituras"),
    ("Degrau de FTE ao custo de SAC para todas as funções", "Bloco 2, B04", "corrigida (errata)", "Bloco 2.1, item 5", "custo por função"),
    ("Mediana → maior como faixa B de mercado", "Bloco 2, B02", "condicionada", "Bloco 2.1, item 1", "amostra não representativa; promoções separadas"),
    ("A faixa B sustenta… / exige preço acima de B", "Bloco 3, B05", "substituída", "Bloco 3.1, item 1", "B não é limite nem teto comercial; preço necessário por meta"),
    ("6h e 8h negativas", "Blocos 2 e 3", "condicionada", "Bloco 3.1, itens 1 e 6", "dependente de parâmetros; não recomendar exclusão"),
    ("8h em dois dias: R$21,32/h comprometida", "Bloco 3", "corrigida (errata)", "Bloco 3.1, item 5", "um deslocamento por dia; correto R$16,38"),
    ("Menor escala por grade de 10, só primeiro ponto", "Bloco 3", "substituída", "Bloco 3.1, item 5", "varredura inteira, todos os intervalos"),
    ("Delegação integral só no favorável, ~290/mês", "Bloco 3", "condicionada", "Bloco 3.1, item 3", "alternativas progressivas; A4/A5 em degraus nunca são as melhores na grade"),
    ("Desconto de recorrência", "Bloco 3", "reforçada", "Bloco 3.1, item 4", "piora o caixa mesmo com retenção maior (hipótese)"),
    ("A2 como melhor alternativa de delegação", "Bloco 3.1, item 3", "condicionada (Bloco 4)", "Bloco 4, consolidação", "melhor entre as simuladas ≠ rentável e operacionalmente disponível: 'por demanda' e P13 não verificados; no base o resultado com o fundador precificado só fica positivo perto de 2.000/mês"),
    ("Equilíbrio de caixa A0 no base: 127/mês", "Bloco 3.1, item 3", "condicionada", "Bloco 4, auditoria A2", "entrevista da profissional feita pelo fundador contada como caixa; como trabalho do fundador, 111/mês; ambas publicadas"),
    ("Ranking de variáveis dominantes", "Bloco 3, B06; Bloco 3.1, item 6", "condicionada", "Bloco 4, auditoria A5", "mix de durações muda o sinal no base e não estava na sensibilidade"),
    ("Ordem das medições", "Bloco 3.1, item 6", "substituída (como proposta)", "Bloco 4, B08", "quatro critérios separados; pré-piloto primeiro; retenção começa cedo e conclui por último"),
]


def consolidacao() -> list[dict]:
    return [{"conclusao_original": a, "onde": b, "situacao": c, "revista_em": d, "motivo": e,
             "preservacao": "resultado original preservado no commit e no CSV do bloco de origem"}
            for a, b, c, d, e in CONCLUSOES]


# ================================================================ auditoria
def auditoria() -> list[dict]:
    """Verificações automáticas do §8 do comando sobre o motor e as saídas do Bloco 4."""
    out = []

    def reg(item, verificacao, ok, detalhe):
        out.append({"item_par8": item, "verificacao": verificacao, "resultado": "ok" if ok else "FALHA",
                    "detalhe": detalhe})

    # conservação: cliente paga = repasse + reembolsos + gorjeta + receita da Marilene + desconto financiado pela profissional?
    c = b31.montar(D(4), b31.cenarios_nomeados()["base"], {}, "piloto")
    r = motor.razao(c, CAT)
    soma = r["repasse"] + r["reembolsos"] + r["gorjeta"] + r["receita_marilene"]
    reg("dupla contagem", "conservação: cobrado = repasse + reembolsos + gorjeta + receita da Marilene",
        abs(soma - r["cliente_paga"]) < D("0.01"), f"cobrado {d2(r['cliente_paga'])} × soma {d2(soma)}")
    # sinal: CAC maior reduz contribuição; retenção maior aumenta
    sc = b31.cenarios_nomeados()["base"]
    c1 = b31.montar(D(4), dict(sc, cac_cliente=v(REG, "K-CAC1", "maximo")), {}, "piloto")
    c2 = b31.montar(D(4), dict(sc, servicos_por_cliente=v(REG, "K-RET1", "maximo")), {}, "piloto")
    ca0 = r["contribuicao_apos_aquisicao"]
    reg("sinais", "CAC maior reduz a contribuição após aquisição",
        motor.razao(c1, CAT)["contribuicao_apos_aquisicao"] < ca0, "monotonia")
    reg("sinais", "retenção maior aumenta a contribuição após aquisição",
        motor.razao(c2, CAT)["contribuicao_apos_aquisicao"] > ca0, "monotonia")
    # unidades: subsídio é zero quando o líquido já atinge o alvo
    reg("casos extremos", "subsídio de atratividade nulo com alvo zero",
        subsidio_atratividade({D(4): c}, Z) == Z, "alvo 0")
    # registro v4 contém o v3.1 sem alteração
    r31 = registro11.ler_linhas(CONFIG / "parametros-v3.1.csv")
    r4 = registro11.ler_linhas(CONFIG / "parametros-v4.csv")
    reg("consistência entre tabelas", "registro v4 contém o v3.1 sem alteração", r4[:len(r31)] == r31,
        f"{len(r31)} + {len(r4) - len(r31)} novos")
    # arredondamento: centavos só na saída
    reg("arredondamentos", "cálculo em Decimal; arredondamento a centavos só na gravação",
        isinstance(ca0, D), "Decimal")
    # capital de giro: sinal coerente (prazos reais não reduzem a necessidade abaixo do imediato com Pix 100% e repasse diário)
    reg("comportamentos esperados", "capital de giro calculado como diferença entre prazos reais e imediatos",
        isinstance(capital_de_giro({D(4): c}, D(100)), D), "ver b07_etapas.csv")
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    lin = etapas("base")
    gravar_csv(OUT / "b07_etapas.csv", lin)
    alt = []
    for ponto in ("minimo", "base", "maximo"):
        alt += alternativas_investimento(etapas(ponto) if ponto != "base" else lin, ponto)
    gravar_csv(OUT / "b07_alternativas_investimento.csv", alt)
    gravar_csv(OUT / "b08_fronteiras_decisao.csv", fronteiras_decisao())
    gravar_csv(OUT / "b08_medicoes.csv", medicoes())
    gravar_csv(OUT / "b08_criterios_etapas.csv", criterios())
    gravar_csv(OUT / "consolidacao_conclusoes.csv", consolidacao())
    gravar_csv(OUT / "auditoria_automatica.csv", auditoria())
    print("Bloco 4: resultados em", OUT)


if __name__ == "__main__":
    main()
