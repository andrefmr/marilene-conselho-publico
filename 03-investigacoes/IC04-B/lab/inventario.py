"""Inventário dos materiais de entrada, com as classes originais preservadas."""
from __future__ import annotations

import collections
import re
from pathlib import Path

from comum import (SUB_IC03_ORIG, SUB_IC03_V11, SUB_IC04A, SUB_IC04A_MERCADO,
                   ler_csv, sha256)
from registro import carregar

PADRAO_URL_SENSIVEL = re.compile(
    r"(X-Amz-|Signature=|signature=|token=|access_token|sig=|Expires=|key=)", re.I)
EXT_IMAGEM = {".png", ".jpg", ".jpeg", ".gif", ".webp"}


def redigir_url(texto: str) -> str:
    partes = []
    for u in texto.split(" | "):
        partes.append("[URL-REDIGIDA]" if PADRAO_URL_SENSIVEL.search(u) else u)
    return " | ".join(partes)


def _manifesto(p: Path) -> dict:
    d = {}
    if p.exists():
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                h, nome = ln.split(None, 1)
                d[nome.strip().lstrip("*").removeprefix("./")] = h
    return d


def inventario_arquivos(ent: Path) -> list[dict]:
    pacotes = [("IC03-original", SUB_IC03_ORIG, "MANIFESTO.sha256"),
               ("IC03-v1.1", SUB_IC03_V11, "MANIFESTO.sha256"),
               ("IC04-A", SUB_IC04A, "SHA256SUMS.txt"),
               ("IC04-A-mercado-aninhado", SUB_IC04A_MERCADO, "SHA256SUMS.txt")]
    out = []
    for nome, sub, man in pacotes:
        raiz = ent / sub
        m = _manifesto(raiz / man)
        for f in sorted(x for x in raiz.rglob("*") if x.is_file()):
            rel = f.relative_to(raiz).as_posix()
            h = sha256(f)
            if rel == man:
                cob = "manifesto"
            elif rel in m:
                cob = "confere" if m[rel] == h else "DIVERGE"
            else:
                cob = "fora_do_manifesto"
            out.append({"pacote": nome, "arquivo": rel, "bytes": f.stat().st_size,
                        "sha256": h, "manifesto_interno": cob,
                        "imagem_nao_inspecionada": "sim" if f.suffix.lower() in EXT_IMAGEM else ""})
    return out


def mapa_uso_ic04b() -> dict[str, list[str]]:
    """IDs da IC04-A citados no campo 'origem' do registro da IC04-B."""
    reg = carregar()
    uso = collections.defaultdict(list)
    for pid, p in reg.items():
        for tok in re.findall(r"\b([ACDEKM][A-Z]?\d{2,3}[a-z]?)\b", p["origem"]):
            uso[tok].append(pid)
    return uso


def inventario_base_ic04a(ent: Path) -> list[dict]:
    linhas = ler_csv(ent / SUB_IC04A / "07-base-claude.csv")
    uso = mapa_uso_ic04b()
    out = []
    for x in linhas:
        i = x["id"]
        refs = sorted(set(uso.get(i, []) + uso.get(re.sub(r"[a-z]$", "", i), [])))
        out.append({
            "id_ic04a": i, "familia": i[0], "categoria": x["categoria"],
            "parametro": x["parametro"], "classe_original": x["classe"],
            "valor_min": x["valor_min"], "valor_max": x["valor_max"],
            "unidade": x["unidade"], "data_referencia": x["data_referencia"],
            "uso_ic04a": x["uso"], "condicoes_e_limites": x["condicoes_e_limites"],
            "parametros_ic04b": ",".join(refs),
            # URLs não são copiadas: alguns anúncios individuais podem identificar pessoas.
            # A fonte fica rastreável pelo id no pacote original (07-base-claude.csv).
            "fonte_no_pacote_original": "sim" if x["fonte"].strip() else "",
            "fonte_parece_assinada": "sim" if PADRAO_URL_SENSIVEL.search(x["fonte"]) else "",
        })
    return out


def inventario_premissas_ic03(ent: Path) -> list[dict]:
    p = ent / SUB_IC03_V11 / "resultados-v1.1/ic04/premissas_e_dependencias.csv"
    return [dict(x, classe_ic04b=("L" if x["id"] == "P-15" else
                                  "regra" if x["id"] in ("P-11", "P-16") else "H"))
            for x in ler_csv(p, delim=",", bom=False)]


def resumo(base: list[dict]) -> list[dict]:
    c = collections.Counter((x["familia"], x["classe_original"]) for x in base)
    return [{"familia": f, "classe_original": k, "linhas": n} for (f, k), n in sorted(c.items())]
