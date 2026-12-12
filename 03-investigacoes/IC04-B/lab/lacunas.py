"""Registro de lacunas da IC04-B (Bloco 1). Nenhuma lacuna é impeditiva para a
modelagem em papel; todas impedem homologar preço, repasse, taxa ou viabilidade."""
from __future__ import annotations

from pathlib import Path

from comum import SUB_IC04A, ler_csv

COMANDO = [
    ("A01", "Remuneração efetiva das diaristas em SP sem evidência representativa", "R08 (faixa H)", "coleta futura pareada (K01 a K03)"),
    ("A02", "WhatsApp: tarifa em BRL, categorias, BSP e configuração da conta", "G07 a G09, G12 a G14", "busca oficial no Bloco 2 e lista ChatGPT"),
    ("A03", "Custos de aquisição, qualificação e manutenção desconhecidos", "K-CAC1, K-CAC2, G11, S01, S03", "sensibilidade e CAC máximo suportável (Bloco 3)"),
    ("A04", "Pagamentos e tributação: split, processamento e incidência", "F01 a F12, X01 a X03", "cenários T-A e T-B, busca oficial seletiva"),
    ("A05", "Fontes decisivas sem evidência documental local suficiente", "ver lista de verificação", "até 40 buscas, lista ChatGPT"),
    ("A06", "Segurança: identidade, documentos, qualificação e proteção de dados", "S01 a S04", "faixas H, admissibilidade jurídica (S02) segue L"),
    ("A07", "Conversão, ocupação, recorrência, retenção e exceções desconhecidas", "K-RET1, O01, O02, R17, V01", "sensibilidade e critérios do Bloco 4"),
]

IC03 = [
    ("P-13", "Pesada do Claude com ou sem ×1,2 (fator 1,75 ou 2,1)", "T02", "rodar os dois valores, sem escolher"),
    ("P-15", "Escopo integral × janela priorizada", "T08", "rodar os dois casos, sem escolher"),
    ("IC03-MX", "Matriz de escopo pesada × serviços adicionais", "", "tratar extras como tempo adicional separado, sem sobrepor à pesada"),
    ("IC03-JUR", "Validação jurídica das fronteiras de 8h a 10h", "T04", "fronteiras como limite de cenário, sem conclusão jurídica"),
    ("IC03-AUTO", "Domínio do cálculo automático do dimensionamento", "", "fora do escopo econômico, só registrado"),
]

NOVAS = [
    ("LB-01", "Câmbio, spread e IOF dos custos em dólar não consultados", "G12 a G14", "busca oficial no Bloco 2"),
    ("LB-02", "Contribuição do MEI de 2026 e enquadramento da profissional", "R12", "busca oficial no Bloco 2"),
    ("LB-03", "Prazo de liquidação e antecipação do cartão", "F11", "busca oficial no Bloco 2"),
    ("LB-04", "Preço de APIs de verificação de identidade e de prova de vida", "S01", "busca no Bloco 2"),
    ("LB-05", "Multiplicador de custo do empregador CLT (encargos e benefícios)", "P03", "busca oficial no Bloco 2"),
    ("LB-06", "Custo de split e de transferências do Asaas para a configuração da Marilene", "F04, F05", "E15a da IC04-A segue L"),
    ("LB-07", "Preço de tela tem parte fixa por visita relevante: o preço por hora não é proporcional", "C04", "modelar preço como fixo + marginal no Bloco 2"),
    ("LB-08", "88 de 91 imagens da IC04-A não inspecionadas individualmente", "", "não declarar ausência absoluta de dados sensíveis"),
    ("LB-09", "Equivalência de escopo entre ofertas de tela (lavabo, extras, materiais)", "C01 a C03", "comparar só escopos equivalentes"),
]


def registro(ent: Path) -> list[dict]:
    out = []
    for i, d, sub, trat in COMANDO:
        out.append({"id": i, "origem": "Comando IC04-B §5", "descricao": d, "classe": "L",
                    "impeditiva_para_bloco": "não", "parametros_substitutos": sub, "tratamento": trat})
    for x in ler_csv(ent / SUB_IC04A / "07-base-claude.csv"):
        if x["id"].startswith("K"):
            out.append({"id": x["id"], "origem": "IC04-A base (K)", "descricao": x["parametro"],
                        "classe": "L", "impeditiva_para_bloco": "não",
                        "parametros_substitutos": SUBST_K.get(x["id"], ""),
                        "tratamento": "não imputar; faixa H separada só para sensibilidade"})
    for i in range(1, 10):
        out.append({"id": f"L0{i}", "origem": "IC04-A 09-lacunas-e-contradicoes.md",
                    "descricao": "ver documento de origem", "classe": "L",
                    "impeditiva_para_bloco": "não", "parametros_substitutos": "",
                    "tratamento": "preservada, regras da IC04-A respeitadas"})
    for i, d, sub, trat in IC03:
        out.append({"id": i, "origem": "IC03 v1.1 (decisão pendente do fundador)", "descricao": d,
                    "classe": "L", "impeditiva_para_bloco": "não", "parametros_substitutos": sub,
                    "tratamento": trat})
    for i, d, sub, trat in NOVAS:
        out.append({"id": i, "origem": "IC04-B Bloco 1", "descricao": d, "classe": "L",
                    "impeditiva_para_bloco": "não", "parametros_substitutos": sub, "tratamento": trat})
    return out


SUBST_K = {
    "K01": "R08", "K02": "R09 a R12", "K03": "R13, R14", "K04": "R17, T07",
    "K05": "C07 a C09", "K06": "M01, M02", "K07": "K-CAC1, K-CAC2, K-RET1",
    "K08": "O01, O02, O05, F09", "K09": "P07, P11, O03, O04", "K10": "X02, X03",
    "K11": "G04 a G10", "K12": "V01 (grade, não meta)", "K13": "W01, F10 a F12",
}
