# -*- coding: utf-8 -*-
"""
A prova dos chamados.

    python3 tests/testar_cenarios.py             cada chamado abre, dá as 3 dicas e
                                                  não passa sem ser resolvido
    python3 tests/testar_cenarios.py PASTA       e mais: com as soluções de PASTA,
                                                  a certa passa e cada errada não passa

Em PASTA: <c>.py ou <c>.drawio (a certa) e <c>.errada*.py ou .drawio. A pasta
chamados/ e o .cenarios.json de quem está estudando são guardados e devolvidos.
"""
import glob
import os
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOTOR = os.path.join(RAIZ, "verificacoes", "motor_cenarios.py")
TRABALHO = os.path.join(RAIZ, "chamados")
ESTADO = os.path.join(RAIZ, ".cenarios.json")
ORDEM = ["j1", "j2", "j3", "p1", "p2", "p3", "s1", "s2", "s3"]
falhas = []


def nota(ok, texto):
    print("  %s %s" % ("aprovado " if ok else "reprovado", texto))
    if not ok:
        falhas.append(texto)


def motor(*args):
    r = subprocess.run([sys.executable, MOTOR] + list(args), cwd=RAIZ, capture_output=True, text=True, timeout=180)
    return r.returncode, r.stdout + r.stderr


def limpar():
    shutil.rmtree(TRABALHO, ignore_errors=True)
    if os.path.exists(ESTADO):
        os.remove(ESTADO)


def testar(c, pasta):
    codigo, saida = motor("conferir", c)
    ok = codigo != 0 and "não está aberto" in saida
    codigo, saida = motor("dica", c)
    nota(ok and codigo != 0, "%s: fechado, não confere nem dá dica" % c)

    codigo, saida = motor("abrir", c)
    nota(codigo == 0 and "Chamado %s aberto" % c in saida, "%s: abre" % c)
    modelo = next(iter(glob.glob(os.path.join(RAIZ, "cenarios", c, "modelo.*"))), "")
    ext = os.path.splitext(modelo)[1]
    meu = os.path.join(TRABALHO, c + ext)
    nota(os.path.isfile(meu), "%s: o arquivo foi para chamados/" % c)

    codigo, saida = motor("conferir", c)
    nota(codigo != 0 and "Ainda não" in saida and "deu erro" not in saida, "%s: aberto e sem mexer, não passa" % c)

    dicas = [motor("dica", c) for _ in range(3)]
    nota(all(d[0] == 0 and "dica %d de 3" % (n + 1) in d[1] for n, d in enumerate(dicas)), "%s: três dicas" % c)

    if not pasta:
        return
    certa = os.path.join(pasta, c + ext)
    erradas = sorted(glob.glob(os.path.join(pasta, c + ".errada*" + ext)))
    nota(os.path.isfile(certa) and bool(erradas), "%s: há solução certa e solução errada para provar" % c)
    for errada in erradas:
        shutil.copyfile(errada, meu)
        codigo, saida = motor("conferir", c)
        nota(codigo != 0 and "Ainda não" in saida and "deu erro durante" not in saida,
             "%s: %s não passa" % (c, os.path.basename(errada)))
    if os.path.isfile(certa):
        shutil.copyfile(certa, meu)
        codigo, saida = motor("conferir", c)
        nota(codigo == 0 and "Chamado %s resolvido" % c in saida, "%s: a solução certa passa" % c)
        if codigo != 0:
            print(saida)
        motor("abrir", c)
        anterior = os.path.join(TRABALHO, c + ".anterior" + ext)
        nota(os.path.isfile(anterior), "%s: abrir de novo guarda a versão anterior" % c)


def main():
    pasta = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] else ""
    if pasta and not os.path.isdir(pasta):
        print("pasta de soluções não encontrada: %s" % pasta)
        return 2
    with tempfile.TemporaryDirectory() as guarda:
        if os.path.isdir(TRABALHO):
            shutil.copytree(TRABALHO, os.path.join(guarda, "chamados"))
        if os.path.isfile(ESTADO):
            shutil.copyfile(ESTADO, os.path.join(guarda, "estado"))
        try:
            limpar()
            for c in ORDEM:
                testar(c, pasta)
            codigo, saida = motor("listar")
            nota(codigo == 0 and all("  %s  " % c in saida for c in ORDEM), "a lista mostra os 9 chamados")
            codigo, saida = motor("abrir", "0")
            nota(codigo == 0 and "Desfeito" in saida, "c=0 desfaz os abertos")
            codigo, saida = motor("conferir", "j1")
            nota(codigo != 0 and "não está aberto" in saida, "depois do c=0 nada fica aberto")
            codigo, saida = motor("abrir", "x9")
            nota(codigo != 0 and "desconhecido" in saida, "chamado que não existe é avisado")
        finally:
            limpar()
            if os.path.isdir(os.path.join(guarda, "chamados")):
                shutil.copytree(os.path.join(guarda, "chamados"), TRABALHO)
            if os.path.isfile(os.path.join(guarda, "estado")):
                shutil.copyfile(os.path.join(guarda, "estado"), ESTADO)
    if falhas:
        print("\n%d item(ns) reprovado(s)." % len(falhas))
        return 1
    print("\nChamados: tudo aprovado.%s" % ("" if pasta else " (sem soluções: a prova completa é com a pasta delas)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
