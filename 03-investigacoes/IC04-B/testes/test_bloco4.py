"""Testes do Bloco 4 (B07, B08, consolidação e auditoria automática)."""
import sys
import unittest
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lab"))
import bloco4 as b  # noqa: E402
import bloco31  # noqa: E402
import motor  # noqa: E402
import registro11  # noqa: E402
from comum import CONFIG  # noqa: E402

ET = b.etapas("base")
ALT = b.alternativas_investimento(ET, "base")
MED = b.medicoes()


class Registro(unittest.TestCase):
    def test_v4_contem_v31_sem_alteracao(self):
        r31 = registro11.ler_linhas(CONFIG / "parametros-v3.1.csv")
        r4 = registro11.ler_linhas(CONFIG / "parametros-v4.csv")
        self.assertEqual(r4[:len(r31)], r31)
        self.assertEqual(len(r4), len(r31) + 20)

    def test_novos_sao_hipoteses(self):
        r31 = {x["id"] for x in registro11.ler_linhas(CONFIG / "parametros-v3.1.csv")}
        for pid, p in b.REG.items():
            if pid not in r31:
                self.assertEqual(p["classe"], "H", pid)
                self.assertTrue(p["limitacoes"].strip())

    def test_valores_iguais_ao_registro_do_31(self):
        for pid in ("K-RET1", "K-CAC1", "P14", "W01", "S04"):
            self.assertEqual(b.v(b.REG, pid), bloco31.v(bloco31.REG, pid))

    def test_sem_literais_materiais(self):
        import ast
        arv = ast.parse(Path(b.__file__).read_text(encoding="utf-8"))
        for no in ast.walk(arv):
            if isinstance(no, ast.Call) and getattr(no.func, "id", "") == "D" and no.args \
                    and isinstance(no.args[0], ast.Constant):
                # só durações, domínios de busca e constantes de unidade
                self.assertIn(str(no.args[0].value), {"0", "1", "60", "4", "6", "8", "100", "300", "600", "0.5", "2", "0.01"})


class B07Etapas(unittest.TestCase):
    def test_seis_etapas_tres_cenarios(self):
        self.assertEqual({x["etapa"] for x in ET}, {e for e, *_ in b.ETAPAS})
        self.assertEqual({x["cenario"] for x in ET}, {"favoravel", "base", "adverso"})

    def test_componentes_separados_sem_dupla_contagem(self):
        for x in ET:
            consumo = x["investimento_inicial"] + x["custo_evidencia_monetario"] + max(-x["resultado_caixa_operacional_etapa"], D(0))
            self.assertEqual(x["desembolso_liquido_etapa"], round(consumo, 2))
            self.assertGreaterEqual(x["trabalho_nao_remunerado_fundador_brl"], 0)
            self.assertGreaterEqual(x["subsidio_deliberado_opcional_atratividade"], 0)

    def test_preparacao_sem_servicos(self):
        for x in ET:
            if x["etapa"] == "E0_preparacao":
                self.assertEqual(x["servicos_mes"], 0)
                self.assertEqual(x["investimento_inicial"], b.v(b.REG, "S04"))

    def test_terceirizado_reduz_horas_do_fundador(self):
        e4 = {x["alternativa_execucao"]: x for x in ET if x["etapa"] == "E4_estabilizacao" and x["cenario"] == "base"}
        self.assertLess(e4["A2_A1_mais_atendimento_por_demanda"]["horas_fundador_operacao"],
                        e4["A0_fundador_executa_tudo"]["horas_fundador_operacao"])

    def test_adverso_pior_que_base_pior_que_favoravel(self):
        for etapa in ("E1_validacao_operacional", "E2_validacao_comercial", "E3_validacao_economica"):
            r = {x["cenario"]: x["resultado_caixa_operacional_etapa"] for x in ET if x["etapa"] == etapa}
            self.assertLess(r["adverso"], r["base"])
            self.assertLess(r["base"], r["favoravel"])

    def test_subsidio_nulo_no_favoravel(self):
        # deslocamento mínimo no favorável: o líquido já atinge o alvo R22
        for x in ET:
            if x["cenario"] == "favoravel" and x["etapa"] != "E0_preparacao":
                self.assertEqual(x["subsidio_deliberado_opcional_atratividade"], 0)

    def test_subsidio_entrega_o_alvo(self):
        c = bloco31.montar(D(4), bloco31.cenarios_nomeados()["base"], {}, "piloto")
        alvo = b.v(b.REG, "R22")
        s = b.subsidio_atratividade({D(4): c}, alvo)
        p0 = motor.profissional(c, motor.razao(c, b.CAT))["liquido_hora_comprometida"]
        self.assertEqual(s > 0, p0 < alvo)

    def test_aviso_sem_orcamento(self):
        self.assertTrue(all("nenhum orçamento aprovado" in x["aviso"] for x in ET + ALT))


