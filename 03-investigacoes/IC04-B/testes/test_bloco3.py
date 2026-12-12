"""Testes do Bloco 3 (B05 e B06)."""
import sys
import unittest
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lab"))
import bloco3 as b  # noqa: E402
import motor  # noqa: E402

TENSAO = b.tensao()
RESUMO, NIVEIS = b.escala()


class B05Tensao(unittest.TestCase):
    def test_alvo_de_atratividade_atingido(self):
        for x in TENSAO:
            if x["estrutura"].startswith("alvo_liquido_"):
                alvo = D(x["estrutura"].split("_")[2])
                self.assertLessEqual(abs(x["liquido_h_comprometida"] - alvo), D("0.01"), x)

    def test_remuneracao_nao_reduzida_para_viabilizar(self):
        """O preço mínimo sobe com a meta de atratividade; a meta não é cortada."""
        for h in b.DUR:
            ps = [x["preco_minimo_apos_aquisicao"] for x in TENSAO
                  if x["horas"] == h and x["estrutura"].startswith("alvo_liquido_")]
            self.assertEqual(ps, sorted(ps))
            self.assertEqual(len(ps), 3)

    def test_preco_minimo_zera_contribuicao(self):
        x = [t for t in TENSAO if t["horas"] == 6 and t["estrutura"] == "hora_R08"][0]
        c = b.cen(6, modo="preco_fechado", preco_fechado=x["preco_minimo_apos_aquisicao"],
                  **b.estruturas()["hora_R08"])
        self.assertLessEqual(abs(motor.razao(c, b.CAT)["contribuicao_apos_aquisicao"]), D("0.05"))

    def test_natureza_sob_hipotese(self):
        self.assertTrue(all(x["natureza"] == b.NATUREZA for x in TENSAO))
        self.assertTrue(all("comprovad" not in x["situacao_apos_aquisicao"] for x in TENSAO))


class B05Unitarios(unittest.TestCase):
    def test_d05_superdimensionado_igual_base(self):
        u = {x["cenario"]: x for x in b.cenarios_unitarios()}
        for h in b.DUR:
            base = u[f"{h}h hora_R08 B_meio base (K-RET1=4)"]
            sup = u[f"{h}h hora_R08 superdimensionado ×0,7"]
            sub = u[f"{h}h hora_R08 subdimensionado ×1,3"]
            self.assertEqual(base["contribuicao_economica"], sup["contribuicao_economica"])
            self.assertLess(sub["contribuicao_economica"], base["contribuicao_economica"])
            self.assertEqual(base["preco_cliente"], sub["preco_cliente"])

    def test_duas_profissionais_e_dois_dias_custam_mais(self):
        u = {x["cenario"]: x for x in b.cenarios_unitarios()}
        um = u["8h uma profissional hora_R08"]["contribuicao_economica"]
        self.assertLess(u["8h duas profissionais (+10%) hora_R08"]["contribuicao_economica"], um)
        self.assertLess(u["8h em dois dias hora_R08"]["contribuicao_economica"], um)

    def test_condicao_coerente(self):
        for x in b.cenarios_unitarios():
            c = x["contribuicao_apos_aquisicao"]
            self.assertEqual(x["condicao"], "positiva" if c > 0 else ("equilíbrio" if c == 0 else "negativa"))


class B06Escala(unittest.TestCase):
    def test_ordem_dos_cenarios(self):
        val = {}
        for x in RESUMO:
            val[x["cenario"]] = x["nivel2_contrib_apos_aquisicao_mix"]
        self.assertGreater(val["favoravel"], val["base"])
        self.assertGreater(val["base"], val["adverso"])
        self.assertGreater(val["adverso"], val["severo"])

    def test_sem_equilibrio_com_contribuicao_nao_positiva(self):
        for x in RESUMO:
            if x["nivel2_contrib_apos_aquisicao_mix"] <= 0 and x["conta"] == "economico_estabilizado":
                self.assertIsNone(x["nivel3_menor_escala_servicos_mes"])
                self.assertIn("inexistente", x["nivel3_status"])

    def test_menor_escala_e_minima(self):
        nome = "favoravel"
        cens = {h: b.montar(h, b.cenarios_nomeados()[nome]["preco"], b.cenarios_nomeados()[nome]["kw"], b.EX_DELEG)
                for h in b.DUR}
        e = motor.estrutura_do_registro(b.REG, executores=b.EX_DELEG, maturidade="madura")
        n, _ = b.menor_escala(cens, e, "caixa_estabilizado", b.GRUPO)
        self.assertIsNotNone(n)
        self.assertGreaterEqual(b.resultado_mix(cens, e, D(n), "caixa_estabilizado", b.GRUPO), 0)
        self.assertLess(b.resultado_mix(cens, e, D(n - 10), "caixa_estabilizado", b.GRUPO), 0)

    def test_piloto_sem_pagar_fundador_nao_e_menor_que_economico(self):
        for x in NIVEIS:
            if x["organizacao"] == "fundador_executa" and x["conta"] == "economico_estabilizado":
                par = [y for y in NIVEIS if y["cenario"] == x["cenario"] and y["organizacao"] == "fundador_executa"
                       and y["conta"] == "piloto_fundador_nao_remunerado" and y["servicos_mes"] == x["servicos_mes"]][0]
                self.assertGreaterEqual(par["resultado_mes"], x["resultado_mes"])

    def test_sensibilidade_ordenada_e_d05(self):
        s = b.sensibilidade()
        amps = [x["amplitude_contribuicao"] for x in s]
        self.assertEqual(amps, sorted(amps, reverse=True))
        t07 = [x for x in s if x["variavel"].startswith("erro")][0]
        self.assertEqual(t07["contrib_apos_aquisicao_mix_baixo"], t07["contrib_base"])


if __name__ == "__main__":
    unittest.main()
