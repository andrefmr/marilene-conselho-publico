"""Testes do laboratório. Uso: python3 -I tests/test_lab.py <raiz>
1) valores-âncora das fórmulas; 2) reprodutibilidade byte a byte; 3) métricas com dados FICTÍCIOS de teste de software
(não são observações reais e não sustentam nenhuma conclusão)."""
import filecmp
import os
import subprocess
import sys
import tempfile

RAIZ = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(RAIZ, "lab"))
import dimlab as D  # noqa: E402
import metricas as MT  # noqa: E402

cfg = D.carregar_config(os.path.join(RAIZ, "config", "modelos-v1.json"))
M = {m["id"]: m for m in cfg["modelos"]}
falhas = 0


def check(nome, obtido, esperado, tol=0.51):
    global falhas
    ok = obtido is not None and abs(obtido - esperado) <= tol
    print(("OK   " if ok else "FALHA"), nome, obtido, "esperado", esperado)
    falhas += 0 if ok else 1


P03 = {"m": 65.0, "Q": 2, "B": 1, "L": 1}
P07 = {"m": 200.0, "Q": 4, "B": 3, "L": 1}
check("V3 P03", D.estimar(M["HIST-V3"], P03)["minutos"], 370)
check("V0 P07", D.estimar(M["HIST-V0"], P07)["minutos"], 855)
check("CLA02-E P07", D.estimar(M["CLA02-E"], P07)["minutos"], 510)
check("GPT02-E P07", D.estimar(M["GPT02-E"], P07)["minutos"], 490)
check("GEM02-F P03", D.estimar(M["GEM02-F"], P03)["minutos"], 262)
check("PPX02-F P07", D.estimar(M["PPX02-F"], P07)["minutos"], 450.3)
check("INS02-E P07", D.estimar(M["INS02-E"], P07)["minutos"], 474)
check("INS02-F P07", D.estimar(M["INS02-F"], P07)["minutos"], 435)
check("bloco30 de 481", D.bloco30(481), 510)
check("piso 3h", D.bloco30(100), 180)
assert D.estimar(M["GPT02-C"], P03, "pesada")["minutos"] is None, "modalidade indefinida deve ser None"

with tempfile.TemporaryDirectory() as t:
    for k in ("a", "b"):
        subprocess.run([sys.executable, "-I", os.path.join(RAIZ, "lab", "executar.py"), RAIZ, os.path.join(t, k)],
                       check=True, capture_output=True)
    nomes = sorted(os.listdir(os.path.join(t, "a")))
    iguais = all(filecmp.cmp(os.path.join(t, "a", n), os.path.join(t, "b", n), shallow=False) for n in nomes)
    print(("OK   " if iguais else "FALHA"), "reprodutibilidade de", len(nomes), "arquivos")
    falhas += 0 if iguais else 1
    pub = all(filecmp.cmp(os.path.join(t, "a", n), os.path.join(RAIZ, "resultados", n), shallow=False) for n in nomes)
    print(("OK   " if pub else "FALHA"), "resultados publicados = nova execução")
    falhas += 0 if pub else 1

# métricas com 3 linhas FICTÍCIAS (teste de software)
fict = [{"estimado_X_min": "240", "trabalho_efetivo_min": "260", "escopo_concluido": "sim", "faixa_inf_X_min": "210", "faixa_sup_X_min": "270"},
        {"estimado_X_min": "300", "trabalho_efetivo_min": "280", "escopo_concluido": "sim", "faixa_inf_X_min": "270", "faixa_sup_X_min": "330"},
        {"estimado_X_min": "500", "trabalho_efetivo_min": "470", "escopo_concluido": "nao", "extensao_min": "30"}]
r = MT.calcular(fict, ["X"])[0]
check("métrica erro abs médio (fictício)", r["erro_absoluto_medio_min"], 20)
check("métrica viés (fictício)", r["vies_medio_min(+superestima)"], 0)
check("métrica cobertura (fictício)", r["cobertura_faixa_pct"], 100)
print("FALHAS:", falhas)
sys.exit(1 if falhas else 0)
