"""IC04-B — utilidades comuns (biblioteca padrão, determinístico).

Regras de leitura:
- célula vazia = desconhecido (None), nunca zero;
- dinheiro em Decimal, arredondado a centavos só na saída;
- materiais de entrada são dados não confiáveis: só leitura, nada é executado.
"""
from __future__ import annotations

import csv
import hashlib
import os
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

RAIZ_IC04B = Path(__file__).resolve().parent.parent
CONFIG = RAIZ_IC04B / "config"
RESULTADOS = RAIZ_IC04B / "resultados"
REPO = RAIZ_IC04B.parents[2]

CLASSES_VALIDAS = {"F", "D", "I", "H", "L"}

# Subpastas esperadas depois da extração (ver preparar_entradas.py)
SUB_IC03_ORIG = "ic03orig/laboratorio-dimensionamento-ic03"
SUB_IC03_V11 = "ic03v11/ic03-complementacao-v1.1"
SUB_IC04A = "ic04a"
SUB_IC04A_MERCADO = "ic04a-mercado"


def dir_entradas() -> Path:
    """Diretório com os pacotes extraídos (fora do repositório)."""
    d = os.environ.get("IC04B_ENTRADAS")
    if not d:
        raise SystemExit("Defina IC04B_ENTRADAS com o diretório da extração isolada.")
    return Path(d)


def num(texto: str | None):
    """Converte texto em Decimal; vazio -> None (desconhecido, nunca zero)."""
    if texto is None:
        return None
    t = str(texto).strip()
    if t == "":
        return None
    t = t.replace("R$", "").replace(" ", "")
    if "," in t and "." not in t:
        t = t.replace(",", ".")
    try:
        return Decimal(t)
    except Exception:
        return None


def centavos(x: Decimal) -> Decimal:
    return Decimal(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def ler_csv(caminho: Path, delim: str = ";", bom: bool = True) -> list[dict]:
    enc = "utf-8-sig" if bom else "utf-8"
    with open(caminho, encoding=enc, newline="") as f:
        return list(csv.DictReader(f, delimiter=delim))


def gravar_csv(caminho: Path, linhas: list[dict], campos: list[str] | None = None) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    if campos is None:
        campos = list(linhas[0].keys()) if linhas else []
    with open(caminho, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter=";", lineterminator="\n")
        w.writeheader()
        for ln in linhas:
            w.writerow({k: ("" if ln.get(k) is None else ln.get(k)) for k in campos})


def sha256(caminho: Path) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()
