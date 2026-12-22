# -*- coding: utf-8 -*-
"""Cria a pasta de entregas de uma equipe a partir dos templates.

    python3 scripts/nova_equipe.py equipe-1        (ou: make equipe nome=equipe-1)

Nunca apaga nem sobrescreve: rodar de novo só repõe o que faltar.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "verificacoes"))
from comum import RAIZ, TEMPLATES, VERDE, FIM  # noqa: E402


def main():
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        print("Uso: python3 scripts/nova_equipe.py <nome-da-equipe>   (ex.: equipe-1)")
        return 2
    nome = sys.argv[1].strip()
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", nome):
        print("Nome inválido: %r. Use letras minúsculas, números, '-' ou '_' (ex.: equipe-1)." % nome)
        return 2
    pasta = os.path.join(RAIZ, "entregas", nome)
    criados = mantidos = 0
    for origem, destino, _ in TEMPLATES:
        alvo = os.path.join(pasta, destino)
        if os.path.exists(alvo):
            mantidos += 1
            continue
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        shutil.copyfile(os.path.join(RAIZ, origem), alvo)
        criados += 1
    print("\n  %s✅%s entregas/%s: %d arquivo(s) criado(s), %d já existia(m) e foram mantidos.\n"
          % (VERDE, FIM, nome, criados, mantidos))
    if nome == "meu":
        print("  Próximo passo: o roteiro da etapa 1, em trilha/01_quadro/README.md")
        print("  Para conferir: make conferir e=1   ·   o seu andamento: make status\n")
    else:
        print("  Próximo passo: abra entregas/%s/README.md e preencha os integrantes." % nome)
        print("  Para conferir a qualquer momento: make conferir nome=%s lab=1\n" % nome)
    return 0


if __name__ == "__main__":
    sys.exit(main())
