# -*- coding: utf-8 -*-
"""
As conferências não aprovam o que não foi feito (quem mantém; sem rede, sem soluções).

    python3 tests/testar_conferencias.py

Cada caso monta, numa pasta temporária, um trabalho de mentira feito só para
enganar a conferência. A sua entregas/meu não é tocada.
"""
import contextlib
import os
import re
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "verificacoes"))
from comum import TEMPLATES, ler  # noqa: E402
import trilha  # noqa: E402

falhas = []


def nota(ok, texto):
    print("  %s %s" % ("aprovado " if ok else "reprovado", texto))
    if not ok:
        falhas.append(texto)


@contextlib.contextmanager
def recem_criada():
    """Uma pasta como a do make subir, fora do repositório."""
    antes = trilha.ALUNO
    with tempfile.TemporaryDirectory() as pasta:
        for origem, destino, _ in TEMPLATES:
            alvo = os.path.join(pasta, destino)
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            shutil.copyfile(os.path.join(RAIZ, origem), alvo)
        trilha.ALUNO = pasta
        try:
            yield pasta
        finally:
            trilha.ALUNO = antes


def escrever(rel, texto):
    with open(trilha.caminho(rel), "w", encoding="utf-8") as f:
        f.write(texto)


def passou(itens, comeco):
    """O resultado do item que começa por `comeco`."""
    return next(ok for ok, texto in itens if texto.startswith(comeco))


# ------------------------------------------------------------------ etapa 3: o tipo de subdomínio
def mapa_com_tipos(tipos):
    """O modelo do mapa com o tipo de cada um dos 3 contextos; o resto preenchido com qualquer coisa."""
    t = ler("templates/mapa_contextos.md")
    t = t.replace("genérico: (preencha)", "genérico: %s" % tipos[0], 1)
    for tipo in tipos[1:]:
        t = t.replace("| **Tipo de subdomínio** | (preencha) |", "| **Tipo de subdomínio** | %s |" % tipo, 1)
    return t.replace("(preencha)", "texto")


def etapa3_tipos():
    casos = (
        (("suporte", "suporte", "suporte"), False, "\"suporte\" em tudo, com as opções do modelo, não tem núcleo"),
        (("", "suporte", "suporte"), False, "as opções do modelo sem resposta não classificam o contexto"),
        (("núcleo", "suporte", "genérico"), True, "a resposta depois das opções do modelo vale"),
    )
    for tipos, esperado, nome in casos:
        with recem_criada():
            escrever("lab1/mapa_contextos.md", mapa_com_tipos(tipos))
            nota(passou(trilha.etapa3(), "todo contexto classificado") == esperado, "etapa 3: " + nome)


def main():
    etapa3_tipos()
    if falhas:
        print("\n%d item(ns) reprovado(s)." % len(falhas))
        return 1
    print("\nConferências: tudo aprovado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
