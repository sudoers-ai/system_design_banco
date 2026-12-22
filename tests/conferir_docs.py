# -*- coding: utf-8 -*-
"""
Os textos e o repositório dizem a mesma coisa? (quem mantém; sem rede, sem Docker)

    python3 tests/conferir_docs.py

  1. todo link relativo e todo `make <alvo>` citado existem;
  2. todo `e=N` é uma etapa e todo `c=<id>` é um chamado;
  3. o README mostra cada etapa (roteiro e prova) e cada etapa tem o seu "Sua vez";
  4. cada chamado tem pedido, três dicas, modelo e conferência;
  5. a imagem da Liga está fixada na família de liga.versao (nada de "latest");
  6. nenhuma solução ou gabarito de chamado está no repositório.
"""
import os
import re
import subprocess
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "verificacoes"))
from comum import arquivos, ler, sem_codigo  # noqa: E402
import motor_cenarios  # noqa: E402
import trilha  # noqa: E402

erros = []


def existe(rel):
    return os.path.exists(os.path.join(RAIZ, rel))


alvos = set(re.findall(r"^([a-zA-Z0-9_-]+):", ler("Makefile"), re.M))
n_links = n_comandos = 0
for md in arquivos(".md"):
    texto = ler(md)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo(texto)):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        n_links += 1
        destino = os.path.normpath(os.path.join(os.path.dirname(md), unquote(alvo.split("#")[0])))
        if not existe(destino):
            erros.append("%s: link quebrado -> %s" % (md, alvo))
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("git", "the", "sure", "is", "target"):
            continue  # a palavra "make" numa lista de programas
        n_comandos += 1
        if alvo not in alvos:
            erros.append("%s: make %s não existe" % (md, alvo))
        for e in re.findall(r"\be=(\d+)", resto):
            if int(e) not in trilha.ETAPAS:
                erros.append("%s: etapa que não existe -> e=%s" % (md, e))
        for c in re.findall(r"\bc=([a-z0-9]+)", resto):
            if c != "0" and c not in motor_cenarios.ORDEM:
                erros.append("%s: chamado que não existe -> c=%s" % (md, c))

readme = ler("README.md")
for n, (_, titulo, pasta, _) in trilha.ETAPAS.items():
    roteiro = "trilha/%s/README.md" % pasta
    if not existe(roteiro):
        erros.append("falta o roteiro %s" % roteiro)
        continue
    if "## ✍️ Sua vez" not in ler(roteiro) or "make conferir e=%d" % n not in ler(roteiro):
        erros.append("%s: faltam o \"Sua vez\" ou a prova" % roteiro)
    if roteiro not in readme or "make conferir e=%d`" % n not in readme:
        erros.append("README.md: falta a etapa %d (roteiro e prova)" % n)

for c in motor_cenarios.ORDEM:
    base = "cenarios/%s/" % c
    faltam = [n for n in ("chamado.md", "dica1.md", "dica2.md", "dica3.md", "cenario.py") if not existe(base + n)]
    if not (existe(base + "modelo.py") or existe(base + "modelo.drawio")):
        faltam.append("modelo")
    if faltam:
        erros.append("%s: faltam %s" % (base, ", ".join(faltam)))
    if "%s/chamado.md" % c not in ler("cenarios/README.md"):
        erros.append("cenarios/README.md: falta o chamado %s" % c)

familia = re.search(r"^FAMILIA=(\S+)", ler("liga.versao"), re.M)
compose = ler("docker-compose.yml")
if not familia or "${FAMILIA:-%s}" % familia.group(1) not in compose:
    erros.append("docker-compose.yml: a imagem precisa seguir a FAMILIA de liga.versao")
if ":latest" in compose:
    erros.append("docker-compose.yml: nada de latest")

git = subprocess.run(["git", "ls-files"], cwd=RAIZ, capture_output=True, text=True)
for rel in git.stdout.splitlines():
    if rel.startswith("solucoes/") or re.search(r"\.(errada|aceita)\d*\.", rel):
        erros.append("solução no repositório público: %s" % rel)

for e in erros:
    print("  reprovado %s" % e)
if erros:
    sys.exit(1)
print("  aprovado  %d links, %d comandos make, %d etapas e %d chamados conferidos"
      % (n_links, n_comandos, len(trilha.ETAPAS), len(motor_cenarios.ORDEM)))
