"""Testes do Bloco 1.1 (um grupo por apontamento do parecer, 01 a 09).

Rodar: python3 -I -m unittest discover -s testes -v
"""
import ast
import sys
import unittest
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent / "lab"
sys.path.insert(0, str(LAB))

import caixa  # noqa: E402
import fronteiras as fr  # noqa: E402
import motor  # noqa: E402
import pagamentos  # noqa: E402
import registro11  # noqa: E402

REG = registro11.carregar()
CAT = pagamentos.catalogo(REG)
TOL = D("0.000000001")


def cen(**k):
    return motor.cenario_do_registro(REG, k.pop("horas", D(4)), **k)


def fechado(p=D(205), **k):
    return cen(modo="preco_fechado", preco_fechado=p, **k)


class P01RemuneracaoPrecos(unittest.TestCase):
    def test_R05_nao_e_ancora(self):
        self.assertIsNone(REG["R05"]["base_num"])
        self.assertIn("proibido", REG["R05"]["uso"])
        self.assertNotIn("R05", REG["R08"]["justificativa"])

    def test_C09_separa_duracoes(self):
        self.assertEqual((REG["C09"]["base_num"], REG["C09b"]["base_num"], REG["C09c"]["base_num"]),
                         (D(250), D(280), D(330)))
        self.assertEqual(REG["C09"]["minimo_num"], REG["C09"]["maximo_num"])

    def test_B_diretriz_A_C_comparadores(self):
        self.assertIn("diretriz", REG["C08"]["uso"])
        self.assertIn("comparador", REG["C07"]["uso"])
        self.assertIn("comparador", REG["C09"]["uso"])

    def test_fronteira_fora_da_faixa_H(self):
        """Faixa H (25–45) não limita a fronteira: domínio próprio acha raiz fora dela."""
        f = fr.repasse_maximo(fechado(D(400)), CAT)
        self.assertEqual(f.status, "raiz_unica")
        self.assertGreater(f.raizes[0], REG["R08"]["maximo_num"])


class P02Monetizacao(unittest.TestCase):
    def test_denominadores(self):
        for modo, chave in [("comissao_total", "comissao_efetiva_sobre_preco_pct"),
                            ("comissao_sem_reembolso", "comissao_efetiva_sobre_servico_pct")]:
            r = motor.razao(cen(modo=modo, comissao_pct=D(20)), CAT)
            self.assertLessEqual(abs(r[chave] - D(20)), D("0.0000001"), modo)
        r = motor.razao(cen(modo="acrescimo_repasse", acrescimo_pct=D(25)), CAT)
        self.assertLessEqual(abs(r["acrescimo_efetivo_sobre_repasse_pct"] - D(25)), D("0.0000001"))

    def test_equivalencia_sem_reembolso_e_acrescimo(self):
        a = motor.razao(cen(modo="comissao_sem_reembolso", comissao_pct=D(20)), CAT)
        b = motor.razao(cen(modo="acrescimo_repasse", acrescimo_pct=D(25)), CAT)
        self.assertLessEqual(abs(a["preco_lista"] - b["preco_lista"]), D("0.0000001"))

    def test_comissao_total_cobra_sobre_reembolso(self):
        a = motor.razao(cen(modo="comissao_total", comissao_pct=D(20)), CAT)
        b = motor.razao(cen(modo="comissao_sem_reembolso", comissao_pct=D(20)), CAT)
        self.assertGreater(a["preco_lista"], b["preco_lista"])

    def test_hibrido(self):
        r = motor.razao(cen(modo="hibrido", hibrido_fixo=D(10), hibrido_pct=D(10)), CAT)
        taxa = r["receita_marilene"]
        self.assertLessEqual(abs(taxa - (D(10) + D("0.10") * (r["preco_lista"] - r["reembolsos"]))), D("0.0000001"))

    def test_comissao_nao_e_margem(self):
        r = motor.razao(cen(), CAT)
        self.assertNotEqual(round(r["comissao_efetiva_sobre_preco_pct"], 6),
                            round(r["margem_contribuicao_sobre_receita_pct"], 6))
        self.assertLess(r["contribuicao_economica"], r["receita_marilene"])

    def test_desconto_preserva_repasse(self):
        a = motor.razao(cen(), CAT)
        b = motor.razao(cen(desconto_pct=D(15)), CAT)
        self.assertEqual(a["repasse"], b["repasse"])

    def test_desconto_contra_profissional_exige_contrafactual(self):
        with self.assertRaises(motor.PremissaInvalida):
            motor.razao(cen(desconto_pct=D(10), desconto_fin_marilene=D("0.5")), CAT)
        r = motor.razao(cen(desconto_pct=D(10), desconto_fin_marilene=D("0.5"), contrafactual=True), CAT)
        self.assertLess(r["repasse"], motor.razao(cen(), CAT)["repasse"])

    def test_conservacao_todos_os_modos(self):
        for modo in motor.MODOS:
            for g in (D(0), D(15)):
                for d in (D(0), D(10)):
                    c = cen(modo=modo, gorjeta=g, desconto_pct=d, preco_fechado=D(210))
                    r = motor.razao(c, CAT)
                    self.assertLessEqual(abs(r["cliente_paga"] - r["repasse"] - r["reembolsos"]
                                             - r["gorjeta"] - r["receita_marilene"]), TOL, modo)


