"""Testes da complementação IC03-v1.1. Uso: python3 -I tests/test_v11.py <raiz>
Qualquer falha imprime 'FALHA' e termina com código de saída 1 (verificado pelo próprio teste)."""
import filecmp
import os
import subprocess
import sys
import tempfile

RAIZ = os.path.abspath(sys.argv[1])
SIMULAR_FALHA = "--simular-falha" in sys.argv
sys.path.insert(0, os.path.join(RAIZ, "lab"))
import dimlab as D  # noqa: E402
import metricas as MT  # noqa: E402

cfg = D.carregar_config(os.path.join(RAIZ, "config", "modelos-v1.1.json"))
M = {m["id"]: m for m in cfg["modelos"]}
falhas = 0


def ok(nome, cond, detalhe=""):
    global falhas
    print(("OK   " if cond else "FALHA"), nome, detalhe)
    falhas += 0 if cond else 1


def check(nome, obtido, esperado, tol=0.51):
    ok(nome, obtido is not None and abs(obtido - esperado) <= tol, f"obtido {obtido} esperado {esperado}")


def e(mid, cen, md="convencional", fq="avulsa"):
    return D.estimar(M[mid], cen, md, frequencia=fq, validar=True)


P03 = {"m": 65.0, "Q": 2, "B": 1, "L": 1}
P05 = {"m": 120.0, "Q": 3, "B": 2, "L": 1}
P07 = {"m": 200.0, "Q": 4, "B": 3, "L": 1}
# 1. status e versões
ok("versão da configuração", cfg["versao_config"] == "IC03-v1.1")
ok("6 candidatos + 1 controle", sorted(m["id"] for m in cfg["modelos"] if m["status"] == "candidato") ==
   ["CLA02-D", "CLA02-E", "GPT02-E", "INS02-D", "INS02-E", "INS02-F"] and M["HIST-V3"]["status"] == "controle")
# 2. âncoras dos textos originais
check("Instinct exemplo 120 m² E (texto: 337)", e("INS02-E", P05)["minutos"], 337)
check("Instinct exemplo 120 m² F (texto: 334)", e("INS02-F", P05)["minutos"], 334)
check("Claude E P07 base recorrente (matriz: 8,50h)", e("CLA02-E", P07, fq="recorrente")["minutos"], 510)
check("Claude E P07 avulsa = 510 × 1,2", e("CLA02-E", P07)["minutos"], 612)
check("GPT E P07 (8h10) igual em avulsa e recorrente", e("GPT02-E", P07)["minutos"], 490)
check("GPT E recorrente = avulsa (autor sem multiplicador)", e("GPT02-E", P07, fq="recorrente")["minutos"], 490)
check("Instinct D P03 (3h50)", e("INS02-D", P03)["minutos"], 230)
check("Instinct E sem área = D (regra m = R)", e("INS02-E", {"m": None, "Q": 2, "B": 1, "L": 1})["minutos"], 230)
check("V3 P03 = 370", e("HIST-V3", P03)["minutos"], 370)
check("GPT E pesada P06 por componentes (≈604,5)", e("GPT02-E", {"m": 150.0, "Q": 3, "B": 3, "L": 1}, "pesada")["minutos"], 604.5)
ok("Instinct pesada indefinida (AUSENTE, não zero)", e("INS02-E", P03, "pesada")["minutos"] is None)
# 3. premissas de ambientes
r = e("CLA02-D", {"m": 180.0, "Q": 3, "B": 3, "L": 1, "salas": 2}, fq="recorrente")
check("Claude D casa 2 salas: constante do autor", r["minutos"], 355)
ok("Claude D casa 2 salas: sinalizada fora da premissa", any(f.startswith("fora_da_premissa") for f in r["flags"]))
r = e("INS02-D", {"m": 22.0, "Q": 0, "B": 1, "L": 0, "areas_servico": 0})
check("Instinct D kitnet sem área de serviço: 15+35+50+40 = 140 (retira os 20)", r["minutos"], 140)
# 4. validação de entradas
for nome, cen in (("m negativa", {"m": -1.0, "Q": 1, "B": 1, "L": 0}), ("Q fracionário", {"m": 50.0, "Q": 1.5, "B": 1, "L": 0}),
                  ("B texto", {"m": 50.0, "Q": 1, "B": "1", "L": 0}), ("L None", {"m": 50.0, "Q": 1, "B": 1, "L": None})):
    ok(f"entrada inválida recusada: {nome}", all(e(mid, cen)["status"] == "entrada_invalida" for mid in M if M[mid]["status"] != "arquivado"))
