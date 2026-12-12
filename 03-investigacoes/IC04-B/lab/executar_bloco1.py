"""Executa o Bloco 1 da IC04-B e grava os resultados em resultados/.

Uso:
    python3 -I lab/preparar_entradas.py /caminho/isolado
    IC04B_ENTRADAS=/caminho/isolado python3 -I lab/executar_bloco1.py
"""
import sys
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from comum import RESULTADOS, dir_entradas, gravar_csv  # noqa: E402
import dominantes  # noqa: E402
import harmonizacao as hz  # noqa: E402
import inventario as inv  # noqa: E402
import lacunas  # noqa: E402
from fluxos import capital_giro, mensal, profissional, razao  # noqa: E402
from registro import carregar, validar  # noqa: E402

MAPA_FLUXOS = [
    (1, "Preço de lista do serviço", "—", "—", "regra de monetização (M01/M02) ou preço fechado", "na contratação", "—", "ambas", "C07 a C09, M01, M02"),
    (2, "Desconto ou subsídio", "Marilene ou profissional", "cliente", "% do preço de lista", "na cobrança", "M03: fração Marilene (base 1)", "ambas", "M03"),
    (3, "Pagamento da cliente", "cliente", "conta de pagamento", "preço − desconto + gorjeta", "D0 (Pix até T+2, cartão até 30 d)", "cliente", "ambas", "F10, F11"),
    (4, "Custo de processamento", "conta de pagamento", "processador", "uma vez por cobrança, sobre o total cobrado", "na liquidação", "Marilene (cenário base)", "ambas", "F01 a F05, F08"),
    (5, "Repasse devido à profissional", "conta de pagamento", "profissional", "repasse/h × horas pagas − desconto financiado por ela", "por lote (F12)", "—", "ambas", "R08, F12"),
    (6, "Reembolsos e gorjeta", "conta de pagamento", "profissional", "repasse integral, sem taxa", "com o repasse", "cliente", "ambas", "R09"),
    (7, "Custo de repasse", "Marilene", "processador", "% do lote + fixo por lote + conta ativa/mês", "por lote e por mês", "Marilene", "ambas", "F06, F07"),
    (8, "Receita econômica da Marilene", "conta de pagamento", "Marilene", "preço − valor da profissional − reembolsos − desconto da Marilene", "com a liquidação", "—", "ambas", "M01, M02"),
    (9, "Tributos", "Marilene", "fisco", "T-A: receita própria · T-B: valor cobrado sem gorjeta", "mensal", "Marilene", "ambas", "X01 a X03"),
    (10, "Custos variáveis de tecnologia", "Marilene", "fornecedores", "mensagens e tokens × câmbio × spread × IOF", "mensal", "Marilene", "ambas", "G04 a G09, G12 a G14"),
    (11, "Perdas: contestação e exceções", "Marilene", "cliente ou profissional", "incidência × perda líquida, uma vez por evento", "no evento", "Marilene quando o erro é dela", "ambas", "F09, O01, O02"),
    (12, "Horas humanas por serviço", "Marilene", "fundador ou equipe", "minutos × custo/h", "mensal", "fundador (piloto) ou contratado (delegável)", "caixa: só contratado · econômica: todas", "O03 a O05, P01, P03, P04"),
    (13, "Contribuição por serviço", "—", "—", "receita − (4, 7, 9, 10, 11, 12)", "—", "—", "duas versões", ""),
    (14, "Aquisição amortizada", "Marilene", "canais", "CAC cliente ÷ serviços por cliente + CAC profissional ÷ serviços na vida", "na aquisição", "Marilene", "ambas", "K-CAC1, K-CAC2, K-RET1"),
    (15, "Custos fixos", "Marilene", "fornecedores e equipe", "tecnologia, contabilidade, jurídico, seguro, gestão e manutenção", "mensal", "Marilene", "caixa: sem horas do fundador · econômica: com substituição", "G10, G11, P05 a P10"),
    (16, "Resultado operacional", "—", "—", "serviços × (contribuição − aquisição) − fixos", "mensal", "—", "duas versões", "V01"),
    (17, "Caixa e capital de giro", "Marilene", "—", "repasse antes do recebimento + reserva", "diário", "Marilene", "caixa", "F10 a F12, W01"),
    (18, "Memória: custo imputado do fundador", "fundador", "—", "horas do fundador × custo de substituição", "mensal", "fundador (não desembolsado)", "só memória no piloto", "P11, P06"),
]
CAMPOS_MAPA = ["ordem", "fluxo", "de", "para", "base_de_calculo", "momento", "quem_financia",
               "conta", "parametros"]