class P03Pagamentos(unittest.TestCase):
    def test_produto_determina_todos_os_componentes(self):
        s = CAT["stripe_connect_plataforma"]
        a = CAT["asaas_split"]
        self.assertEqual((s.pix_fixo, s.split_fixo), (D(0), D(0)))
        self.assertEqual((a.pix_pct, a.conta_ativa_mes, a.repasse_pct), (D(0), D(0), D(0)))
        for p in (s, a):
            for fonte in p.fontes:
                self.assertIn(fonte, REG)

    def test_sem_mistura(self):
        """Trocar o produto troca todos os componentes juntos."""
        rs = motor.razao(cen(produto_pagamento="stripe_connect_plataforma", pix_participacao=D(100)), CAT)
        ra = motor.razao(cen(produto_pagamento="asaas_split", pix_participacao=D(100)), CAT)
        self.assertEqual(ra["pag_cobranca"], REG["F04"]["base_num"])
        self.assertEqual(ra["pag_conta_ativa"], 0)
        self.assertGreater(rs["pag_conta_ativa"], 0)
        self.assertEqual(rs["pag_split"], 0)

    def test_produto_inexistente(self):
        with self.assertRaises(KeyError):
            motor.razao(cen(produto_pagamento="stripe_asaas_misto"), CAT)

    def test_nao_verificados_explicitos(self):
        r = motor.razao(cen(produto_pagamento="asaas_split"), CAT)
        self.assertIn("F13", r["pag_nao_verificados"])
        self.assertEqual(REG["F13"]["classe"], "L")

    def test_franquia_asaas(self):
        a = CAT["asaas_split"]
        dentro = pagamentos.custos(a, D(200), D(150), 1, D(100), D(2), D(10), repasses_mes_total=D(20))
        fora = pagamentos.custos(a, D(200), D(150), 1, D(100), D(2), D(10), repasses_mes_total=D(60))
        self.assertEqual(dentro["repasse_lote"], 0)
        self.assertGreater(fora["repasse_lote"], 0)

    def test_dominio_pix(self):
        with self.assertRaises(ValueError):
            pagamentos.custos(CAT["asaas_split"], D(100), D(80), 1, D(120), D(1), D(1))


class P04Registro(unittest.TestCase):
    def test_ids_duplicados_detectados(self):
        linhas = registro11.ler_linhas()
        with self.assertRaises(registro11.RegistroInvalido):
            registro11.carregar(linhas=linhas + [dict(linhas[0])])

    def test_cenario_sem_valores_padrao(self):
        self.assertEqual(motor.campos_sem_padrao(), [])

    def test_codigo_sem_literais_economicos(self):
        """motor.py e pagamentos.py não contêm literais decimais econômicos fora de 0, 1, 60 e 100."""
        permitidos = {"0", "1", "60", "100", "1000", "2"}
        for arq in ("motor.py", "pagamentos.py"):
            arvore = ast.parse((LAB / arq).read_text(encoding="utf-8"))
            for no in ast.walk(arvore):
                if isinstance(no, ast.Call) and getattr(no.func, "id", "") == "D" and no.args:
                    a = no.args[0]
                    if isinstance(a, ast.Constant):
                        self.assertIn(str(a.value), permitidos, (arq, a.value))

    def test_K_RET2_no_registro(self):
        self.assertEqual(REG["K-RET2"]["base_num"], D(40))
        c = cen()
        self.assertEqual(c.servicos_por_profissional, D(40))

    def test_base_origem(self):
        self.assertEqual(REG["P08"]["base_origem"], "ponto_medio")
        self.assertEqual(REG["F01"]["base_origem"], "publicado")
        self.assertTrue(all(p["base_origem"] for p in REG.values()))

    def test_parametro_substituido_bloqueado(self):
        with self.assertRaises(KeyError):
            registro11.v(REG, "O01")

    def test_lacuna_sem_valor_gera_erro(self):
        with self.assertRaises(KeyError):
            registro11.v(REG, "F13")

    def test_validador_base_publicada_exige_F_ou_D(self):
        ruim = dict(REG["R08"], base_origem="publicado")
        self.assertTrue(registro11.validar({"Z": ruim}))