# 5. monotonicidade e continuidade dos candidatos e do controle
viol = 0
for mid in [m for m in M if M[m]["status"] != "arquivado"]:
    for m in range(20, 301, 10):
        for Q in range(0, 6):
            for B in range(1, 5):
                for L in range(0, 3):
                    c = {"m": float(m), "Q": Q, "B": B, "L": L}
                    t0 = e(mid, c)["minutos"]
                    for k, d in (("Q", 1), ("B", 1), ("L", 1), ("m", 10.0)):
                        c2 = dict(c)
                        c2[k] += d
                        t1 = e(mid, c2)["minutos"]
                        if None not in (t0, t1) and t1 < t0 - 1e-9:
                            viol += 1
ok("monotonicidade em Q, B, L e m (7 modelos)", viol == 0, f"violações {viol}")
a = e("INS02-F", {"m": 115.0 - 1e-6, "Q": 3, "B": 2, "L": 0})["minutos"]
b = e("INS02-F", {"m": 115.0 + 1e-6, "Q": 3, "B": 2, "L": 0})["minutos"]
ok("Instinct F contínuo no limiar (d = 30)", abs(a - b) < 1e-3)
# 6. reprodutibilidade
with tempfile.TemporaryDirectory() as t:
    for k in ("a", "b"):
        subprocess.run([sys.executable, "-I", os.path.join(RAIZ, "lab", "complementar.py"), RAIZ, os.path.join(t, k)],
                       check=True, capture_output=True)
    nomes = []
    for raiz, _, fs in os.walk(os.path.join(t, "a")):
        nomes += [os.path.relpath(os.path.join(raiz, f), os.path.join(t, "a")) for f in fs]
    nomes.sort()
    ok("v1.1 reprodutível byte a byte", all(filecmp.cmp(os.path.join(t, "a", n), os.path.join(t, "b", n), shallow=False) for n in nomes),
       f"{len(nomes)} arquivos")
    ok("v1.1 publicada = nova execução",
       all(filecmp.cmp(os.path.join(t, "a", n), os.path.join(RAIZ, "resultados-v1.1", n), shallow=False) for n in nomes))
    subprocess.run([sys.executable, "-I", os.path.join(RAIZ, "lab", "executar.py"), RAIZ, os.path.join(t, "v10")],
                   check=True, capture_output=True)
    n10 = sorted(os.listdir(os.path.join(t, "v10")))
    ok("v1.0 preservada: resultados originais reproduzidos byte a byte",
       all(filecmp.cmp(os.path.join(t, "v10", n), os.path.join(RAIZ, "resultados", n), shallow=False) for n in n10), f"{len(n10)} arquivos")
# 7. métricas (dados FICTÍCIOS de teste de software)
fict = [{"estimado_X_min": "240", "trabalho_efetivo_min": "260", "escopo_concluido": "sim"},
        {"estimado_X_min": "300", "trabalho_efetivo_min": "280", "escopo_concluido": "sim"},
        {"estimado_X_min": "500", "trabalho_efetivo_min": "470", "escopo_concluido": "nao"},
        {"estimado_X_min": "200", "trabalho_efetivo_min": "", "escopo_concluido": "sim"}]
r = MT.calcular(fict, ["X"])[0]
check("métrica: erro só com escopo completo (fictício)", r["erro_absoluto_medio_min"], 20)
check("métrica: registro insuficiente separado (fictício)", r["n_registros_insuficientes"], 1, 0)
check("métrica: % escopo não concluído só entre registros suficientes", r["pct_escopo_nao_concluido"], 33.3, 0.1)
# 8. após os pareceres do Conselho: métricas revisadas (dados FICTÍCIOS)
fict2 = [{"estimado_X_min": "240", "trabalho_efetivo_min": "260", "escopo_concluido": "sim", "extensao_min": "",
          "faixa_inf_X_min": "200", "faixa_sup_X_min": ""},
         {"estimado_X_min": "300", "trabalho_efetivo_min": "280", "escopo_concluido": "sim", "extensao_min": "0"},
         {"estimado_X_min": "470", "trabalho_efetivo_min": "500", "escopo_concluido": "nao", "extensao_min": "20"},
         {"estimado_X_min": "", "trabalho_efetivo_min": "300", "escopo_concluido": "sim"}]
