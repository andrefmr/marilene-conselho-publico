"""Testes iniciais de consistência da IC04-B (Bloco 1).

Rodar:  IC04B_ENTRADAS=/caminho/isolado python3 -I -m unittest discover -s testes -v
(os testes de inventário são pulados sem IC04B_ENTRADAS).
"""
import os
import sys
import unittest
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent / "lab"
sys.path.insert(0, str(LAB))

import dominantes  # noqa: E402
import harmonizacao as hz  # noqa: E402
from comum import REPO, num, sha256  # noqa: E402
from fluxos import (Estrutura, Servico, capital_giro, fronteira_linear, mensal,  # noqa: E402
                    profissional, razao)
from registro import carregar, validar  # noqa: E402

TOL = D("0.000000001")
MODOS = ["pct_total", "pct_servico", "fixa", "preco_fechado"]


def servicos_variados():
    base = Servico(preco_fechado=D(205))
    for modo in MODOS:
        for desc, fin in [(D(0), D(1)), (D(10), D(1)), (D(10), D(0)), (D(15), D("0.4"))]:
            for g in (D(0), D(20)):
                for trib in ("T-A", "T-B"):
                    for gw in ("stripe", "asaas"):
                        yield replace(base, modo_receita=modo, desconto_pct=desc,
                                      desconto_financiado_marilene=fin, gorjeta=g,
                                      base_tributaria=trib, gateway=gw)


class TestRegistro(unittest.TestCase):
    def setUp(self):
        self.reg = carregar()

    def test_registro_sem_erros(self):
        self.assertEqual(validar(self.reg), [])

    def test_vazio_nao_e_zero(self):
        self.assertIsNone(num(""))
        self.assertIsNone(num("   "))
        self.assertEqual(num("0"), D(0))
        self.assertEqual(num("143,00"), D("143.00"))

    def test_lacunas_sem_valor(self):
        for p in self.reg.values():
            if p["classe"] == "L":
                self.assertTrue(all(p[k + "_num"] is None for k in ("minimo", "base", "maximo")), p["id"])

    def test_faixas_hipoteticas_marcadas_H(self):
        for p in self.reg.values():
            if p["tipo"] == "faixa_hipotetica":
                self.assertEqual(p["classe"], "H", p["id"])

    def test_cada_lacuna_K_tem_substituto_H(self):
        from lacunas import SUBST_K
        self.assertEqual(sorted(SUBST_K), [f"K{i:02d}" for i in range(1, 14)])

    def test_validador_detecta_erros(self):
        ruim = {"Z1": dict(self.reg["R08"], id="Z1", minimo_num=D(50))}
        self.assertTrue(any("mínimo" in e or "base" in e for e in validar(ruim)))
        lac = {"Z2": dict(self.reg["X01"], id="Z2", base_num=D(0))}
        self.assertTrue(validar(lac))


class TestConservacao(unittest.TestCase):
    def test_cada_real_tem_um_destino(self):
        for s in servicos_variados():
            r = razao(s)
            destinos = r["repasse"] + r["reembolsos"] + r["gorjeta"] + r["receita_marilene"]
            self.assertLessEqual(abs(r["cliente_paga"] - destinos), TOL, s)

    def test_desconto_financiado_uma_vez(self):
        for s in servicos_variados():
            r = razao(s)
            self.assertLessEqual(abs(r["desconto_marilene"] + r["desconto_profissional"] - r["desconto"]), TOL)

    def test_contribuicao_por_dois_caminhos(self):
        """Pela receita ou pelo valor cobrado: o repasse não é subtraído duas vezes."""
        for s in servicos_variados():
            r = razao(s)
            custos = (r["processamento"] + r["custo_repasse"] + r["contestacao"] + r["mensageria"]
                      + r["ia"] + r["perdas_excecao"] + r["tributos"] + r["custo_humano"])
            via_gmv = r["cliente_paga"] - r["repasse"] - r["reembolsos"] - r["gorjeta"] - custos
            self.assertLessEqual(abs(via_gmv - r["contribuicao_economica"]), TOL)

    def test_duas_contas_sem_dupla_contagem_do_fundador(self):
        for fund in (True, False):
            s = Servico(suporte_pelo_fundador=fund)
            r = razao(s)
            self.assertLessEqual(abs(r["custo_humano_caixa"] + r["imputado_fundador"] - r["custo_humano"]), TOL)
            self.assertLessEqual(abs(r["contribuicao_caixa_piloto"] - r["imputado_fundador"]
                                     - r["contribuicao_economica"]), TOL)

    def test_fixos_mensais_duas_contas(self):
        s, e = Servico(), Estrutura()
        m = mensal(s, e, D(100))
        dif = m["resultado_caixa_piloto"] - m["resultado_economico_delegavel"]
        self.assertLessEqual(abs(dif - m["memo_custo_imputado_fundador"]), D("0.0000001"))

    def test_processamento_uma_vez_por_cobranca(self):
        s = Servico(gateway="asaas", pix_participacao=D(100))
        self.assertEqual(razao(s)["processamento"], D("2.15"))
        s2 = replace(s, gorjeta=D(30))
        self.assertEqual(razao(s2)["processamento"], D("2.15"))

    def test_repasse_por_lote_nao_por_servico(self):
        um = razao(Servico(servicos_por_repasse=D(1)))["custo_repasse"]
        lote = razao(Servico(servicos_por_repasse=D(5)))["custo_repasse"]
        self.assertLess(lote, um)