class P05Horas(unittest.TestCase):
    def test_conclusao_antecipada(self):
        base = motor.razao(fechado(), CAT)
        cedo = motor.razao(fechado(fator_real=D("0.7")), CAT)
        self.assertEqual(cedo["repasse"], base["repasse"])            # D05
        self.assertEqual(cedo["cliente_paga"], base["cliente_paga"])
        self.assertLess(cedo["h_trabalhadas"], cedo["h_remuneradas"])

    def test_subdimensionamento_pago_pela_marilene(self):
        base = motor.razao(fechado(), CAT)
        sub = motor.razao(fechado(fator_real=D("1.3")), CAT)
        extra = D("1.2") * REG["R08"]["base_num"]
        self.assertEqual(sub["cliente_paga"], base["cliente_paga"])     # cliente não paga o erro
        self.assertLessEqual(abs(sub["repasse"] - base["repasse"] - extra), TOL)
        self.assertLess(sub["receita_marilene"], base["receita_marilene"])

    def test_subdimensionamento_em_comissao_nao_cobra_cliente(self):
        a = motor.razao(cen(), CAT)
        b = motor.razao(cen(fator_real=D("1.3")), CAT)
        self.assertEqual(a["preco_lista"], b["preco_lista"])
        self.assertGreater(b["repasse"], a["repasse"])

    def test_ampliacao_pela_cliente_e_cobrada(self):
        a = motor.razao(cen(fator_real=D("1.25"), responsavel_excesso="cliente_ampliou_escopo"), CAT)
        b = motor.razao(cen(), CAT)
        self.assertGreater(a["preco_lista"], b["preco_lista"])
        self.assertEqual(a["h_excesso_absorvido_marilene"], 0)

    def test_hierarquia_de_horas(self):
        r = motor.razao(cen(fator_real=D("0.8")), CAT)
        p = motor.profissional(cen(fator_real=D("0.8")), r)
        self.assertGreaterEqual(r["h_remuneradas"], r["h_trabalhadas"])
        self.assertGreaterEqual(r["h_remuneradas"], r["h_contratadas"])
        self.assertGreater(p["horas_comprometidas"], p["horas_trabalhadas"])

    def test_subdimensionamento_pode_inverter_sinal(self):
        self.assertGreater(motor.razao(fechado(D(205)), CAT)["contribuicao_economica"], 0)
        self.assertLess(motor.razao(fechado(D(205), fator_real=D("1.5")), CAT)["contribuicao_economica"], 0)


class P06CaixaAquisicao(unittest.TestCase):
    def test_qualificacao_somada_uma_vez(self):
        c = cen()
        r = motor.razao(c, CAT)
        esperado = c.cac_profissional + c.verificacao_profissional + c.entrevista_min / 60 * c.custo_hora_entrevista
        self.assertEqual(r["qualificacao_por_profissional"], esperado)
        self.assertIn("sem verificação", REG["K-CAC2"]["nome"])

    def test_cac_amortizado_nao_entra_no_caixa_por_servico(self):
        c, e = fechado(), motor.estrutura_do_registro(REG)
        cc = caixa.cenarios_padrao(REG, D(100))[0]
        sem_novos = replace(cc, clientes_novos_por_servico=D(0), profissionais_novas_por_servico=D(0))
        self.assertGreater(caixa.simular(c, e, CAT, cc)["necessidade_de_caixa"],
                           caixa.simular(c, e, CAT, sem_novos)["necessidade_de_caixa"])

    def test_picos_de_caixa(self):
        c, e = fechado(), motor.estrutura_do_registro(REG)
        res = {x.nome: caixa.simular(c, e, CAT, x) for x in caixa.cenarios_padrao(REG, D(100))}
        self.assertGreater(res["cartao_100_repasse_diario"]["necessidade_de_caixa"],
                           res["base_pix_80_semanal"]["necessidade_de_caixa"])
        self.assertGreater(res["choque_estorno_W03_max"]["necessidade_de_caixa"],
                           res["base_pix_80_semanal"]["necessidade_de_caixa"])