def d2(x):
    return round(x, 2) if isinstance(x, D) else x


def main():
    ent = dir_entradas()
    RESULTADOS.mkdir(exist_ok=True)
    reg = carregar()
    erros = validar(reg)
    if erros:
        raise SystemExit("Registro inconsistente:\n" + "\n".join(erros))

    # 1. Inventário
    arqs = inv.inventario_arquivos(ent)
    gravar_csv(RESULTADOS / "inventario_arquivos.csv", arqs)
    base = inv.inventario_base_ic04a(ent)
    gravar_csv(RESULTADOS / "inventario_base_ic04a.csv", base)
    gravar_csv(RESULTADOS / "inventario_resumo_classes.csv", inv.resumo(base))
    gravar_csv(RESULTADOS / "inventario_premissas_ic03.csv", inv.inventario_premissas_ic03(ent))

    # 2. Registro de parâmetros (cópia de leitura) e lacunas
    campos = ["id", "nome", "categoria", "unidade", "minimo", "base", "maximo", "classe",
              "tipo", "origem", "justificativa", "contexto", "limitacoes", "uso"]
    gravar_csv(RESULTADOS / "registro_parametros.csv", list(reg.values()), campos)
    gravar_csv(RESULTADOS / "registro_lacunas.csv", lacunas.registro(ent))

    # 3. Harmonização
    gravar_csv(RESULTADOS / "unidades_harmonizadas.csv", hz.UNIDADES)
    ofertas = hz.ofertas_tela(ent)
    gravar_csv(RESULTADOS / "ofertas_tela_harmonizadas.csv", ofertas)
    gravar_csv(RESULTADOS / "estrutura_preco_tela.csv", hz.estrutura_preco(ofertas))
    gravar_csv(RESULTADOS / "ponte_esforco_duracao.csv", hz.ponte_esforco(ent, ofertas))

    # 4. Mapa de fluxos e razões ilustrativas
    gravar_csv(RESULTADOS / "mapa_fluxos.csv", [dict(zip(CAMPOS_MAPA, m)) for m in MAPA_FLUXOS])
    s0, e0 = dominantes.ponto_ilustrativo(reg)
    casos = [
        ("pct_total T-A", s0),
        ("pct_total T-B", replace(s0, base_tributaria="T-B")),
        ("fixa T-A", replace(s0, modo_receita="fixa", taxa_fixa=reg["M02"]["base_num"])),
        ("preco_fechado B 205 T-A", replace(s0, modo_receita="preco_fechado", preco_fechado=D(205))),
        ("pct_total desconto 10% financiado pela Marilene", replace(s0, desconto_pct=D(10))),
        ("duas profissionais, 8h-prof, sobrecarga incluída", replace(s0, profissionais=2, horas_profissional=D("8.8"))),
    ]
    linhas = []
    for nome, s in casos:
        r = razao(s)
        p = profissional(s, r)
        m = mensal(s, e0, reg["V01"]["base_num"])
        ln = {"caso": nome}
        ln.update({k: d2(v) for k, v in r.items()})
        ln.update({"prof_" + k: d2(v) for k, v in p.items()})
        ln.update({"mes_" + k: d2(v) for k, v in m.items()})
        ln["capital_giro_mes_base"] = d2(capital_giro(s, reg["V01"]["base_num"]))
        ln["aviso"] = "ponto ilustrativo H para testar a estrutura, não proposta"
        linhas.append(ln)
    gravar_csv(RESULTADOS / "razao_ilustrativa.csv", linhas)

    # 5. Triagem de variáveis potencialmente dominantes
    gravar_csv(RESULTADOS / "triagem_dominantes.csv", dominantes.triagem(reg))
    print("Bloco 1: resultados gravados em", RESULTADOS)


if __name__ == "__main__":
    main()
