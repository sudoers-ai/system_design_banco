# -*- coding: utf-8 -*-
"""Confere se a máquina tem o necessário para o B6 (make verificar)."""
import os
import platform
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "verificacoes"))
from comum import RAIZ, TEMPLATES, TEMPLATES_CONSULTA, Relatorio  # noqa: E402


def versao(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=10).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def main():
    r = Relatorio()
    print("\nConferindo o ambiente\n")
    if sys.version_info >= (3, 8):
        r.bom("Python %s" % platform.python_version())
    else:
        r.erro("Python %s: precisa do 3.8 ou mais novo" % platform.python_version())
    git = versao(["git", "--version"]) if shutil.which("git") else ""
    if git:
        r.bom(git.replace("git version", "git"))
    else:
        r.erro("git não encontrado. Ubuntu/WSL: sudo apt install -y git · Mac: xcode-select --install")
    faltando = [t for t, _, _ in TEMPLATES if not os.path.exists(os.path.join(RAIZ, t))]
    faltando += [t for t in TEMPLATES_CONSULTA if not os.path.exists(os.path.join(RAIZ, t))]
    if faltando:
        r.erro("faltam templates: %s (o clone está incompleto? rode git status)" % ", ".join(faltando))
    else:
        r.bom("pasta de templates completa")
    if os.access(os.path.join(RAIZ, "entregas"), os.W_OK):
        r.bom("entregas/ pronta para receber a pasta da equipe")
    else:
        r.erro("não consigo gravar em entregas/")
    if RAIZ.startswith("/mnt/") and "microsoft" in platform.release().lower():
        r.aviso("o repositório está no disco do Windows (%s). Funciona, mas prefira clonar dentro do Ubuntu (cd ~/jornada)" % RAIZ)
    if r.erros:
        print("\nCorrija o que está com ❌ e rode de novo. Ajuda: docs/ferramentas.md\n")
        return 1
    print("\nTudo certo. Abra o draw.io no navegador: https://app.diagrams.net\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
