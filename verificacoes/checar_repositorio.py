# -*- coding: utf-8 -*-
"""Verificações do REPOSITÓRIO (para quem mantém o material). Sem rede, sem Docker.

    python3 verificacoes/checar_repositorio.py            (ou: make checar)
    python3 verificacoes/checar_repositorio.py --so tempos

  links      todo link relativo dos .md aponta para um arquivo e uma âncora que existem;
             todo caminho citado entre crases (`templates/adr.md`) existe;
             todo `make <alvo>` citado existe no Makefile.
  templates  todo template do manifesto existe, está em templates/, é citado por
             algum roteiro e tem campos "(preencha)"; nada sobra em templates/.
  diagramas  todo .drawio abre (XML ou comprimido), tem conteúdo e tem uma
             exportação (.png/.svg/.pdf) ao lado.
  tempos     as tabelas de tempo dos roteiros somam o total do cabeçalho, batem com
             o ⏱️ de cada seção e com a distribuição do plano de aula; os cronogramas do
             instrutor são contínuos de 0 a 180 min.

Estas verificações conferem organização e coerência do material. Elas não
avaliam arquitetura: isso é papel do instrutor.
"""
import argparse
import os
import re
import sys
from urllib.parse import unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import (MARCA, RAIZ, TEMPLATES, TEMPLATES_CONSULTA, EXPORTACOES,  # noqa: E402
                   Relatorio, abrir_drawio, ancora, ancoras_de, arquivos, exportacao_de, ler, sem_codigo)

# Distribuição de tempos do plano de aula pedido (minutos, na ordem das linhas da tabela).
EMENTA = {
    "labs/1_dominio/README.md": [15, 40, 30, 30, 35, 30],
    "labs/2_arquitetura/README.md": [15, 25, 35, 30, 25, 25, 25],
    "banca/README.md": [10, 20, 125, 25],
}
EQUIPES_NA_BANCA, APRESENTACAO, PERGUNTAS = 5, 12, 13
DESTINOS_NA_EQUIPE = {d for _, d, _ in TEMPLATES}
PASTAS_DE_CAMINHO = ("caso", "labs", "banca", "templates", "instrutor", "docs", "verificacoes", "scripts", "entregas")


# ------------------------------------------------------------------ links
def checar_links(r):
    r.titulo("Links, caminhos e comandos")
    n_links = n_caminhos = n_make = 0
    alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", ler("Makefile"), re.M))
    for md in arquivos(".md"):
        texto = ler(md)
        corpo = sem_codigo(texto)
        for alvo in re.findall(r"\]\(([^)\s]+)\)", corpo):
            if re.match(r"^(https?:|mailto:)", alvo):
                continue
            n_links += 1
            caminho, _, secao = unquote(alvo).partition("#")
            destino = os.path.normpath(os.path.join(os.path.dirname(md), caminho)) if caminho else md
            if not os.path.exists(os.path.join(RAIZ, destino)):
                r.erro("%s: link quebrado -> %s" % (md, alvo))
            elif secao and destino.endswith(".md") and secao not in ancoras_de(destino):
                r.erro("%s: âncora inexistente -> %s" % (md, alvo))
        for trecho in re.findall(r"`([^`\n]+)`", corpo):
            if " " in trecho or any(c in trecho for c in "<>*{}"):
                continue
            if trecho.split("/")[0] not in PASTAS_DE_CAMINHO or "/" not in trecho:
                continue
            if trecho.startswith("entregas/") and trecho.count("/") > 1:
                continue  # caminho dentro da pasta de uma equipe, criada na aula
            if trecho.rstrip("/") == "entregas/meu":
                continue  # a pasta de quem faz sozinho, criada pelo make subir
            if trecho in DESTINOS_NA_EQUIPE:
                continue  # caminho relativo à pasta da equipe (ex.: banca/apresentacao.md)
            n_caminhos += 1
            if not os.path.exists(os.path.join(RAIZ, trecho.rstrip("/"))):
                r.erro("%s: caminho citado não existe -> `%s`" % (md, trecho))
        for alvo in re.findall(r"\bmake ([a-z][a-z0-9_-]*)", texto):
            if alvo in ("git", "the", "sure", "is", "target"):
                continue
            n_make += 1
            if alvo not in alvos_make:
                r.erro("%s: `make %s` não existe no Makefile" % (md, alvo))
    r.bom("%d links, %d caminhos citados e %d comandos make conferidos" % (n_links, n_caminhos, n_make))


