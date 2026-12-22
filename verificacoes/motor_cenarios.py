# -*- coding: utf-8 -*-
"""
Os chamados do dia a dia: um problema de verdade, criado na sua pasta.

    make cenario c=j1     abre o chamado j1 (cria o arquivo e mostra o pedido)
    make dica c=j1        a próxima dica (são 3: onde olhar, o que está errado, como resolver)
    make conferir c=j1    resolveu? sem estragar o resto?
    make cenarios         os chamados: abertos, resolvidos e as dicas vistas
    make cenario c=0      desfaz os chamados abertos (os seus arquivos ficam)

Cada chamado é uma pasta em cenarios/<c>/:

    chamado.md              o pedido: "# Título" e "**De:** quem pediu"
    dica1.md a dica3.md     as dicas
    modelo.py ou .drawio    o problema: vira chamados/<c>.py (ou .drawio), o arquivo a corrigir
    cenario.py              conferir(caminho) devolve [(ok, texto)]: o que precisa estar certo

O repositório não sabe de tokens: o relógio e os tokens de conhecimento são do app (Jornada).
O estado fica em .cenarios.json (fora do git).
"""
import datetime
import json
import os
import re
import shutil
import signal
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apoio  # noqa: E402
from comum import AMARELO, NEGRITO, RAIZ, VERDE, VERMELHO, FIM  # noqa: E402

PASTA = os.path.join(RAIZ, "cenarios")
TRABALHO = os.path.join(RAIZ, "chamados")
ESTADO = os.path.join(RAIZ, ".cenarios.json")
ORDEM = ["j1", "j2", "j3", "p1", "p2", "p3", "s1", "s2", "s3"]
NIVEIS = [("j", "🟢 Júnior"), ("p", "🟡 Pleno"), ("s", "🔴 Sênior")]
DICAS = 3
LIMITE_SEGUNDOS = 60


# ------------------------------------------------------------------ arquivos
def existentes():
    return [c for c in ORDEM if os.path.isfile(os.path.join(PASTA, c, "chamado.md"))]


def ler(c, nome):
    with open(os.path.join(PASTA, c, nome), encoding="utf-8") as f:
        return f.read()


def titulo(c):
    return next((l[2:].strip() for l in ler(c, "chamado.md").splitlines() if l.startswith("# ")), c)


def extensao(c):
    for ext in (".py", ".drawio"):
        if os.path.isfile(os.path.join(PASTA, c, "modelo" + ext)):
            return ext
    raise apoio.Recusa("o chamado %s está sem o modelo" % c)


def arquivo_de_trabalho(c):
    return os.path.join(TRABALHO, c + extensao(c))


def para_terminal(md):
    """Markdown simples, legível no terminal."""
    linhas = []
    for l in md.strip().splitlines():
        if l.lstrip().startswith("```"):
            continue
        if l.startswith("# "):
            l = NEGRITO + l[2:].strip() + FIM
        elif l.startswith("## "):
            l = NEGRITO + l[3:].strip() + FIM
        elif l.startswith(">"):
            l = "│" + l[1:]
        l = re.sub(r"\*\*(.+?)\*\*", NEGRITO + r"\1" + FIM, l)
        l = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", l)
        linhas.append("  " + l.replace(chr(96), ""))
    return "\n".join(linhas)


def estado():
    try:
        with open(ESTADO, encoding="utf-8") as f:
            e = json.load(f)
    except (OSError, ValueError):
        e = {}
    for k in ("abertos", "resolvidos", "dicas"):
        e.setdefault(k, {})
    return e


def gravar(e):
    with open(ESTADO, "w", encoding="utf-8") as f:
        json.dump(e, f, ensure_ascii=False, indent=2)
        f.write("\n")


def agora():
    return datetime.datetime.now().replace(microsecond=0).isoformat()


def desconhecido(c):
    print("%s❌ Chamado desconhecido: %s.%s Os que existem: %s" % (VERMELHO, c, FIM, ", ".join(existentes()) or "nenhum"))
    return 1


# ------------------------------------------------------------------ comandos
def abrir(c):
    e = estado()
    if c == "0":
        if not e["abertos"]:
            print("  Nenhum chamado aberto. Para ver todos: make cenarios")
            return 0
        print("%s✅ Desfeito(s): %s.%s Os seus arquivos em chamados/ continuam lá." % (VERDE, ", ".join(e["abertos"]), FIM))
        e["abertos"] = {}
        gravar(e)
        return 0
    if c not in existentes():
        return desconhecido(c)

    os.makedirs(TRABALHO, exist_ok=True)
    ext = extensao(c)
    destino, origem = arquivo_de_trabalho(c), os.path.join(PASTA, c, "modelo" + ext)
    guardado = None
    if os.path.isfile(destino):
        with open(destino, "rb") as a, open(origem, "rb") as b:
            if a.read() != b.read():
                guardado = os.path.join(TRABALHO, c + ".anterior" + ext)
                shutil.copyfile(destino, guardado)
    shutil.copyfile(origem, destino)

    e["abertos"][c] = agora()
    e["resolvidos"].pop(c, None)
    gravar(e)
    print()
    print(para_terminal(ler(c, "chamado.md")))
    print()
    print("  %s📂 O seu arquivo:%s chamados/%s%s" % (NEGRITO, FIM, c, ext))
    if ext == ".drawio":
        print("     Abra em https://app.diagrams.net (Arquivo > Abrir do dispositivo) e salve por cima.")
    if guardado:
        print("     A versão que você tinha ficou em chamados/%s.anterior%s" % (c, ext))
    print("  %s✅ Conferir:%s      make conferir c=%s" % (NEGRITO, FIM, c))
    print("  %s💡 Travou?%s        make dica c=%s" % (NEGRITO, FIM, c))
    print()
    print("%s✅ Chamado %s aberto.%s" % (VERDE, c, FIM))
    return 0


