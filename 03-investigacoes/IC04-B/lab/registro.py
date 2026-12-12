"""Registro único de parâmetros da IC04-B: carga e validação."""
from __future__ import annotations

from decimal import Decimal

from comum import CLASSES_VALIDAS, CONFIG, ler_csv, num

CAMPOS = ["id", "nome", "categoria", "unidade", "minimo", "base", "maximo", "classe",
          "tipo", "origem", "justificativa", "contexto", "limitacoes", "uso"]
TIPOS = {"dado_fonte", "derivado", "faixa_hipotetica", "lacuna_sem_valor", "regra"}


def carregar() -> dict[str, dict]:
    linhas = ler_csv(CONFIG / "parametros.csv", bom=False)
    reg = {}
    for ln in linhas:
        p = dict(ln)
        for k in ("minimo", "base", "maximo"):
            p[k + "_num"] = num(p[k])
        reg[p["id"]] = p
    return reg


def validar(reg: dict[str, dict]) -> list[str]:
    """Retorna a lista de problemas (vazia = registro consistente)."""
    erros = []
    for pid, p in reg.items():
        faltam = [c for c in CAMPOS if c not in p]
        if faltam:
            erros.append(f"{pid}: campos ausentes {faltam}")
            continue
        if p["classe"] not in CLASSES_VALIDAS:
            erros.append(f"{pid}: classe inválida {p['classe']}")
        if p["tipo"] not in TIPOS:
            erros.append(f"{pid}: tipo inválido {p['tipo']}")
        for c in ("nome", "unidade", "origem", "justificativa", "limitacoes"):
            if not p[c].strip():
                erros.append(f"{pid}: campo obrigatório vazio: {c}")
        mn, b, mx = p["minimo_num"], p["base_num"], p["maximo_num"]
        vals = [v for v in (mn, b, mx) if v is not None]
        if p["tipo"] == "lacuna_sem_valor":
            if vals:
                erros.append(f"{pid}: lacuna não pode ter valor (vazio ≠ zero)")
            if p["classe"] != "L":
                erros.append(f"{pid}: lacuna sem valor deve ser classe L")
        if p["tipo"] == "faixa_hipotetica":
            if p["classe"] != "H":
                erros.append(f"{pid}: faixa hipotética deve ser classe H")
            if None in (mn, b, mx):
                erros.append(f"{pid}: faixa hipotética precisa de mínimo, base e máximo")
        if mn is not None and mx is not None and mn > mx:
            erros.append(f"{pid}: mínimo > máximo")
        if b is not None and mn is not None and b < mn:
            erros.append(f"{pid}: base < mínimo")
        if b is not None and mx is not None and b > mx:
            erros.append(f"{pid}: base > máximo")
        if p["classe"] == "L" and p["tipo"] != "lacuna_sem_valor":
            erros.append(f"{pid}: classe L só para lacuna sem valor")
    return erros


def valor(reg, pid: str, ponto: str = "base") -> Decimal:
    v = reg[pid][ponto + "_num"]
    if v is None:
        raise KeyError(f"{pid} não tem valor '{ponto}' (desconhecido, não zero)")
    return v
