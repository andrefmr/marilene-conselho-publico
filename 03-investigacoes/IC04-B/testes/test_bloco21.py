"""Testes do Bloco 2.1 (segundo parecer, itens 1 a 5)."""
import ast
import os
import sys
import unittest
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "lab"))

import bloco21 as b  # noqa: E402
import fronteiras as fr  # noqa: E402
import motor  # noqa: E402

REG, CAT = b.REG, b.CAT
TOL = D("0.000001")


@unittest.skipUnless(os.environ.get("IC04B_ENTRADAS"), "sem IC04B_ENTRADAS")
class Item1Comparabilidade(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.of = b.ofertas_classificadas(Path(os.environ["IC04B_ENTRADAS"]))
        cls.fx = b.faixas_exploracao(cls.of)

    def test_tres_tipos_de_preco(self):
        self.assertEqual({o["tipo_preco"] for o in self.of}, {"regular", "promocional", "condicao_especial"})

    def test_faixas_so_com_regulares(self):
        promos = {o["preco"] for o in self.of if o["tipo_preco"] == "promocional"}
        for x in self.fx:
            regs = {D(p) for p in x["precos_regulares"].split()}
            self.assertFalse(regs & promos)
            self.assertTrue(x["promocionais_excluidos"])

    def test_mediana_nao_e_representativa(self):
        for x in self.fx:
            self.assertIn("NÃO representativa", x["representatividade"])
            self.assertNotIn("mercado", x["faixa_exploracao_B"])

    def test_duracao_sem_equivalencia_de_escopo(self):
        self.assertTrue(all(o["equivalencia_escopo"].startswith("não verificada") for o in self.of))
        quatro = {o["escopo_declarado"] for o in self.of if o["horas"] == 4 and o["tipo_preco"] == "regular"}
        self.assertGreater(len(quatro), 2)  # mesma duração, escopos declarados diferentes


class Item2Caixa(unittest.TestCase):
    def setUp(self):
        self.c = motor.cenario_do_registro(REG, D(4), modo="preco_fechado", preco_fechado=D(210))
        self.e = motor.estrutura_do_registro(REG)

    def test_estabilizado_com_fundador(self):
        n = D(100)
        m = motor.mensal_v2(self.c, self.e, n, CAT, n / self.c.servicos_por_cliente, n / self.c.servicos_por_profissional)
        self.assertLessEqual(abs(m["caixa_operacional_mes"] - m["resultado_economico_piloto_fundador_nao_remunerado"]), TOL)
        self.assertLessEqual(abs(m["resultado_economico_piloto_fundador_nao_remunerado"]
                                 - m["resultado_economico_estabilizado"] - m["memo_custo_imputado_fundador"]), TOL)

    def test_aquisicao_inicial_piora_caixa_nao_o_economico(self):
        n = D(100)
        a = motor.mensal_v2(self.c, self.e, n, CAT, n / self.c.servicos_por_cliente, n / self.c.servicos_por_profissional)
        b_ = motor.mensal_v2(self.c, self.e, n, CAT, n, n / 10)
        self.assertEqual(a["resultado_economico_estabilizado"], b_["resultado_economico_estabilizado"])
        self.assertLess(b_["caixa_operacional_mes"], a["caixa_operacional_mes"])

    def test_desembolso_identidade(self):
        n = D(80)
        m = motor.mensal_v2(self.c, self.e, n, CAT, D(10), D(1))
        self.assertLessEqual(abs(m["receita_marilene"] - m["desembolso_efetivo_mes"] - m["caixa_operacional_mes"]), TOL)

    def test_rampa_teto(self):
        x = b.caixa_rampa(D(210))
        self.assertTrue(all(r["necessidade_de_caixa"] > 0 for r in x))
        self.assertTrue(all(r["necessidade_de_caixa"] < 100000 for r in x))  # sem crescimento infinito

    def test_errata_mensal_antigo_preservado(self):
        m = motor.mensal(self.c, self.e, D(100), CAT)
        self.assertIn("resultado_caixa_piloto", m)  # nome legado documentado como econômico


class Item3Registro(unittest.TestCase):
    def test_hipoteses_no_registro(self):
        for pid in ("R19", "R20", "R21", "R22", "W04", "W05", "V02", "K-FREQ", "MIX4", "EX1t"):
            self.assertIn(pid, REG)

    def test_mix_soma_um(self):
        self.assertEqual(sum(REG[k]["base_num"] for k in ("MIX4", "MIX6", "MIX8")), D(1))

    def test_bloco2_sem_literais_antigos(self):
        arvore = ast.parse((RAIZ / "lab/bloco2.py").read_text(encoding="utf-8"))
        proibidos = {"30", "150", "24", "50", "300", "22", "28"}
        for no in ast.walk(arvore):
            if isinstance(no, ast.Call) and getattr(no.func, "id", "") == "D" and no.args \
                    and isinstance(no.args[0], ast.Constant):
                self.assertNotIn(str(no.args[0].value), proibidos)
            if isinstance(no, ast.BinOp) and isinstance(no.op, ast.Div) and isinstance(no.right, ast.Constant):
                self.assertNotEqual(no.right.value, 24)


class Item4Fronteiras(unittest.TestCase):
    def test_degrau_nao_e_raiz(self):
        f = fr.raizes(lambda x: D(1) if x > D("2.5") else D(-1), D(0), D(5))
        self.assertEqual(f.status, "descontinuidade_sem_raiz")
        self.assertEqual(f.raizes, [])
        self.assertEqual(len(f.descontinuidades), 1)

    def test_tangencia_sinalizada(self):
        f = fr.raizes(lambda x: (x - D("2.0013")) ** 2, D(0), D(5))
        self.assertTrue(f.tangencias_suspeitas)

    def test_raiz_no_limite(self):
        self.assertTrue(fr.raizes(lambda x: x - D(5), D(0), D(5)).raiz_no_limite)
        self.assertTrue(fr.raizes(lambda x: x, D(0), D(5)).raiz_no_limite)

    def test_funcao_economica_continua_nao_gera_descontinuidade(self):
        c = motor.cenario_do_registro(REG, D(4), modo="preco_fechado", preco_fechado=D(210))
        f = fr.repasse_maximo(c, CAT)
        self.assertEqual(f.status, "raiz_unica")
        self.assertEqual(f.descontinuidades, [])

    def test_limitacoes_documentadas(self):
        self.assertIn("tangência", fr.LIMITACOES)


class Item5Delegacao(unittest.TestCase):
    def setUp(self):
        self.c = motor.cenario_do_registro(REG, D(4), modo="preco_fechado", preco_fechado=D(210), executores=b.EX_DELEG)

    def test_sem_degraus_e_fator_1_reconcilia(self):
        e = replace(motor.estrutura_do_registro(REG, executores=b.EX_DELEG, degraus=False), fator_terceiro=D(1))
        for h in motor.humano_por_funcao(self.c, e, D(150)):
            self.assertLessEqual(abs(h["desembolso_mes"] - h["custo_economico_continuo"]), TOL, h["funcao"])

    def test_degraus_geram_ociosidade_nao_negativa(self):
        e = motor.estrutura_do_registro(REG, executores=b.EX_DELEG, degraus=True)
        for h in motor.humano_por_funcao(self.c, e, D(150)):
            if h["executor"] == "contratado":
                self.assertGreaterEqual(h["capacidade_ociosa_ou_premio"], -TOL)
                self.assertLessEqual(h["utilizacao_pct"], 100)

    def test_papel_acumulado_reduz_ftes(self):
        e = motor.estrutura_do_registro(REG, executores=b.EX_DELEG)
        sep = sum(h["ftes"] for h in motor.humano_por_funcao(self.c, e, D(100)))
        acu = sum(h["ftes"] for h in motor.humano_por_funcao(self.c, e, D(100), b.GRUPO_ACUMULADO))
        self.assertLess(acu, sep)

    def test_dois_resultados_distintos(self):
        e = motor.estrutura_do_registro(REG, executores=b.EX_DELEG)
        m = motor.mensal_v2(self.c, e, D(100), CAT, D(25), D("2.5"))
        self.assertNotEqual(m["humano_economico_continuo"], m["humano_desembolso"])
        self.assertLessEqual(abs(m["capacidade_ociosa_ou_premio"]
                                 - (m["humano_desembolso"] - m["humano_economico_continuo"])), TOL)


if __name__ == "__main__":
    unittest.main()
