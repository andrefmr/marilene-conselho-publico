"""Registro único v1.1 (Bloco 1.1): carga com detecção de IDs duplicados,
validação ampliada e acesso obrigatório (sem valores implícitos)."""
from __future__ import annotations

import csv
from decimal import Decimal
from pathlib import Path

from comum import CLASSES_VALIDAS, CONFIG, num

ARQUIVO = CONFIG / "parametros-v1.1.csv"
CAMPOS = ["id", "nome", "categoria", "unidade", "minimo", "base", "maximo", "classe", "tipo",
          "origem", "justificativa", "contexto", "limitacoes", "uso", "base_origem"]
TIPOS = {"dado_fonte", "derivado", "faixa_hipotetica", "lacuna_sem_valor", "regra"}
BASE_ORIGENS = {"publicado", "ponto_medio", "escolha_H", "derivado", "regra", "vazio"}


class RegistroInvalido(Exception):
    pass


def ler_linhas(caminho: Path = ARQUIVO) -> list[dict]:
    with open(caminho, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def carregar(caminho: Path = ARQUIVO, linhas: list[dict] | None = None) -> dict[str, dict]:
    linhas = ler_linhas(caminho) if linhas is None else linhas
    reg, dup = {}, []
    for ln in linhas:
        if ln["id"] in reg:
            dup.append(ln["id"])
        p = dict(ln)
        for k in ("minimo", "base", "maximo"):
            p[k + "_num"] = num(p.get(k, ""))
        reg[ln["id"]] = p
    if dup:
        raise RegistroInvalido(f"IDs duplicados: {sorted(set(dup))}")
    erros = validar(reg)
    if erros:
        raise RegistroInvalido("; ".join(erros))
    return reg


def validar(reg: dict[str, dict]) -> list[str]:
    erros = []
    for pid, p in reg.items():
        if any(c not in p for c in CAMPOS):
            erros.append(f"{pid}: campos ausentes")
            continue
        if p["classe"] not in CLASSES_VALIDAS:
            erros.append(f"{pid}: classe inválida")
        if p["tipo"] not in TIPOS:
            erros.append(f"{pid}: tipo inválido")
        if p["base_origem"] not in BASE_ORIGENS:
            erros.append(f"{pid}: base_origem inválida")
        for c in ("nome", "unidade", "origem", "justificativa", "limitacoes"):
            if not p[c].strip():
                erros.append(f"{pid}: {c} vazio")
        mn, b, mx = p["minimo_num"], p["base_num"], p["maximo_num"]
        if p["tipo"] == "lacuna_sem_valor" and any(v is not None for v in (mn, b, mx)):
            erros.append(f"{pid}: lacuna com valor (vazio ≠ zero)")
        if (p["tipo"] == "lacuna_sem_valor") != (p["classe"] == "L"):
            erros.append(f"{pid}: classe L se e só se lacuna sem valor")
        if p["tipo"] == "faixa_hipotetica":
            if p["classe"] != "H":
                erros.append(f"{pid}: faixa hipotética deve ser H")
            if None in (mn, b, mx):
                erros.append(f"{pid}: faixa hipotética incompleta")
        if mn is not None and mx is not None and mn > mx:
            erros.append(f"{pid}: mínimo > máximo")
        if b is not None and ((mn is not None and b < mn) or (mx is not None and b > mx)):
            erros.append(f"{pid}: base fora da faixa")
        if (b is None) != (p["base_origem"] == "vazio"):
            erros.append(f"{pid}: base_origem incoerente com a base")
        if p["base_origem"] == "publicado" and p["classe"] not in ("F", "D"):
            erros.append(f"{pid}: base publicada exige classe F ou D")
    return erros


def v(reg, pid: str, ponto: str = "base") -> Decimal:
    """Valor obrigatório. Lacuna ou valor ausente gera erro (nunca zero implícito)."""
    if pid not in reg:
        raise KeyError(f"{pid} não existe no registro")
    if "SUBSTITUÍDO" in reg[pid]["uso"]:
        raise KeyError(f"{pid} foi substituído na v1.1")
    x = reg[pid][ponto + "_num"]
    if x is None:
        raise KeyError(f"{pid} sem valor '{ponto}' (desconhecido, não zero)")
    return x
