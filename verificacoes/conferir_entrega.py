# -*- coding: utf-8 -*-
"""Confere a ESTRUTURA da pasta de entregas de uma equipe.

    python3 verificacoes/conferir_entrega.py entregas/equipe-1 --lab 1   (ou 2, ou banca)
    make conferir nome=equipe-1 lab=1

O que confere: arquivos obrigatórios, campos "(preencha)" que sobraram,
diagramas .drawio que abrem, exportações ao lado de cada diagrama, número
mínimo de ADRs e as seções de cada ADR.

O que NÃO confere: a qualidade do domínio, dos diagramas ou das decisões.
Isso é papel do instrutor, com a rubrica da banca.

Saída: 0 sem ❌, 1 com algum ❌ (avisos ⚠️ não reprovam).
"""
import argparse
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import (DIAGRAMAS_OPCIONAIS, MARCA, MINIMO_ADRS, RAIZ, TEMPLATES,  # noqa: E402
                   Relatorio, abrir_drawio, exportacao_de, ler)

SECOES_ADR = ["Contexto", "Alternativas consideradas", "Decisão", "Consequências"]
ENTREGAS = {"1": ["1"], "2": ["2"], "banca": ["1", "2", "banca"]}


def igual_ao_template(caminho, template):
    try:
        return ler(caminho) == ler(template)
    except OSError:
        return False


def conferir_md(r, pasta, destino):
    texto = ler(os.path.join(pasta, destino))
    n = texto.count(MARCA)
    if n:
        r.aviso("%s: %d campo(s) \"%s\"" % (destino, n, MARCA))
    else:
        r.bom("%s preenchido" % destino)


def conferir_drawio(r, pasta, destino, template, opcional=False):
    caminho = os.path.join(pasta, destino)
    if opcional and igual_ao_template(caminho, os.path.join(RAIZ, template)):
        r.bom("%s: opcional, não usado" % destino)
        return
    try:
        paginas = abrir_drawio(caminho)
    except ValueError as erro:
        r.erro("%s não abre no draw.io: %s" % (destino, erro))
        return
    elementos = sum(n for _, n, _ in paginas)
    r.bom("%s abre (%d página(s), %d elementos)" % (destino, len(paginas), elementos))
    restantes = sum(1 for _, _, textos in paginas for t in textos if MARCA in t)
    if restantes:
        r.aviso("%s: %d elemento(s) ainda com \"%s\"" % (destino, restantes, MARCA))
    exp = exportacao_de(caminho)
    if not exp:
        r.aviso("%s sem exportação (.png, .svg ou .pdf) ao lado" % destino)
    elif os.path.getmtime(exp) + 1 < os.path.getmtime(caminho):
        r.aviso("%s mudou depois da exportação %s: exporte de novo" % (destino, os.path.basename(exp)))
    else:
        r.bom("%s exportado (%s)" % (destino, os.path.basename(exp)))


def conferir_quadro(r, pasta):
    """Event Storming: vale o .drawio OU a exportação de um quadro do Miro."""
    destino, template = "lab1/event_storming.drawio", "templates/diagramas/event_storming.drawio"
    caminho = os.path.join(pasta, destino)
    exp = exportacao_de(caminho)
    if os.path.exists(caminho) and not igual_ao_template(caminho, os.path.join(RAIZ, template)):
        conferir_drawio(r, pasta, destino, template)
    elif exp:
        r.bom("quadro de Event Storming exportado (%s); o .drawio não foi usado (Miro?)" % os.path.basename(exp))
        readme = os.path.join(pasta, "README.md")
        if os.path.exists(readme) and not re.search(r"https?://", ler(readme)):
            r.aviso("README.md sem o link do quadro (se ele está no Miro, cole o link)")
    else:
        r.erro("quadro de Event Storming não encontrado: edite lab1/event_storming.drawio "
               "ou exporte o quadro do Miro para lab1/event_storming.png (ou .pdf)")


def conferir_adrs(r, pasta, minimo):
    adrs = sorted(glob.glob(os.path.join(pasta, "adr", "*.md")))
    if len(adrs) < minimo:
        r.erro("adr/: %d ADR(s); o mínimo desta entrega é %d" % (len(adrs), minimo))
    else:
        r.bom("adr/: %d ADR(s) (mínimo %d)" % (len(adrs), minimo))
    for caminho in adrs:
        nome = os.path.basename(caminho)
        texto = ler(caminho)
        if not re.fullmatch(r"ADR-\d{3}-[a-z0-9-]+\.md", nome):
            r.aviso("adr/%s: use o padrão ADR-NNN-titulo-curto.md" % nome)
        faltam = [s for s in SECOES_ADR if not re.search(r"^##\s+%s\b" % re.escape(s), texto, re.M)]
        if faltam:
            r.aviso("adr/%s: faltam as seções %s" % (nome, ", ".join(faltam)))
        n = texto.count(MARCA)
        if n:
            r.aviso("adr/%s: %d campo(s) \"%s\"" % (nome, n, MARCA))
        elif not faltam:
            r.bom("adr/%s com todas as seções preenchidas" % nome)


def main():
    p = argparse.ArgumentParser(description="Confere a estrutura da entrega de uma equipe.")
    p.add_argument("pasta", help="a pasta da equipe, ex.: entregas/equipe-1")
    p.add_argument("--lab", choices=["1", "2", "banca"], default="banca")
    args = p.parse_args()
    pasta = os.path.abspath(args.pasta)
    nome = os.path.relpath(pasta, RAIZ) if pasta.startswith(RAIZ) else pasta
    print("\nConferindo %s (lab %s)" % (nome, args.lab))
    if not os.path.isdir(pasta):
        print("\n  ❌ a pasta não existe. Crie com: make equipe nome=%s\n" % os.path.basename(pasta))
        return 1
    r = Relatorio()
    for entrega in ENTREGAS[args.lab]:
        r.titulo({"1": "Lab 1", "2": "Lab 2", "banca": "Banca"}[entrega])
        for template, destino, quando in TEMPLATES:
            if quando != entrega or destino.startswith("adr/"):
                continue
            caminho = os.path.join(pasta, destino)
            if destino == "lab1/event_storming.drawio":
                conferir_quadro(r, pasta)
            elif not os.path.exists(caminho):
                if destino in DIAGRAMAS_OPCIONAIS:
                    continue
                r.erro("%s não existe (make equipe nome=%s repõe o template)" % (destino, os.path.basename(pasta)))
            elif destino.endswith(".drawio"):
                conferir_drawio(r, pasta, destino, template, destino in DIAGRAMAS_OPCIONAIS)
            else:
                conferir_md(r, pasta, destino)
    r.titulo("ADRs")
    conferir_adrs(r, pasta, MINIMO_ADRS[args.lab])
    print("\n%d ✅  %d ⚠️  %d ❌" % (r.ok, r.avisos, r.erros))
    print("Isto confere a presença e a organização dos arquivos.")
    print("A qualidade do domínio e da arquitetura é avaliada pelo instrutor.\n")
    return 1 if r.erros else 0


if __name__ == "__main__":
    sys.exit(main())
