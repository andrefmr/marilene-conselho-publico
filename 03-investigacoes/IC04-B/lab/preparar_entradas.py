"""Confere os pacotes oficiais contra 04-investigacoes/MANIFESTO.sha256 e extrai
cada um num subdiretório isolado de DESTINO (fora do repositório).

Uso (rodar com Python isolado):
    python3 -I lab/preparar_entradas.py DESTINO

Não altera os originais. Recusa caminhos absolutos, '..', links e dispositivos.
"""
import sys
import tarfile
import zipfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from comum import REPO, sha256  # noqa: E402

PACOTES = [
    ("04-investigacoes/IC03/originais/laboratorio-dimensionamento-ic03.tar.gz", "ic03orig"),
    ("04-investigacoes/IC03/originais/ic03-complementacao-v1.1.tar.gz", "ic03v11"),
    ("04-investigacoes/IC04/originais/Marilene-IC04-Etapa-A-SP-completo.zip", "ic04a"),
]
ANINHADO = ("ic04a/originais/marilene-sp-pesquisa-2026-12-11.zip", "ic04a-mercado")


def perigoso(nome: str) -> bool:
    n = nome.replace("\\", "/")
    return n.startswith("/") or ".." in n.split("/")


def extrair(origem: Path, destino: Path) -> int:
    destino.mkdir(parents=True, exist_ok=False)
    if origem.suffix == ".zip":
        with zipfile.ZipFile(origem) as z:
            nomes = z.namelist()
            if any(perigoso(n) for n in nomes):
                raise SystemExit(f"caminho perigoso em {origem}")
            z.extractall(destino)
            return len(nomes)
    with tarfile.open(origem) as t:
        ms = t.getmembers()
        if any(perigoso(m.name) or m.issym() or m.islnk() or m.isdev() for m in ms):
            raise SystemExit(f"membro perigoso em {origem}")
        t.extractall(destino, filter="data")
        return len(ms)


def manifesto() -> dict:
    esperado = {}
    for ln in (REPO / "04-investigacoes/MANIFESTO.sha256").read_text().splitlines():
        if ln.strip():
            h, caminho = ln.split(None, 1)
            esperado[caminho.strip()] = h
    return esperado


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    dest = Path(sys.argv[1]).resolve()
    if REPO in dest.parents or dest == REPO:
        raise SystemExit("DESTINO não pode ficar dentro do repositório.")
    esp = manifesto()
    for rel, sub in PACOTES:
        h = sha256(REPO / rel)
        ok = esp.get(rel) == h
        print(f"{'OK ' if ok else 'ERRO'} {h} {rel}")
        if not ok:
            raise SystemExit("hash divergente: interrompido")
        n = extrair(REPO / rel, dest / sub)
        print(f"     {n} entradas extraídas em {sub}/")
    n = extrair(dest / ANINHADO[0], dest / ANINHADO[1])
    print(f"     {n} entradas do zip de mercado aninhado em {ANINHADO[1]}/")


if __name__ == "__main__":
    main()