class P07Fronteiras(unittest.TestCase):
    def test_comissao_total_nao_linear(self):
        f = lambda t: motor.razao(cen(modo="comissao_total", comissao_pct=t), CAT)["preco_lista"]  # noqa: E731
        a, b, m = f(D(10)), f(D(50)), f(D(30))
        self.assertNotEqual(round((a + b) / 2, 6), round(m, 6))

    def test_raiz_validada(self):
        f = fr.comissao_minima(cen(), CAT)
        self.assertEqual(f.status, "raiz_unica")
        self.assertTrue(f.precisao_ok)
        r = motor.razao(cen(comissao_pct=f.raizes[0]), CAT)["contribuicao_apos_aquisicao"]
        self.assertLessEqual(abs(r), D("0.01"))

    def test_sem_raiz_informada(self):
        f = fr.preco_minimo(fechado(), CAT, dominio=(D(500), D(900)))
        self.assertEqual(f.status, "sem_raiz_sempre_positiva")

    def test_multiplas_raizes_detectadas(self):
        f = fr.raizes(lambda x: (x - 1) * (x - 3), D(0), D(4))
        self.assertEqual(f.status, "multiplas_raizes")
        self.assertEqual(len(f.raizes), 2)

    def test_dominio_invalido(self):
        with self.assertRaises(ValueError):
            fr.raizes(lambda x: x, D(5), D(1))
        with self.assertRaises(ValueError):
            fr.comissao_minima(cen(), CAT, dominio=(D(0), D(100)))   # t = 100% fora do domínio

    def test_antes_e_depois_da_aquisicao(self):
        a = fr.repasse_maximo(fechado(), CAT, "antes_aquisicao").raizes[0]
        b = fr.repasse_maximo(fechado(), CAT, "apos_aquisicao").raizes[0]
        self.assertGreater(a, b)

    def test_equilibrio_inexistente(self):
        e = motor.estrutura_do_registro(REG)
        self.assertEqual(fr.equilibrio_mensal(fechado(D(150)), e, CAT)["status"],
                         "inexistente_contribuicao_nao_positiva")

    def test_equilibrio_com_degraus_e_capacidade(self):
        e = motor.estrutura_do_registro(REG, executores={k: "contratado" for k in
                                                         ("atendimento", "gestao_supervisao")})
        c = fechado(D(260), executores={k: "contratado" for k in ("atendimento", "gestao_supervisao")})
        x = fr.equilibrio_mensal(c, e, CAT, conta="resultado_caixa_piloto")
        self.assertEqual(x["status"], "existe")
        self.assertGreaterEqual(motor.mensal(c, e, D(x["n"]), CAT)["resultado_caixa_piloto"], 0)
        y = fr.equilibrio_mensal(c, e, CAT, conta="resultado_caixa_piloto", capacidade=x["n"] - 1)
        self.assertEqual(y["status"], "inexistente_ate_limite")


