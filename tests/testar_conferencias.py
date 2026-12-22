# -*- coding: utf-8 -*-
"""
As conferências não aprovam o que não foi feito (quem mantém; sem rede, sem soluções).

    python3 tests/testar_conferencias.py

Cada caso monta, numa pasta temporária, um trabalho de mentira feito só para
enganar a conferência. A sua entregas/meu não é tocada.
"""
import contextlib
import io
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


# ------------------------------------------------------------------ etapa 8 e status: linhas de tabela
def sequencias_com_passos(linha):
    """O modelo das sequências com os 6 passos do fluxo principal trocados por `linha`."""
    t = ler("templates/sequencias.md")
    passos = "\n".join(linha % n for n in range(1, 7))
    return re.sub(r"(?s)\| 1 \| App Sudoers .*?\n(?=\n)", lambda _: passos + "\n", t, count=1)


def sem_cair(chamada):
    """(resultado, saída) da chamada; o resultado é None se o programa caiu."""
    saida = io.StringIO()
    try:
        with contextlib.redirect_stdout(saida):
            return chamada(), saida.getvalue()
    except Exception:  # noqa: BLE001
        return None, saida.getvalue()


def linhas_de_tabela():
    nota(trilha.tabela("| a | b |\n|---|---|\n| x | y\n| z | (preencha)") == [["x", "y"], ["z", "(preencha)"]],
         "tabela: a linha sem a barra no fim mantém a última célula")
    nota(trilha.tabela("| a | b |\n|---|---|\n| x | y\\|\n| z | w |") == [["x", "y\\|"], ["z", "w"]],
         "tabela: a barra escapada no fim é texto da célula")

    with recem_criada():
        escrever("lab2/sequencias.md",
                 sequencias_com_passos("| %d | App Sudoers | API | pedir | HTTPS | dados | rede"))
        itens, _ = sem_cair(trilha.etapa8)
        nota(bool(itens) and passou(itens, "o fluxo principal com pelo menos 6 passos (há 6)"),
             "etapa 8: passos sem a barra no fim são lidos")

    with recem_criada():
        escrever("lab2/sequencias.md", sequencias_com_passos("| %d | App Sudoers"))
        codigo, saida = sem_cair(lambda: trilha.conferir(8))
        nota(codigo == 1 and "ainda não" in saida, "etapa 8: linha com colunas faltando vira item reprovado")
        codigo, saida = sem_cair(trilha.status)
        nota(codigo == 0 and "etapa 11" in saida, "status: a linha com colunas faltando não derruba a lista")


# ------------------------------------------------------------------ o texto do modelo não é trabalho
FRASE = "Frase escrita por quem estuda, com o seu motivo."
SECOES_DO_ADR = ("Resumo para o negócio", "Contexto", "Decisão", "Justificativa", "Consequências",
                 "Condições de revisão")


def adr_preenchido(so_apagado=None):
    """O modelo do ADR todo respondido; na seção `so_apagado`, os "(preencha)" são só apagados."""
    t = ler("templates/adr.md")
    t = re.sub(r"(?m)^# ADR-000.*$", "# ADR-001 — Separar os contextos", t)
    t = t.replace("proposto / aceito / substituído por ADR-NNN / descontinuado", "aceito")
    partes = re.split(r"(?m)^(?=## )", t)
    partes[0] = re.sub(r"\(preencha[^)]*\)", "R8", partes[0])
    for i, parte in enumerate(partes[1:], 1):
        resposta = "" if parte.splitlines()[0][3:] == so_apagado else FRASE
        partes[i] = parte.replace("(preencha)", resposta)
    return "".join(partes)


def sequencias_preenchidas(estado_final):
    """O modelo das sequências respondido; no lugar do "(preencha)" do estado final, `estado_final`."""
    t = ler("templates/sequencias.md")
    t = t.replace("o que o cliente vê. (preencha)", "o que o cliente vê. " + estado_final)
    return re.sub(r"\(preencha[^)]*\)", "texto", t)


def texto_do_modelo_na_etapa(n, rel, texto, comeco):
    with recem_criada():
        escrever(rel, texto)
        return passou(getattr(trilha, "etapa%d" % n)(), comeco)


def modelo_nao_conta():
    adr = "adr/ADR-001-fronteiras-dos-contextos.md"
    with recem_criada():
        escrever(adr, adr_preenchido())
        nota(trilha.adr_completo(os.path.basename(adr)), "ADR: o modelo respondido está completo")
        for secao in SECOES_DO_ADR:
            escrever(adr, adr_preenchido(secao))
            nota(not trilha.adr_completo(os.path.basename(adr)),
                 "ADR: a seção \"%s\" só com o texto do modelo não conta" % secao)

    item = "o ADR-001 tem contexto"
    nota(texto_do_modelo_na_etapa(3, adr, adr_preenchido(), item), "etapa 3: o ADR respondido passa")
    for secao in ("Contexto", "Decisão"):
        nota(not texto_do_modelo_na_etapa(3, adr, adr_preenchido(secao), item),
             "etapa 3: \"%s\" só com o texto do modelo não passa" % secao)

    seq, item = "lab2/sequencias.md", "um cenário de falha"
    apagado = sequencias_preenchidas("")
    reescrito = apagado.replace("quantos avisos,\no que", "quantos avisos, o\nque")
    for texto, esperado, nome in (
            (apagado, False, "o estado final só com o texto do modelo não passa"),
            (reescrito, False, "o texto do modelo quebrado em outra linha também não passa"),
            (sequencias_preenchidas("1 débito e 2 avisos."), True, "o estado final na mesma linha passa"),
            (sequencias_preenchidas("\n1 débito e 2 avisos."), True, "o estado final na linha de baixo passa")):
        nota(texto_do_modelo_na_etapa(8, seq, texto, item) == esperado, "etapa 8: " + nome)

    modelo = re.sub(r"\(preencha[^)]*\)", "", ler("templates/apresentacao.md"))
    for palavras, esperado, nome in (
            (0, False, "o modelo sem os \"(preencha)\" não é a defesa"),
            (149, False, "149 palavras próprias ainda não bastam"),
            (150, True, "150 palavras próprias passam")):
        texto = modelo + "\n" + " ".join("defesa%d" % i for i in range(palavras)) + "\n"
        nota(texto_do_modelo_na_etapa(11, "banca/apresentacao.md", texto, "o roteiro tem a defesa") == esperado,
             "etapa 11: " + nome)


def contagem_da_defesa():
    with recem_criada():
        nota(any(texto.endswith("(há 0)") for _, texto in trilha.etapa11()),
             "etapa 11: o modelo intocado tem 0 palavras próprias")


def main():
    etapa3_tipos()
    p3_por_segundo()
    limite_de_tempo()
    linhas_de_tabela()
    modelo_nao_conta()
    contagem_da_defesa()
    if falhas:
        print("\n%d item(ns) reprovado(s)." % len(falhas))
        return 1
    print("\nConferências: tudo aprovado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
