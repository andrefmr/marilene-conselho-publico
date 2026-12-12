# IC04-B · Pacote final (entregável 18): conteúdo e verificação

- **Arquivo:** `IC04-B-pacote-final.tar.gz` (350.439 bytes)
- **SHA-256:** `c7675958e1b24a6c9a4ba666002931dfb9efda3c6f3aeafd1fc04bbe36020a7f` (também em `IC04-B-pacote-final.tar.gz.sha256`)
- **Origem:** commit `fd320ce` da branch `claude/ic04b-laboratorio`, pasta `04-investigacoes/IC04/IC04-B/` (arquivos versionados, sem a pasta `pacote/`), mais `entradas/MANIFESTO-ENTRADAS.sha256` (cópia de `04-investigacoes/MANIFESTO.sha256`).
- **Manifesto interno:** `IC04-B-pacote-final/MANIFESTO.sha256`, 129 arquivos, gerado com `find . -type f ! -path ./MANIFESTO.sha256 | sort | xargs -d '\n' sha256sum`.
- **Tar determinístico:** ordem por nome, data fixa 2026-12-12, dono 0, `gzip -n`.

## Conteúdo

Comando, autorizações, pareceres e passagens (`00-*.md`), `CONTINUIDADE.md`, `LEIA-ME.md`, `config/` (registros de parâmetros v1 a v4, reclassificações, manifestos de resultados), `docs/` (00 a 15), `evidencias/`, `lab/` (código), `resultados/` (todos os CSVs e saídas de testes), `testes/`.

**Não incluído:** os três pacotes originais de entrada (IC03, IC03 v1.1 e IC04-A, cerca de 16 MB), que continuam preservados e intactos em `04-investigacoes/IC03/originais/` e `04-investigacoes/IC04/originais/` na mesma branch, com hashes em `entradas/MANIFESTO-ENTRADAS.sha256`. Assim o pacote não duplica binários no repositório. Incluí-los é decisão do fundador [P].

## Como verificar

```bash
sha256sum -c IC04-B-pacote-final.tar.gz.sha256
mkdir /caminho/novo && tar -xzf IC04-B-pacote-final.tar.gz -C /caminho/novo
cd /caminho/novo/IC04-B-pacote-final && sha256sum -c MANIFESTO.sha256        # esperado: 129 OK
(cd resultados && sha256sum -c ../config/MANIFESTO-RESULTADOS-v4.sha256)    # esperado: 55 OK
```

## Verificação feita nesta sessão (12/12/2026)

- Extração em diretório novo do scratchpad: **129 de 129** arquivos conferem com o `MANIFESTO.sha256` interno.
- Resultados do pacote: **55 de 55** CSVs conferem com `config/MANIFESTO-RESULTADOS-v4.sha256`.
- Testes executados dentro do pacote extraído, com os materiais extraídos (`IC04B_ENTRADAS`): **177 de 178**. O único erro é esperado: `test_bloco1.TestInventario.test_originais_conferem_manifesto` lê os pacotes originais pelo caminho do repositório, que não fazem parte do pacote. No repositório, a suíte completa dá **178 de 178, 0 pulados**.
