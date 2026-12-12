"""Testes do Bloco 3.1 (terceiro parecer, itens 1 a 6)."""
import sys
import unittest
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lab"))
import bloco31 as b  # noqa: E402
import motor  # noqa: E402

PN = b.precos_necessarios()


class Item1Precos(unittest.TestCase):
    def test_preco_entrega_os_dois_alvos(self):
        for x in PN[::7]:
            c = b.cen(x["horas"], **b.estrutura_kw(x["estrutura"]))
            c = replace(c, repasse_hora=x["repasse_hora_necessario"], modo="preco_fechado", preco_fechado=x["preco_necessario"])
            r = motor.razao(c, b.CAT)
            p = motor.profissional(c, r)
            self.assertLessEqual(abs(r["contribuicao_apos_aquisicao"] - x["contribuicao_apos_aquisicao_alvo"]), D("0.05"))
            self.assertLessEqual(abs(p["liquido_hora_comprometida"] - x["liquido_h_comprometida_alvo"]), D("0.05"))

    def test_calcula_acima_da_amostra_sem_julgar(self):
        self.assertTrue(any("acima" in x["posicao_na_amostra"] for x in PN))
        self.assertTrue(all("não presumida" in x["leitura"] for x in PN))
        self.assertTrue(all("limite" not in x["posicao_na_amostra"] for x in PN))

    def test_monotonia(self):
        for h in b.DUR_TODAS:
            ps = [x["preco_necessario"] for x in PN if x["horas"] == h and x["estrutura"] == "hora"
                  and x["contribuicao_apos_aquisicao_alvo"] == 10]
            self.assertEqual(ps, sorted(ps))


class Item2Eficiencia(unittest.TestCase):
    def test_flags_de_descanso(self):
        ef = b.eficiencia()
        dois = [x for x in ef if x["combinacao"] == "4h+6h"]
        self.assertTrue(all(x["acima_fronteira_trabalho_8h"] == "sim" for x in dois))
        self.assertTrue(all("não demonstrada" in x["condicoes"] for x in ef))

    def test_deslocamento_entre_reduz_hora_liquida(self):
        f = lambda de: b.dia_de_trabalho((D(4), D(4)), "hora", D(120), de, D(30))["liquido_h_comprometida"]  # noqa: E731
        self.assertGreater(f(D(30)), f(D(90)))


class Item3Delegacao(unittest.TestCase):
    def test_intervalos_e_retornos(self):
        self.assertEqual(b.intervalos([(1, False), (2, True), (3, True), (4, False), (5, True)]), [(2, 3), (5, 5)])
        self.assertEqual(b.intervalos([(1, False), (2, False)]), [])

    def test_tres_contas_ordenadas_para_terceiro(self):
        ex, g = b.ALTERNATIVAS["A3_A2_mais_financeiro_terceirizado"]
        cens = {h: b.montar(h, {"preco": "B_meio"}, ex, "madura") for h in b.DUR}
        e1 = motor.estrutura_do_registro(b.REG, executores=ex, maturidade="madura", degraus=True)
        e2 = motor.estrutura_do_registro(b.REG, executores=ex, maturidade="madura", degraus=False)
        m = b.contas_mes(cens, e1, e2, D(200), g)
        # terceiro: P13 ≥ 1 torna a alternativa contínua ≤ referência; sem contratado, caixa = alternativa + memo
        self.assertLessEqual(m["economico_alternativa_continua"], m["economico_referencia"])
        self.assertLessEqual(abs(m["caixa_com_degraus"] - m["economico_alternativa_continua"] - m["memo_fundador"]), D("0.000001"))

    def test_resumo_marca_hipotese(self):
        res, env = b.delegacao_progressiva(limite=60)
        self.assertTrue(all("nenhuma alternativa verificada" in x["status_operacional"] for x in res))
        self.assertTrue(env)


class Item4Coortes(unittest.TestCase):
    def test_coortes_sem_probabilidade_e_fases(self):
        co = b.coortes()
        self.assertTrue(all(D(str(x["novas_clientes"])) >= 0 for x in co))
        v = {x["variante"] for x in co}
        self.assertEqual(len(v), 4)

    def test_desconto_sem_efeito_de_retencao_piora_caixa(self):
        co = b.coortes()
        sem = [x for x in co if x["variante"] == "sem_desconto_ret_base"][-1]
        com = [x for x in co if x["variante"] == "com_desconto_C05_ret_base"][-1]
        self.assertGreater(com["necessidade_de_caixa_ate_aqui"], sem["necessidade_de_caixa_ate_aqui"])

    def test_trabalho_do_fundador_separado(self):
        for x in b.coortes()[:5]:
            self.assertLessEqual(abs(x["resultado_economico_mes"] - (x["caixa_mes_fundador_nao_remunerado"]
                                                                     - x["trabalho_nao_remunerado_fundador_brl"])), D("0.02"))


class Item5Revisao(unittest.TestCase):
    def test_dois_dias_conta_dois_deslocamentos(self):
        c1 = b.cen(D("8.25"), dias_por_servico=1)
        c2 = b.cen(D("8.25"), dias_por_servico=2)
        p1 = motor.profissional(c1, motor.razao(c1, b.CAT))
        p2 = motor.profissional(c2, motor.razao(c2, b.CAT))
        self.assertGreater(p2["horas_comprometidas"], p1["horas_comprometidas"])
        self.assertEqual(motor.razao(c2, b.CAT)["reembolsos"], 2 * motor.razao(c1, b.CAT)["reembolsos"])

    def test_ponderacao_mix(self):
        rv = b.revisao_matematica()
        self.assertEqual(rv[0]["diferenca"], D("0.00"))

    def test_dias_invalido(self):
        with self.assertRaises(motor.PremissaInvalida):
            motor.razao(b.cen(D(4), dias_por_servico=0), b.CAT)

    def test_sem_literais_materiais(self):
        import ast
        arv = ast.parse((Path(b.__file__)).read_text(encoding="utf-8"))
        for no in ast.walk(arv):
            if isinstance(no, ast.Call) and getattr(no.func, "id", "") == "D" and no.args \
                    and isinstance(no.args[0], ast.Constant):
                self.assertIn(str(no.args[0].value), {"0", "1", "60", "3", "4", "6", "8", "200", "300", "3000"})


class Item6Robustez(unittest.TestCase):
    def test_classificacoes(self):
        rb = {x["conclusao"]: x["classificacao"] for x in b.robustez()}
        self.assertTrue(rb["Cliente avulsa com CAC base (R$80) não se paga com preço da amostra"].startswith("robusta"))
        self.assertTrue(rb["6h e 8h com R$30/h e preço da amostra têm contribuição negativa"].startswith("dependente"))
        self.assertTrue(b.valor_medicao())


if __name__ == "__main__":
    unittest.main()