class TestSinaisEUnidades(unittest.TestCase):
    def test_hora_comprometida_maior_que_trabalhada(self):
        for v in (D(1), D(2)):
            p = profissional(Servico(visitas_dia=v))
            self.assertGreaterEqual(p["horas_comprometidas"], p["horas_trabalhadas"])
            self.assertLessEqual(p["liquido_hora_comprometida"], p["liquido_hora_trabalhada"])

    def test_monotonicidade(self):
        base = Servico(modo_receita="preco_fechado", preco_fechado=D(205))
        c = lambda **k: razao(replace(base, **k))["contribuicao_economica"]  # noqa: E731
        self.assertLess(c(repasse_hora=D(35)), c(repasse_hora=D(30)))
        self.assertGreater(c(preco_fechado=D(230)), c(preco_fechado=D(205)))
        self.assertLess(c(suporte_min=D(40)), c(suporte_min=D(20)))
        self.assertLess(c(excecao_pct=D(15)), c(excecao_pct=D(5)))
        self.assertLess(c(cambio=D(7)), c(cambio=D(5)))
        self.assertLess(c(base_tributaria="T-B"), c(base_tributaria="T-A"))
        pf = Servico(modo_receita="pct_total")
        self.assertGreater(razao(replace(pf, taxa_pct=D(25)))["receita_marilene"],
                           razao(replace(pf, taxa_pct=D(15)))["receita_marilene"])

    def test_desconto_da_marilene_nao_reduz_repasse(self):
        a = razao(Servico(desconto_pct=D(0)))
        b = razao(Servico(desconto_pct=D(20), desconto_financiado_marilene=D(1)))
        self.assertEqual(a["repasse"], b["repasse"])
        self.assertLess(b["receita_marilene"], a["receita_marilene"])

    def test_D05_termino_antecipado_nao_reduz_remuneracao(self):
        """O repasse depende das horas contratadas, não das executadas."""
        s = Servico(horas_profissional=D(4))
        self.assertEqual(razao(s)["repasse"], D(120))

    def test_duas_profissionais_nao_dividem_tempo(self):
        uma = Servico(horas_profissional=D(8), profissionais=1)
        duas = Servico(horas_profissional=D(8) * D("1.10"), profissionais=2)
        self.assertGreaterEqual(duas.horas_profissional, uma.horas_profissional)
        self.assertGreater(razao(duas)["repasse"], razao(uma)["repasse"])

    def test_equilibrio_indefinido_com_contribuicao_nao_positiva(self):
        s = Servico(modo_receita="preco_fechado", preco_fechado=D(140))
        m = mensal(s, Estrutura(), D(100))
        self.assertIsNone(m["equilibrio_economico_servicos"])

    def test_equilibrio_definido_e_consistente(self):
        s = Servico(modo_receita="preco_fechado", preco_fechado=D(330), cac_cliente=D(20))
        m = mensal(s, Estrutura(), D(100))
        n = m["equilibrio_economico_servicos"]
        self.assertIsNotNone(n)
        self.assertLessEqual(abs(mensal(s, Estrutura(), n)["resultado_economico_delegavel"]), D("0.000001"))

    def test_fronteira_linear_repasse_maximo(self):
        base = Servico(modo_receita="preco_fechado", preco_fechado=D(205))
        f = lambda r: razao(replace(base, repasse_hora=r))["contribuicao_economica"]  # noqa: E731
        x, linear = fronteira_linear(f, D(20), D(40))
        self.assertTrue(linear)
        self.assertLessEqual(abs(f(x)), D("0.000001"))

    def test_fronteira_linear_preco_minimo(self):
        base = Servico(modo_receita="preco_fechado", preco_fechado=D(205))
        f = lambda p: razao(replace(base, preco_fechado=p))["contribuicao_economica"]  # noqa: E731
        x, linear = fronteira_linear(f, D(180), D(240))
        self.assertTrue(linear)
        self.assertLessEqual(abs(f(x)), D("0.000001"))

    def test_casos_extremos(self):
        r = razao(Servico(taxa_pct=D(0)))
        self.assertEqual(r["receita_marilene"], D(0))
        self.assertLess(r["contribuicao_economica"], 0)  # sem receita, custos não somem
        self.assertEqual(capital_giro(Servico(pix_participacao=D(100)), D(0)), D(0))
        with self.assertRaises(ValueError):
            razao(Servico(modo_receita="preco_fechado", preco_fechado=None))

    def test_conversao_usd_separa_campos(self):
        a = razao(Servico(spread_pct=D(0), iof_pct=D(0)))["mensageria"]
        b = razao(Servico(spread_pct=D(2), iof_pct=D(0)))["mensageria"]
        c = razao(Servico(spread_pct=D(2), iof_pct=D("3.5")))["mensageria"]
        self.assertLess(a, b)
        self.assertLess(b, c)

    def test_arredondamento_so_na_saida(self):
        s = Servico(taxa_pct=D(17))
        r = razao(s)
        self.assertNotEqual(r["preco_lista"], round(r["preco_lista"], 2))  # Decimal completo
        self.assertLessEqual(abs(r["cliente_paga"] - r["repasse"] - r["reembolsos"] - r["receita_marilene"]), TOL)


