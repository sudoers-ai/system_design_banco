# -*- coding: utf-8 -*-
"""Teste de ponta a ponta do material (para quem mantém o repositório).

    python3 verificacoes/autoteste.py

Numa CÓPIA temporária do repositório (o seu entregas/ não é tocado):

  1. roda, na ordem, cada bloco marcado com <!-- rodar: shell --> dos
     roteiros, como um aluno colaria no terminal;
  2. confere que uma equipe recém-criada só tem lembretes, e o ❌ esperado
     do quadro de Event Storming ainda não feito;
  3. confere que um .drawio quebrado dá ❌ e que um .drawio comprimido abre;
  4. "preenche" a equipe de teste e confere que a entrega da banca passa
     sem nenhum aviso.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import MARCA, RAIZ, VERDE, VERMELHO, FIM  # noqa: E402

ROTEIROS = ["README.md", "labs/1_dominio/README.md", "labs/2_arquitetura/README.md", "banca/README.md"]
EQUIPE = "equipe-exemplo"
falhas = []


def rodar(cmd, pasta):
    p = subprocess.run(cmd, shell=True, cwd=pasta, capture_output=True, text=True,
                       executable="/bin/bash", env=dict(os.environ, NO_COLOR="1"))
    return p.returncode, p.stdout + p.stderr


def checar(cond, msg, saida=""):
    if cond:
        print("  %s✅%s %s" % (VERDE, FIM, msg))
    else:
        print("  %s❌%s %s" % (VERMELHO, FIM, msg))
        if saida:
            print("     " + saida.strip().replace("\n", "\n     ")[-1500:])
        falhas.append(msg)


def copiar_repositorio(destino):
    def ignorar(pasta, nomes):
        fora = {".git", "__pycache__"}
        if os.path.basename(pasta) == "entregas":
            fora |= {n for n in nomes if n != "README.md"}
        return [n for n in nomes if n in fora]
    shutil.copytree(RAIZ, destino, ignore=ignorar)


def blocos(md):
    texto = open(os.path.join(RAIZ, md), encoding="utf-8").read()
    return re.findall(r"<!-- rodar: shell -->\s*```bash\n(.*?)```", texto, re.S)


def main():
    tmp = tempfile.mkdtemp(prefix="b6_autoteste_")
    repo = os.path.join(tmp, "repo")
    copiar_repositorio(repo)
    try:
        print("\n1. Os comandos dos roteiros, na ordem")
        n = 0
        for md in ROTEIROS:
            for bloco in blocos(md):
                n += 1
                cod, saida = rodar(bloco, repo)
                primeira = bloco.strip().splitlines()[0]
                if "make conferir" in bloco:
                    # equipe sem preencher: ❌ é esperado; o que importa é o comando rodar até o fim
                    checar("avaliada pelo instrutor" in saida, "%s: %s" % (md, primeira), saida)
                else:
                    checar(cod == 0, "%s: %s" % (md, primeira), saida)
        checar(n >= 6, "%d blocos <!-- rodar --> executados" % n)

        pasta = os.path.join(repo, "entregas", EQUIPE)
        print("\n2. Equipe recém-criada")
        cod, saida = rodar("python3 verificacoes/conferir_entrega.py entregas/%s --lab 1" % EQUIPE, repo)
        checar(cod == 1 and len(re.findall(r"^\s+❌", saida, re.M)) == 1 and "quadro de Event Storming não encontrado" in saida,
               "Lab 1 sem quadro: um único ❌ (o quadro)", saida)
        checar("(preencha)" in saida and "⚠️" in saida, "campos (preencha) aparecem como ⚠️", saida)
        cod, saida = rodar("python3 scripts/nova_equipe.py %s" % EQUIPE, repo)
        checar(cod == 0 and "0 arquivo(s) criado(s)" in saida, "rodar make equipe de novo não sobrescreve nada", saida)

        print("\n3. Diagramas quebrados e comprimidos")
        sys.path.insert(0, os.path.join(repo, "verificacoes"))
        from comum import abrir_drawio  # noqa: E402
        import base64, zlib  # noqa: E401,E402
        from urllib.parse import quote  # noqa: E402
        orig = open(os.path.join(pasta, "lab2/c4_contexto.drawio"), encoding="utf-8").read()
        modelo = re.search(r"<mxGraphModel.*</mxGraphModel>", orig, re.S).group(0)
        comp = zlib.compressobj(9, zlib.DEFLATED, -15)
        dado = base64.b64encode(comp.compress(quote(modelo).encode()) + comp.flush()).decode()
        caminho = os.path.join(tmp, "comprimido.drawio")
        open(caminho, "w").write('<mxfile><diagram name="Pagina-1">%s</diagram></mxfile>' % dado)
        checar(abrir_drawio(caminho)[0][1] > 5, "um .drawio comprimido (formato padrão do draw.io) abre")
        shutil.copy(os.path.join(pasta, "lab2/c4_contexto.drawio"), os.path.join(tmp, "bom.drawio"))
        open(os.path.join(pasta, "lab2/c4_contexto.drawio"), "w").write("<mxfile><diagram>")
        cod, saida = rodar("python3 verificacoes/conferir_entrega.py entregas/%s --lab 2" % EQUIPE, repo)
        checar(cod == 1 and "c4_contexto.drawio não abre" in saida, "um .drawio quebrado dá ❌", saida)
        shutil.copy(os.path.join(tmp, "bom.drawio"), os.path.join(pasta, "lab2/c4_contexto.drawio"))

        print("\n4. Equipe preenchida")
        for raiz, _, nomes in os.walk(pasta):
            for nome in nomes:
                c = os.path.join(raiz, nome)
                if nome.endswith((".md", ".drawio")):
                    t = open(c, encoding="utf-8").read().replace(MARCA, "preenchido")
                    open(c, "w", encoding="utf-8").write(t)
        time.sleep(1.1)
        png = os.path.join(RAIZ, "templates/diagramas/c4_contexto.png")
        for raiz, _, nomes in os.walk(pasta):
            for nome in nomes:
                if nome.endswith(".drawio"):
                    shutil.copy(png, os.path.join(raiz, nome[:-7] + ".png"))
        cod, saida = rodar("python3 verificacoes/conferir_entrega.py entregas/%s --lab banca" % EQUIPE, repo)
        checar(cod == 0 and "0 ⚠️  0 ❌" in saida, "entrega da banca preenchida: 0 ⚠️ e 0 ❌", saida)
        os.remove(os.path.join(pasta, "adr/ADR-004-armazenamento-e-integridade.md"))
        os.remove(os.path.join(pasta, "adr/ADR-003-comunicacao-entre-componentes.md"))
        cod, saida = rodar("python3 verificacoes/conferir_entrega.py entregas/%s --lab 2" % EQUIPE, repo)
        checar(cod == 1 and "o mínimo desta entrega é 3" in saida, "menos de três ADRs no Lab 2 dá ❌", saida)
        os.remove(os.path.join(pasta, "lab2/c4_contexto.png"))
        cod, saida = rodar("python3 verificacoes/conferir_entrega.py entregas/%s --lab 1" % EQUIPE, repo)
        checar(cod == 0, "Lab 1 não depende de arquivos do Lab 2", saida)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if falhas:
        print("\n%s❌ %d falha(s).%s\n" % (VERMELHO, len(falhas), FIM))
        return 1
    print("\n%s✅ autoteste completo.%s\n" % (VERDE, FIM))
    return 0


if __name__ == "__main__":
    sys.exit(main())