r = MT.calcular(fict2, ["X"])[0]
check("métrica: extensão em branco não vale zero (denominador = informados)", r["pct_com_extensao"], 50.0, 0.01)
ok("métrica: cobertura exige limite inferior e superior", r["cobertura_faixa_pct"] == "AUSENTE" and r["n_com_faixa_completa"] == 0)
check("métrica: incompleto com real ≥ estimado conta como subestimação certa", r["n_incompletos_com_subestimacao_certa"], 1, 0)
check("métrica: subdimensionamento na fronteira 8h separado", r["subdimensionamento_8h"], 1, 0)
check("métrica: disponibilidade do modelo (3 de 4 calculáveis)", r["pct_estimativa_calculavel"], 75.0, 0.01)
ok("métrica: P90 do erro absoluto presente", r["erro_absoluto_p90_min"] == 20.0)
# 9. domínio e fronteiras de corte (pareceres)
ok("estúdio no Instinct sinalizado (R com 1 quarto, convenção do laboratório)",
   "estudio:R_com_1_quarto_convencao_lab" in e("INS02-E", {"m": 22.0, "Q": 0, "B": 1, "L": 0})["flags"])
ok("1 quarto não recebe sinal de estúdio", not any(f.startswith("estudio") for f in e("INS02-E", {"m": 40.0, "Q": 1, "B": 1, "L": 0})["flags"]))
ok("sem banheiro: calcula com aviso (não recusa)",
   all(e(mid, {"m": 40.0, "Q": 1, "B": 0, "L": 1})["minutos"] is not None and
       any("nenhum banheiro" in f for f in e(mid, {"m": 40.0, "Q": 1, "B": 0, "L": 1})["flags"])
       for mid in M if M[mid]["status"] != "arquivado"))
r5 = e("INS02-E", {"m": 260.0, "Q": 5, "B": 3, "L": 1})
ok("5 quartos: aviso de fora das matrizes", r5["minutos"] is not None and any("5+ quartos" in f for f in r5["flags"]))
check("cenário sem campos de ambiente = premissa 1/1/1", e("CLA02-D", {"m": 60.0, "Q": 2, "B": 1, "L": 0}, fq="recorrente")["minutos"], 220)
check("bloco30 exatamente em 480", D.bloco30(480.0), 480, 0)
check("bloco30 com resíduo numérico (480 + 1e-12) não sobe de bloco", D.bloco30(480.0 + 1e-12), 480, 0)
check("bloco30 logo acima (480,01) sobe", D.bloco30(480.01), 510, 0)
check("hora inteira 490 → 540 (difere do bloco de 30)", D.hora_inteira(490.0), 540, 0)
a = e("INS02-F", {"m": 115.0, "Q": 3, "B": 2, "L": 0})["minutos"]
b = e("INS02-F", {"m": 115.0 + 1e-9, "Q": 3, "B": 2, "L": 0})["minutos"]
ok("Instinct F: d = 30 exato e 30 + ε dão o mesmo valor", abs(a - b) < 1e-6)
a = e("INS02-E", {"m": 120.0 - 50.0 - 1e-9, "Q": 4, "B": 1, "L": 0})["minutos"]
ok("Instinct E: teto −60 calcula sem erro", a is not None)
if SIMULAR_FALHA:
    check("falha simulada de propósito", 1.0, 2.0, 0)
else:
    p = subprocess.run([sys.executable, "-I", os.path.abspath(__file__), RAIZ, "--simular-falha"], capture_output=True, text=True)
    ok("uma falha é sinalizada com 'FALHA' e código de saída 1", p.returncode == 1 and "FALHA falha simulada" in p.stdout)
print("FALHAS:", falhas)
sys.exit(1 if falhas else 0)