class TestHarmonizacao(unittest.TestCase):
    def test_horas(self):
        self.assertEqual(hz.horas("3h"), D(3))
        self.assertEqual(hz.horas("4h30"), D("4.5"))
        self.assertEqual(hz.horas("5 horas"), D(5))
        self.assertEqual(hz.horas("6h15"), D("6.25"))
        self.assertIsNone(hz.horas("8 h (opção máxima de duração)"))
        self.assertIsNone(hz.horas(""))

    def test_estrutura_preco_reproduz_donamaid(self):
        ofs = [{"plataforma": "X", "modalidade": "Convencional", "profissionais": "",
                "horas_tela": D(h), "preco_tela": D("104.90") + 23 * D(h)} for h in (4, 5, 6, 7)]
        e = hz.estrutura_preco(ofs)[0]
        self.assertEqual(e["marginal_brl_h"], D("23.00"))
        self.assertEqual(e["fixo_implicito_brl"], D("104.90"))


class TestTriagem(unittest.TestCase):
    def test_triagem_roda_e_ordena(self):
        t = dominantes.triagem(carregar())
        amps = [D(x["amplitude_contribuicao_servico"]) for x in t]
        self.assertEqual(amps, sorted(amps, reverse=True))
        self.assertTrue(all(x["classe"] == "H" for x in t))


@unittest.skipUnless(os.environ.get("IC04B_ENTRADAS"), "sem IC04B_ENTRADAS")
class TestInventario(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import inventario as inv
        cls.ent = Path(os.environ["IC04B_ENTRADAS"])
        cls.base = inv.inventario_base_ic04a(cls.ent)
        cls.arqs = inv.inventario_arquivos(cls.ent)

    def test_originais_conferem_manifesto(self):
        for ln in (REPO / "04-investigacoes/MANIFESTO.sha256").read_text().splitlines():
            h, rel = ln.split(None, 1)
            self.assertEqual(sha256(REPO / rel.strip()), h)

    def test_manifestos_internos(self):
        self.assertFalse([a for a in self.arqs if a["manifesto_interno"] in ("DIVERGE", "fora_do_manifesto")])

    def test_contagens_ic04a(self):
        import collections
        self.assertEqual(len(self.base), 390)
        c = collections.Counter(x["familia"] for x in self.base)
        self.assertEqual(dict(c), {"A": 34, "C": 19, "E": 51, "M": 263, "K": 13, "D": 10})

    def test_classes_originais_preservadas(self):
        from comum import ler_csv, SUB_IC04A
        orig = {x["id"]: x["classe"] for x in ler_csv(self.ent / SUB_IC04A / "07-base-claude.csv")}
        for x in self.base:
            self.assertEqual(x["classe_original"], orig[x["id_ic04a"]])

    def test_K_vazios(self):
        for x in self.base:
            if x["familia"] == "K":
                self.assertEqual((x["valor_min"], x["valor_max"]), ("", ""))

    def test_origens_do_registro_existem(self):
        import re
        ids = {x["id_ic04a"] for x in self.base}
        prefixos = {re.sub(r"[a-z]$", "", i) for i in ids}
        for p in carregar().values():
            for tok in re.findall(r"IC04-A ([ACDEKM]\d{2}[a-z]?)", p["origem"]):
                self.assertTrue(tok in ids or tok in prefixos, (p["id"], tok))


if __name__ == "__main__":
    unittest.main()