class P08CustosDelegabilidade(unittest.TestCase):
    def test_tecnologia_separada(self):
        r = motor.razao(cen(), CAT)
        e = motor.estrutura_do_registro(REG)
        nomes = {f.nome for f in e.funcoes}
        self.assertTrue({"manutencao_tecnologica", "evolucao_tecnologica"} <= nomes)
        self.assertGreater(r["ia"], 0)
        self.assertGreater(r["mensageria"], 0)
        fx = motor.fixos_mensais(cen(), e, D(100), r)
        custo_tec_fixo = sum(f.horas_fixas_mes * f.custo_hora for f in e.funcoes
                             if "tecnologica" in f.nome) + fx["tecnologia_infra"]
        self.assertGreater(custo_tec_fixo, 100 * (r["ia"] + r["mensageria"]))

    def test_executores_mistos_sem_dupla_contagem(self):
        ex = {"atendimento": "contratado", "gestao_supervisao": "fundador", "manutencao_tecnologica": "terceiro"}
        c = cen(executores=ex)
        e = motor.estrutura_do_registro(REG, executores=ex, degraus=False)
        r = motor.razao(c, CAT)
        self.assertLessEqual(abs(r["custo_humano_caixa"] + r["imputado_fundador"] - r["custo_humano_economico"]), TOL)
        m = motor.mensal(c, e, D(100), CAT)
        self.assertGreater(m["horas_fundador"], 0)
        self.assertGreater(m["horas_contratado"], 0)
        self.assertGreater(m["horas_terceiro"], 0)

    def test_identidade_das_contas_com_fundador(self):
        c, e = cen(), motor.estrutura_do_registro(REG)
        m = motor.mensal(c, e, D(100), CAT)
        self.assertLessEqual(abs(m["resultado_caixa_piloto"] - m["resultado_economico_delegavel"]
                                 - m["memo_custo_imputado_fundador"]), D("0.000001"))

    def test_perdas_categorias_exclusivas(self):
        c = cen()
        self.assertEqual(len({n for n, _, _ in c.perdas}), 4)
        with self.assertRaises(motor.PremissaInvalida):
            motor.razao(replace(c, perdas=(("a", D(60), D(10)), ("b", D(50), D(10)))), CAT)
        self.assertIn("SUBSTITUÍDO", REG["O01"]["uso"])

    def test_degraus_de_capacidade(self):
        ex = {"atendimento": "contratado"}
        c = cen(executores=ex)
        e = motor.estrutura_do_registro(REG, executores=ex, degraus=True)
        r = motor.razao(c, CAT)
        f1 = motor.fixos_mensais(c, e, D(100), r)
        f2 = motor.fixos_mensais(c, e, D(400), r)
        self.assertEqual(f1["ftes_contratados"], 1)
        self.assertGreater(f2["ftes_contratados"], f1["ftes_contratados"])


class P09ExtremosEInvalidos(unittest.TestCase):
    def test_premissas_invalidas(self):
        for k in [dict(profissionais=0), dict(comissao_pct=D(100)), dict(servicos_por_cliente=D(0)),
                  dict(modo="inexistente"), dict(base_tributaria="T-C"), dict(fator_real=D(0)),
                  dict(modelo_repasse="por_metro"), dict(desconto_pct=D(120))]:
            with self.assertRaises((motor.PremissaInvalida, ValueError, ZeroDivisionError)):
                motor.razao(cen(**k), CAT)

    def test_inversao_de_sinal(self):
        bom = fechado(D(205))
        self.assertGreater(motor.razao(bom, CAT)["contribuicao_apos_aquisicao"], 0)
        for k in [dict(base_tributaria="T-B"), dict(servicos_por_cliente=D(1)),
                  dict(cac_cliente=D(250)), dict(repasse_hora=D(45))]:
            self.assertLess(motor.razao(replace(bom, **k), CAT)["contribuicao_apos_aquisicao"], 0, k)

    def test_minimo_garantido(self):
        c = cen(modelo_repasse="minimo_garantido", minimo_garantido=D(150), horas=D(3))
        self.assertEqual(motor.razao(c, CAT)["repasse"], D(150))

    def test_visita_hora(self):
        c = cen(modelo_repasse="visita_hora", repasse_visita=D(30), repasse_hora=D(25))
        self.assertEqual(motor.razao(c, CAT)["repasse"], D(130))

    def test_duas_profissionais(self):
        c = cen(profissionais=2, horas=D("8.8"))
        r = motor.razao(c, CAT)
        self.assertEqual(r["reembolsos"], 2 * REG["R09"]["base_num"])
        self.assertEqual(motor.profissional(c, r)["horas_trabalhadas"], D("4.4"))

    def test_tributo_nao_negativo(self):
        r = motor.razao(fechado(D(100)), CAT)
        self.assertLess(r["receita_marilene"], 0)
        self.assertEqual(r["tributos"], 0)


if __name__ == "__main__":
    unittest.main()