# -------------------------------------------------------------- templates
def checar_templates(r):
    r.titulo("Templates")
    manifesto = [t for t, _, _ in TEMPLATES] + TEMPLATES_CONSULTA
    roteiros = "".join(ler(md) for md in arquivos(".md") if not md.startswith("templates/"))
    for t in manifesto:
        if not os.path.exists(os.path.join(RAIZ, t)):
            r.erro("%s está no manifesto mas não existe" % t)
            continue
        if not t.startswith("templates/"):
            r.erro("%s: todo template fica em templates/" % t)
        if os.path.basename(t) not in roteiros:
            r.erro("%s não é citado por nenhum roteiro" % t)
        if t.endswith(".md") and t not in TEMPLATES_CONSULTA and MARCA not in ler(t):
            r.erro("%s não tem nenhum campo \"%s\" para a equipe preencher" % (t, MARCA))
    sobra = []
    for pasta, _, nomes in os.walk(os.path.join(RAIZ, "templates")):
        for n in nomes:
            c = os.path.relpath(os.path.join(pasta, n), RAIZ)
            exportacao = n.endswith(EXPORTACOES) and os.path.splitext(c)[0] + ".drawio" in manifesto
            if c not in manifesto and not exportacao:
                sobra.append(c)
    for c in sobra:
        r.erro("%s está em templates/ mas não está no manifesto (verificacoes/comum.py)" % c)
    destinos = [d for _, d, _ in TEMPLATES]
    if len(destinos) != len(set(destinos)):
        r.erro("dois templates com o mesmo destino na pasta da equipe")
    entregas = ler("entregas/README.md")
    for _, d, _ in TEMPLATES:
        chave = d if not d.startswith("adr/") else "adr/ADR-001"
        if chave not in entregas and os.path.basename(d) not in entregas:
            r.erro("entregas/README.md não cita %s" % d)
    r.bom("%d templates no manifesto, todos presentes, citados e organizados" % len(manifesto))


# -------------------------------------------------------------- diagramas
def checar_diagramas(r):
    r.titulo("Diagramas")
    total = 0
    for d in arquivos(".drawio"):
        if d.split(os.sep)[0] == "cenarios":
            continue  # o diagrama de um chamado é o problema a consertar, não um template
        total += 1
        try:
            paginas = abrir_drawio(d)
        except ValueError as erro:
            r.erro("%s não abre: %s" % (d, erro))
            continue
        n = sum(x for _, x, _ in paginas)
        if n < 5:
            r.erro("%s tem só %d elemento(s)" % (d, n))
        exp = exportacao_de(os.path.join(RAIZ, d))
        if not exp:
            r.erro("%s sem exportação (.png/.svg/.pdf) ao lado" % d)
        else:
            r.bom("%s abre (%d página(s), %d elementos) e tem %s" % (d, len(paginas), n, os.path.basename(exp)))
    if not total:
        r.erro("nenhum .drawio encontrado")


# ----------------------------------------------------------------- tempos
def minutos(celula):
    m = re.search(r"(\d+)\s*min", celula)
    return int(m.group(1)) if m else None


def tabela_de_tempos(texto):
    """A primeira tabela cuja última coluna se chama Tempo: [(celulas, minutos)]."""
    linhas = texto.splitlines()
    for i, l in enumerate(linhas):
        if l.startswith("|") and l.rstrip().rstrip("|").strip().endswith("Tempo"):
            corpo = []
            for l2 in linhas[i + 2:]:
                if not l2.startswith("|"):
                    break
                cel = [c.strip() for c in l2.strip().strip("|").split("|")]
                corpo.append((cel, minutos(cel[-1])))
            return corpo
    return []


