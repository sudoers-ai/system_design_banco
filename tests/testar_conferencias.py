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
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "verificacoes"))
from comum import TEMPLATES, ler  # noqa: E402
import apoio  # noqa: E402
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


# ------------------------------------------------------------------ p3: o contrato de envios por segundo
# Não resolve o chamado: só chama o provedor uma quantidade conhecida de vezes, para provar a contagem.
CHAMA_O_PROVEDOR = """
def montar_avisos(transferencia):
    return []


def enviar(provedor, quantos):
    for _ in range(quantos):
        try:
            provedor.enviar({})
        except ConnectionError:
            return


def confirmar_transferencia(transferencia, provedor, fila):
    enviar(provedor, %d)
    return {"situacao": "confirmada"}


def despachar(fila, provedor, agora):
    enviar(provedor, %d)
"""


def p3_por_segundo():
    cenario = apoio.modulo(os.path.join(RAIZ, "cenarios", "p3", "cenario.py"))
    casos = (
        # 200 transferências por segundo: 2 envios em cada uma são 400, mais os do despachar
        (2, 500, False, 900, "400 na confirmação e 500 no envio somam 900 no mesmo segundo"),
        (0, 500, True, 500, "500 só no envio cabem no contrato"),
    )
    for na_confirmacao, no_envio, esperado, maximo, nome in casos:
        with tempfile.TemporaryDirectory() as pasta:
            meu = os.path.join(pasta, "p3.py")
            with open(meu, "w", encoding="utf-8") as f:
                f.write(CHAMA_O_PROVEDOR % (na_confirmacao, no_envio))
            ok, texto = next(i for i in cenario.conferir(meu) if i[1].startswith("nunca mais de"))
        nota(ok == esperado and "o máximo foi %d)" % maximo in texto, "p3: " + nome)


# ------------------------------------------------------------------ chamados: o limite de tempo
LACO_QUE_ENGOLE = """
import time


def montar_avisos(transferencia):
    while True:
        try:
            time.sleep(0.01)
        except Exception:
            pass


def confirmar_transferencia(transferencia, provedor, fila):
    pass


def despachar(fila, provedor, agora):
    pass
"""
LACO_NO_TOPO = "while True:\n    pass\n"
# roda à parte: se o limite não valer, o processo trava e é morto daqui
COM_LIMITE_DE_1_S = """
import sys
sys.path.insert(0, sys.argv[1])
import motor_cenarios as motor
motor.TRABALHO, motor.LIMITE_SEGUNDOS = sys.argv[2], 1
print(motor.rodar_conferencia("p3"))
"""


def limite_de_tempo():
    if os.name != "posix":
        print("  aprovado  limite de tempo: este sistema não tem o alarme (nada a provar)")
        return
    casos = (
        (LACO_QUE_ENGOLE, "um laço com \"except Exception\" não engole o limite"),
        (LACO_NO_TOPO, "um laço no topo do arquivo é avisado como laço sem fim"),
    )
    for codigo, nome in casos:
        with tempfile.TemporaryDirectory() as pasta:
            with open(os.path.join(pasta, "p3.py"), "w", encoding="utf-8") as f:
                f.write(codigo)
            try:
                saida = subprocess.run(
                    [sys.executable, "-c", COM_LIMITE_DE_1_S, os.path.join(RAIZ, "verificacoes"), pasta],
                    capture_output=True, text=True, timeout=20).stdout
            except subprocess.TimeoutExpired:
                saida = "travou"
        nota("procure um laço sem fim" in saida, "chamados: " + nome)


def main():
    etapa3_tipos()
    p3_por_segundo()
    limite_de_tempo()
    if falhas:
        print("\n%d item(ns) reprovado(s)." % len(falhas))
        return 1
    print("\nConferências: tudo aprovado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