def dica(c):
    if c not in existentes():
        return desconhecido(c)
    e = estado()
    if c not in e["abertos"] and c not in e["resolvidos"]:
        print("%s❌ Abra o chamado primeiro:%s make cenario c=%s" % (VERMELHO, FIM, c))
        return 1
    vistas = int(e["dicas"].get(c) or 0)
    if vistas >= DICAS:
        print("  Você já viu as %d dicas. Aqui estão de novo:\n" % DICAS)
        for n in range(1, DICAS + 1):
            print(para_terminal(ler(c, "dica%d.md" % n)) + "\n")
        return 0
    n = vistas + 1
    print()
    print(para_terminal(ler(c, "dica%d.md" % n)))
    print()
    e["dicas"][c] = n
    gravar(e)
    resto = DICAS - n
    print("  (dica %d de %d%s)" % (n, DICAS, "; a próxima: make dica c=%s" % c if resto else ""))
    return 0


def listar():
    e = estado()
    tem = existentes()
    print()
    print("  %sChamados do dia a dia%s  (abra um com: make cenario c=j1)" % (NEGRITO, FIM))
    for letra, nome in NIVEIS:
        deste = [c for c in tem if c[0] == letra]
        print()
        if not deste:
            print("  %s  (ainda não chegaram)" % nome)
            continue
        print("  " + nome)
        for c in deste:
            if c in e["resolvidos"]:
                situacao = VERDE + "✅ resolvido" + FIM
            elif c in e["abertos"]:
                situacao = AMARELO + "⏳ aberto" + FIM
            else:
                situacao = "—"
            d = int(e["dicas"].get(c) or 0)
            dicas = (" · %d dica%s" % (d, "s" if d > 1 else "")) if d else ""
            print("    %s  %-58s %s%s" % (c, titulo(c)[:58], situacao, dicas))
    print()
    return 0


class Demorou(BaseException):
    """O limite de tempo. Não é Exception: o "except Exception" do arquivo não pode engolir."""


def _estourou(sinal, quadro):
    raise Demorou()


def rodar_conferencia(c):
    """[(ok, texto)] do chamado, com um limite de tempo (um laço sem fim não trava o terminal)."""
    spec = os.path.join(PASTA, c, "cenario.py")
    m = apoio.modulo(spec)
    tem_alarme = hasattr(signal, "SIGALRM")
    if tem_alarme:
        signal.signal(signal.SIGALRM, _estourou)
        signal.alarm(LIMITE_SEGUNDOS)
    try:
        return m.conferir(arquivo_de_trabalho(c))
    except apoio.Recusa as erro:
        return [(False, str(erro))]
    except Demorou:
        return [(False, "a conferência passou de %d s: procure um laço sem fim no seu arquivo" % LIMITE_SEGUNDOS)]
    except RecursionError:
        return [(False, "o seu código chamou a si mesmo sem parar")]
    except Exception as erro:  # noqa: BLE001
        return [(False, "o seu arquivo deu erro durante a conferência: %s: %s" % (type(erro).__name__, erro))]
    finally:
        if tem_alarme:
            signal.alarm(0)


def conferir(c):
    if c not in existentes():
        return desconhecido(c)
    e = estado()
    if c not in e["abertos"]:
        print("%s❌ O chamado %s não está aberto. Abra com: make cenario c=%s%s" % (VERMELHO, c, c, FIM))
        return 1
    print()
    print("  %s%s%s — %s" % (NEGRITO, c, FIM, titulo(c)))
    falhas = []
    for ok, texto in rodar_conferencia(c):
        print("  %s %s" % (VERDE + "✅" + FIM if ok else VERMELHO + "❌" + FIM, texto))
        if not ok:
            falhas.append(texto)
    print()
    if falhas:
        print("%s❌ Ainda não: %s%s" % (VERMELHO, falhas[0], FIM))
        return 1
    e["resolvidos"][c] = agora()
    gravar(e)
    print("%s✅ Chamado %s resolvido.%s" % (VERDE, c, FIM))
    return 0


def main(args):
    if args[:1] == ["listar"]:
        return listar()
    if len(args) != 2 or args[0] not in ("abrir", "dica", "conferir"):
        print("uso: python3 verificacoes/motor_cenarios.py abrir|dica|conferir <c> | listar")
        return 2
    comando, c = args[0], args[1].strip().lower()
    return {"abrir": abrir, "dica": dica, "conferir": conferir}[comando](c)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
