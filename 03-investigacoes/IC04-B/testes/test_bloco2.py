"""Testes do Bloco 2 (B01 a B04)."""
import csv
import sys
import unittest
from decimal import Decimal as D
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "lab"))

import bloco2 as b2  # noqa: E402
import motor  # noqa: E402

OF = b2.ofertas_convencionais()
POS = b2.posicionamentos(OF)


class TestRegistroV2(unittest.TestCase):
    def test_carrega_e_evidencias(self):
        self.assertEqual(b2.REG["R12"]["base_num"], D("86.05"))
        self.assertEqual(b2.REG["F11"]["base_num"], D(30))
        self.assertIn("Busca", b2.REG["G07b"]["origem"])

    def test_mensageria_em_brl_sem_cambio(self):
        c = b2.cen(4)
        r1 = motor.razao(c, b2.CAT)
        from dataclasses import replace
        r2 = motor.razao(replace(c, cambio=D(9)), b2.CAT)
        self.assertEqual(r1["mensageria"], r2["mensageria"])
        self.assertEqual(r1["mensageria"], c.mensagens * D("0.0350"))

    def test_buscas_dentro_do_limite(self):
        with open(RAIZ / "evidencias/registro-buscas.csv", encoding="utf-8") as f:
            linhas = list(csv.DictReader(f, delimiter=";"))
        self.assertLessEqual(len(linhas), 20)
        self.assertTrue(all(x["classe"] and x["fonte"] for x in linhas))


class TestB02(unittest.TestCase):
    def test_ordem_dos_posicionamentos(self):
        for p in POS:
            self.assertLessEqual(p["A_menor_preco"], p["B_min"])
            self.assertLessEqual(p["B_min"], p["B_max"])
            self.assertLess(p["B_max"], p["C_premium_declarado"])

    def test_so_mesma_duracao(self):
        for p in POS:
            precos = {o["preco"] for o in OF if o["horas"] == p["horas"]}
            self.assertEqual(set(D(x) for x in p["precos"].split()), precos)

    def test_sem_duas_profissionais_nem_testes(self):
        self.assertTrue(all("teste" not in o["condicao"] for o in OF))


class TestB01(unittest.TestCase):
    def test_repasse_maximo_cai_com_a_duracao_em_B(self):
        fr_ = b2.fronteiras_remuneracao(POS)
        bmeio = {x["horas"]: x["repasse_max_h_apos_aquisicao"] for x in fr_ if x["posicionamento"] == "B_max"}
        self.assertGreater(bmeio[D(4)], bmeio[D(6)])
        self.assertGreater(bmeio[D(6)], bmeio[D(8)])

    def test_cliente_avulsa_reduz_repasse_suportavel(self):
        for x in b2.fronteiras_remuneracao(POS):
            self.assertLess(x["repasse_max_h_cliente_avulsa_K-RET1_min"], x["repasse_max_h_apos_aquisicao"])
            self.assertGreater(x["repasse_max_h_cliente_recorrente_K-RET1_max"], x["repasse_max_h_apos_aquisicao"])

    def test_hora_comprometida_menor_e_deslocamento(self):
        rem = b2.remuneracao(POS)
        for x in rem:
            self.assertLessEqual(x["liquido_h_comprometida"], x["liquido_h_trabalhada"])
        a = [x for x in rem if x["horas"] == 4 and x["modelo"] == "hora" and x["repasse_hora"] == 30 and x["visitas_dia"] == 1]
        por_desloc = sorted(a, key=lambda x: x["deslocamento_dia_min"])
        self.assertGreater(por_desloc[0]["liquido_h_comprometida"], por_desloc[-1]["liquido_h_comprometida"])


class TestB03B04(unittest.TestCase):
    def test_modos_equivalentes(self):
        m = b2.monetizacao(POS)
        for h in b2.DURACOES:
            a = [x for x in m if x["horas"] == h and x["modo"] == "comissao_sem_reembolso"][0]
            b = [x for x in m if x["horas"] == h and x["modo"] == "acrescimo_repasse"][0]
            self.assertEqual(a["preco_lista"], b["preco_lista"])

    def test_custos_seis_categorias_e_sem_duplicidade(self):
        c = b2.custos(POS)
        cats = {x["categoria"] for x in c}
        self.assertEqual(cats, {"Tecnologia", "Financeiro", "Comercial", "Operacional", "Segurança", "Administrativo"})
        chaves = [(x["servicos_mes"], x["conta"], x["item"]) for x in c]
        self.assertEqual(len(chaves), len(set(chaves)))
        self.assertTrue(all(x["classificacao"] for x in c))

    def test_delegavel_nao_menor_que_piloto(self):
        c = b2.custos(POS)
        idx = {(x["servicos_mes"], x["conta"], x["item"]): x["brl_mes"] for x in c}
        for (n, conta, item), val in idx.items():
            if conta == "desembolso_piloto":
                self.assertGreaterEqual(idx[(n, "integral_delegavel", item)], val, item)


if __name__ == "__main__":
    unittest.main()