def checar_tempos(r):
    r.titulo("Tempos dos roteiros")
    for md, esperado in EMENTA.items():
        texto = ler(md)
        cab = re.search(r"⏱️\s*(\d+)\s*min", texto.split("\n---")[0])
        total = int(cab.group(1)) if cab else None
        tabela = tabela_de_tempos(texto)
        mins = [m for _, m in tabela]
        if None in mins or not mins:
            r.erro("%s: tabela de tempos ilegível" % md)
            continue
        if sum(mins) != total:
            r.erro("%s: a tabela soma %d min, o cabeçalho diz %s" % (md, sum(mins), total))
        if mins != esperado:
            r.erro("%s: distribuição %s difere do plano de aula %s" % (md, mins, esperado))
        corpo = sem_codigo(texto)
        for cel, m in tabela:
            ancs = re.findall(r"\]\(#([^)]+)\)", cel[0])
            if not ancs:
                r.erro("%s: a linha %r não aponta para uma seção" % (md, cel[0]))
                continue
            soma = 0
            for a in ancs[:1] if len(ancs) == 1 else ancs:
                pos = None
                for t in re.finditer(r"^#+\s+(.*)$", corpo, re.M):
                    if ancora(t.group(1)) == a:
                        pos = t.end()
                        break
                if pos is None:
                    r.erro("%s: seção #%s não encontrada" % (md, a))
                    break
                s = re.search(r"⏱️\s*(\d+)\s*min", corpo[pos:pos + 400])
                soma += int(s.group(1)) if s else 0
            else:
                if soma != m:
                    r.erro("%s: a seção %s diz %d min, a tabela diz %d" % (md, cel[0], soma, m))
        r.bom("%s: %s = %d min, igual ao plano de aula e às seções" % (md, " + ".join(map(str, mins)), total))
    # bloco de cada equipe na banca
    banca = ler("banca/README.md")
    faixas = re.findall(r"^\|\s*(\d+)–(\d+)\s*\|", banca.split("## Apresentações e perguntas")[1].split("## Feedback")[0], re.M)
    faixas = [(int(a), int(b)) for a, b in faixas]
    contiguo = all(faixas[i][1] == faixas[i + 1][0] for i in range(len(faixas) - 1))
    if not faixas or faixas[0] != (0, APRESENTACAO) or faixas[-1][1] != APRESENTACAO + PERGUNTAS or not contiguo:
        r.erro("banca/README.md: o bloco de cada equipe deveria ser %d + %d min, contínuo; está %s"
               % (APRESENTACAO, PERGUNTAS, faixas))
    elif EQUIPES_NA_BANCA * (APRESENTACAO + PERGUNTAS) != EMENTA["banca/README.md"][2]:
        r.erro("banca: %d equipes × %d min ≠ %d min" % (EQUIPES_NA_BANCA, APRESENTACAO + PERGUNTAS, EMENTA["banca/README.md"][2]))
    else:
        r.bom("banca: %d equipes × (%d + %d) min = %d min" % (EQUIPES_NA_BANCA, APRESENTACAO, PERGUNTAS,
                                                          EQUIPES_NA_BANCA * (APRESENTACAO + PERGUNTAS)))
    # cronogramas do instrutor
    instr = ler("instrutor/README.md")
    for titulo, md in (("Lab 1", "labs/1_dominio/README.md"), ("Lab 2", "labs/2_arquitetura/README.md"),
                       ("Banca", "banca/README.md")):
        bloco = re.search(r"^### %s.*?\n(.*?)(?=^### |^## )" % titulo, instr, re.M | re.S)
        if not bloco:
            r.erro("instrutor/README.md: falta o cronograma \"### %s\"" % titulo)
            continue
        faixas = [(int(a), int(b)) for a, b in re.findall(r"^\|\s*(\d+)–(\d+)\s*\|", bloco.group(1), re.M)]
        duracoes = [b - a for a, b in faixas]
        ok = faixas and faixas[0][0] == 0 and faixas[-1][1] == 180 and all(
            faixas[i][1] == faixas[i + 1][0] for i in range(len(faixas) - 1))
        if not ok:
            r.erro("instrutor/README.md, %s: faixas não contínuas de 0 a 180: %s" % (titulo, faixas))
        elif duracoes != EMENTA[md]:
            r.erro("instrutor/README.md, %s: durações %s diferentes do roteiro %s" % (titulo, duracoes, EMENTA[md]))
        else:
            r.bom("instrutor/README.md, %s: 0 a 180 min, igual ao roteiro" % titulo)


SECOES = {"links": checar_links, "templates": checar_templates, "diagramas": checar_diagramas, "tempos": checar_tempos}


def main():
    p = argparse.ArgumentParser(description="Verificações do repositório.")
    p.add_argument("--so", choices=sorted(SECOES), help="roda só uma das verificações")
    args = p.parse_args()
    r = Relatorio()
    for nome, f in SECOES.items():
        if args.so in (None, nome):
            f(r)
    print("\n%d ✅  %d ⚠️  %d ❌" % (r.ok, r.avisos, r.erros))
    print("Organização e coerência do material conferidas. Arquitetura não é avaliada aqui.\n")
    return 1 if r.erros else 0


if __name__ == "__main__":
    sys.exit(main())
