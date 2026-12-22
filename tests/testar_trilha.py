# -*- coding: utf-8 -*-
"""
Nada passa só por subir.

    python3 tests/testar_trilha.py          pasta recém-criada: nenhuma etapa que conta
                                            (nem extra) passa
    python3 tests/testar_trilha.py PASTA    e mais: com o projeto preenchido de
                                            PASTA/trilha/meu, todas passam; com um
                                            defeito em cada uma, a etapa não passa

A entregas/meu de quem está estudando é guardada e devolvida.
"""
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALUNO = os.path.join(RAIZ, "entregas", "meu")
ETAPAS = range(1, 12)
falhas = []


def nota(ok, texto):
    print("  %s %s" % ("aprovado " if ok else "reprovado", texto))
    if not ok:
        falhas.append(texto)


def rodar(*args):
    r = subprocess.run([sys.executable] + list(args), cwd=RAIZ, capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout + r.stderr


def etapa(n):
    return rodar(os.path.join("verificacoes", "trilha.py"), "conferir", str(n))


def reprovou(resultado):
    """A conferência rodou até o fim e disse "ainda não" (um erro do programa não conta)."""
    codigo, saida = resultado
    return codigo != 0 and "ainda não" in saida and "Traceback" not in saida


def troca(rel, padrao, novo, vezes=1):
    p = os.path.join(ALUNO, rel)
    with open(p, encoding="utf-8") as f:
        t = f.read()
    t2 = re.sub(padrao, lambda m: novo, t, count=vezes)
    if t2 == t:
        raise SystemExit("a prova não achou o que estragar em %s: %s" % (rel, padrao))
    with open(p, "w", encoding="utf-8") as f:
        f.write(t2)


def apaga(rel):
    os.remove(os.path.join(ALUNO, rel))


# (etapa, o defeito, como fazer)
DEFEITOS = [
    (1, "sem a exportação do quadro", lambda: apaga("lab1/event_storming.png")),
    (1, "regra R7 fora do quadro", lambda: troca("lab1/event_storming.drawio", r"\(R7\)", "")),
    (1, "evento com nome técnico", lambda: troca("lab1/event_storming.drawio", "Conta bloqueada\"", "Registro inserido na tabela\"", 0)),
    (2, "um termo sem definição", lambda: troca("lab1/glossario.md", r"definição combinada com o negócio", "(preencha)")),
    (3, "nenhum contexto de núcleo", lambda: troca("lab1/mapa_contextos.md", "núcleo,", "suporte,")),
    (3, "relação sem tipo da lista", lambda: troca("lab1/mapa_contextos.md", "cliente-fornecedor", "amizade")),
    (4, "meta sem número", lambda: troca("lab2/requisitos.md", r"RNF-D1: 99,9% por mês na API", "RNF-D1: alta")),
    (5, "seta sem protocolo", lambda: troca("lab2/c4_contexto.drawio", r"\[HTTPS/JSON\]", "")),
    (6, "app falando direto com o banco", lambda: troca("lab2/c4_containers.drawio", "</root>",
        '<mxCell id="z" value="Grava o saldo&lt;br&gt;[SQL sobre TLS]" edge="1" parent="1" source="c5" target="c9">'
        '<mxGeometry relative="1" as="geometry"/></mxCell></root>')),
    (6, "tabela de donos vazia", lambda: troca("lab2/perguntas_arquitetura.md", r"(?s)\| Contas \|.*", "")),
    (7, "borda com nome que não existe", lambda: troca("lab2/c4_componentes.drawio", "API Transferências", "Outra coisa")),
    (8, "sem o estado final da falha", lambda: troca("lab2/sequencias.md", r"\*\*Estado final:\*\*[^\n]*", "**Estado final:** (preencha)")),
    (9, "um ADR a menos", lambda: apaga("adr/ADR-004-armazenamento-e-integridade.md")),
    (9, "ADR sem condição de revisão", lambda: troca("adr/ADR-002-organizacao-da-solucao.md",
        r"Se o pico passar de 2\.000 transferências por segundo\.", "(preencha)")),
    (10, "revisão sem resposta", lambda: troca("lab1/revisao_cruzada.md", r"\| sim \|", "| (preencha) |")),
    (11, "defesa não escrita", lambda: troca("banca/apresentacao.md", r"(?s).*", "# Defesa\n\n(preencha)\n")),
]


# (etapa, outra forma certa de fazer, como fazer): tem de continuar passando
VARIACOES = [
    (5, "nome de pessoa em duas linhas", lambda: troca("lab2/c4_contexto.drawio",
        "Analista de prevenção a fraudes&lt;/b&gt;", "Analista de prevenção&lt;br&gt;a fraudes&lt;/b&gt;")),
    (7, "componente sem a tecnologia", lambda: troca("lab2/c4_componentes.drawio", "Componente: filtro", "Componente")),
]


def subir():
    shutil.rmtree(ALUNO, ignore_errors=True)
    codigo, saida = rodar(os.path.join("scripts", "nova_equipe.py"), "meu")
    if codigo:
        raise SystemExit(saida)


def main():
    pasta = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] else ""
    projeto = os.path.join(pasta, "trilha", "meu") if pasta else ""
    if pasta and not os.path.isdir(projeto):
        print("pasta do projeto preenchido não encontrada: %s" % projeto)
        return 2
    with tempfile.TemporaryDirectory() as guarda:
        tinha = os.path.isdir(ALUNO)
        if tinha:
            shutil.copytree(ALUNO, os.path.join(guarda, "meu"))
        try:
            shutil.rmtree(ALUNO, ignore_errors=True)
            nota(all(reprovou(etapa(n)) for n in ETAPAS), "antes do make subir nenhuma etapa passa")
            subir()
            nota(etapa(0)[0] == 0, "etapa 0 (base): passa depois do make subir")
            for n in ETAPAS:
                nota(reprovou(etapa(n)), "etapa %d: não passa só por subir" % n)
            codigo, saida = rodar(os.path.join("verificacoes", "trilha.py"), "status")
            nota(codigo == 0 and "0 de 9 feitas" in saida, "status: 9 etapas contam, nenhuma feita")
            if projeto:
                subir()
                shutil.copytree(projeto, ALUNO, dirs_exist_ok=True)
                for n in ETAPAS:
                    codigo, saida = etapa(n)
                    nota(codigo == 0, "etapa %d: o projeto preenchido passa" % n)
                    if codigo:
                        print(saida)
                for n, nome, estragar in DEFEITOS:
                    subir()
                    shutil.copytree(projeto, ALUNO, dirs_exist_ok=True)
                    estragar()
                    nota(reprovou(etapa(n)), "etapa %d: %s não passa" % (n, nome))
                for n, nome, variar in VARIACOES:
                    subir()
                    shutil.copytree(projeto, ALUNO, dirs_exist_ok=True)
                    variar()
                    codigo, saida = etapa(n)
                    nota(codigo == 0, "etapa %d: %s também passa" % (n, nome))
        finally:
            shutil.rmtree(ALUNO, ignore_errors=True)
            if tinha:
                shutil.copytree(os.path.join(guarda, "meu"), ALUNO)
    if falhas:
        print("\n%d item(ns) reprovado(s)." % len(falhas))
        return 1
    print("\nPasso a passo: tudo aprovado.%s" % ("" if pasta else " (sem o projeto preenchido: a prova completa é com ele)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