class B07Alternativas(unittest.TestCase):
    def test_progressivas_monotonas_em_meses(self):
        for sc in ("favoravel", "base", "adverso"):
            for crit in b.CRITERIOS_ESCOLHA:
                ms = [x["meses_total"] for x in ALT if x["cenario"] == sc and x["criterio_escolha"] == crit]
                self.assertEqual(ms, sorted(ms))

    def test_necessidade_maxima_nao_decresce(self):
        for sc in ("favoravel", "base", "adverso"):
            ns = [x["necessidade_maxima_de_caixa_acumulada"] for x in ALT
                  if x["cenario"] == sc and x["criterio_escolha"] == b.CRITERIOS_ESCOLHA[0]]
            self.assertEqual(ns, sorted(ns))

    def test_capacidade_do_fundador_respeitada_quando_possivel(self):
        # se alguma execução simulada da etapa cabe na capacidade H, a escolhida também cabe
        for x in ALT:
            if x["criterio_escolha"] != b.CRITERIOS_ESCOLHA[1]:
                continue
            for par in x["execucao_por_etapa"].split(" | "):
                etapa, alt = par.split(":")
                cand = [e for e in ET if e["etapa"] == etapa and e["cenario"] == x["cenario"]]
                escolhida = next(e for e in cand if e["alternativa_execucao"] == alt)
                if any(e["acima_da_capacidade_H_do_fundador"] == "não" for e in cand):
                    self.assertEqual(escolhida["acima_da_capacidade_H_do_fundador"], "não", (x["cenario"], etapa))

    def test_adverso_excede_capacidade_ja_na_validacao_economica(self):
        e3 = next(e for e in ET if e["etapa"] == "E3_validacao_economica" and e["cenario"] == "adverso")
        self.assertEqual(e3["acima_da_capacidade_H_do_fundador"], "sim")

    def test_adverso_custa_mais_se_os_criterios_forem_ignorados(self):
        a = {(x["cenario"], x["alternativa"]): x["necessidade_maxima_de_caixa_acumulada"] for x in ALT
             if x["criterio_escolha"] == b.CRITERIOS_ESCOLHA[0]}
        self.assertGreater(a[("adverso", "I5_ate_crescimento")], 10 * a[("adverso", "I1_ate_validacao_operacional")])


class B08(unittest.TestCase):
    def test_dependencias_respeitadas(self):
        pos = {x["id"]: x["ordem_proposta_bloco4"] for x in MED}
        for x in MED:
            for d in x["dependencias"].split():
                self.assertLess(pos[d], pos[x["id"]], (d, x["id"]))

    def test_quatro_criterios_separados_sem_nota_composta(self):
        for x in MED:
            for k in ("impacto_muda_sinal", "custo_dificuldade", "momento", "dependencias"):
                self.assertIn(k, x)
            self.assertNotIn("nota_composta", x)
            self.assertIn(x["momento"], b.ORDEM_MOMENTO)

    def test_tres_estados_de_evidencia_distintos(self):
        for x in MED:
            trio = {x["ausencia_de_evidencia"], x["evidencia_insuficiente"], x["evidencia_desfavoravel"]}
            self.assertEqual(len(trio), 3, x["id"])

    def test_pre_piloto_primeiro(self):
        self.assertEqual({x["id"] for x in MED[:3]}, {"M01", "M02", "M03"})

    def test_mix_incluido(self):
        m15 = next(x for x in MED if x["id"] == "M15")
        self.assertEqual(m15["impacto_muda_sinal"], "sim")

    def test_oito_dimensoes_do_comando(self):
        self.assertEqual({x["dimensao"] for x in MED},
                         {"tecnologia", "demanda", "disponibilidade", "atratividade", "preco", "qualidade",
                          "operacao", "sustentabilidade"})

    def test_criterios_por_etapa(self):
        cr = b.criterios()
        self.assertEqual({x["etapa"] for x in cr}, {e for e, *_ in b.ETAPAS})
        for x in cr:
            for k in ("continuar", "ajustar", "suspender_temporariamente", "interromper_ou_encerrar"):
                self.assertTrue(x[k].strip())
            self.assertIn("custo já incorrido não justifica continuar", x["regra_geral"])

    def test_fronteiras_coerentes_com_o_registro(self):
        fr = {(x["parametro"], x["cenario"][:4]): x for x in b.fronteiras_decisao()}
        # base: retenção base (4) abaixo da fronteira; CAC base (80) acima da fronteira
        self.assertGreater(fr[("K-RET1", "base")]["fronteira"], b.v(b.REG, "K-RET1"))
        self.assertLess(fr[("K-CAC1", "base")]["fronteira"], b.v(b.REG, "K-CAC1"))


class Consolidacao(unittest.TestCase):
    def test_tabela_da_passagem_completa(self):
        c = b.consolidacao()
        self.assertGreaterEqual(len(c), 15)
        sit = {x["situacao"].split()[0] for x in c}
        self.assertTrue({"corrigida", "substituída", "condicionada", "reforçada"} <= sit)
        self.assertTrue(any("B não é limite nem teto comercial" in x["motivo"] for x in c))
        self.assertTrue(any("≠ rentável e operacionalmente disponível" in x["motivo"] for x in c))

    def test_auditoria_automatica_sem_falhas(self):
        self.assertTrue(all(x["resultado"] == "ok" for x in b.auditoria()))


class AuditoriaPar8(unittest.TestCase):
    def test_achados_documentados_a2_e_a5(self):
        import auditoria as a
        a.LINHAS.clear()
        for f in (a.formulas_e_conservacao, a.formulas_recalculo_publicado, a.unidades, a.sinais, a.comportamentos,
                  a.extremos, a.arredondamentos, a.consistencia, a.mix_duracoes, a.metodologicas):
            f()
        achados = sorted(x["tratamento"][:9] for x in a.LINHAS if x["resultado"] != "ok")
        self.assertEqual(achados, ["achado A2", "achado A5"])
        itens = {x["item_par8"] for x in a.LINHAS}
        self.assertTrue({"fórmulas", "unidades", "sinais", "arredondamentos", "consistência entre tabelas",
                         "dupla contagem", "casos extremos", "comportamentos esperados"} <= itens)

    def test_entrevista_vira_hora_do_fundador_no_b4(self):
        x = b.mensal("base", "A0_fundador_executa_tudo", D(130))
        self.assertGreater(x["entrevista_h_fundador"], 0)
        y = b.mensal("base", "A4_papel_acumulado_contratado", D(130))
        self.assertEqual(y["entrevista_h_fundador"], 0)


if __name__ == "__main__":
    unittest.main()
