# -*- coding: utf-8 -*-
"""j1: completar o C4 de containers (tecnologia, protocolo cifrado e dono do banco)."""
import os
import re

from apoio import diagrama, linhas_de, titulo_da_caixa

AQUI = os.path.dirname(os.path.abspath(__file__))
CAIXAS = ["app", "api", "enviador", "banco", "login", "provedor"]
CONTAINERS = ["app", "api", "enviador", "banco"]
SETAS = ["r1", "r2", "r3", "r4", "r5"]


def nome_da_relacao(original, s):
    return "a seta de %s para %s" % (titulo_da_caixa(original[original[s]["origem"]]),
                                     titulo_da_caixa(original[original[s]["destino"]]))


def conferir(caminho):
    original = diagrama(os.path.join(AQUI, "modelo.drawio"))
    meu = diagrama(caminho)
    r = []

    sumiu = [x for x in CAIXAS + SETAS if x not in meu]
    mudou = [x for x in SETAS if x in meu and
             (meu[x]["origem"], meu[x]["destino"]) != (original[x]["origem"], original[x]["destino"])]
    renomeou = [x for x in CAIXAS if x in meu and titulo_da_caixa(meu[x]) != titulo_da_caixa(original[x])]
    if sumiu or mudou or renomeou:
        return [(False, "as caixas e as setas do rascunho precisam continuar lá, ligadas do mesmo jeito e com "
                        "o mesmo nome (make cenario c=j1 devolve o rascunho)")]
    r.append((True, "as caixas e as setas continuam as do rascunho"))

    for x in CONTAINERS:
        texto = " ".join(linhas_de(meu[x]["texto"]))
        achado = re.search(r"\[\s*Container\s*:\s*([^\]]+)\]", texto, re.I)
        if not achado or achado.group(1).strip().lower() in ("", "tecnologia", "preencha"):
            r.append((False, "%s: falta a tecnologia, como em [Container: ...]" % titulo_da_caixa(meu[x])))
    for x in SETAS:
        texto = " ".join(linhas_de(meu[x]["texto"]))
        achado = re.search(r"^(.*?)\[([^\]]+)\]", texto)
        oque = achado.group(1).split() if achado else []
        protocolo = achado.group(2).strip().upper() if achado else ""
        if len(oque) < 2 or protocolo in ("", "PROTOCOLO"):
            r.append((False, "%s precisa dizer o quê e [protocolo]" % nome_da_relacao(original, x)))
            continue
        destino = original[x]["destino"]
        if destino == "banco":
            if "SQL" not in protocolo or "TLS" not in protocolo:
                r.append((False, "%s: o banco fala SQL, e o tráfego é cifrado (TLS)" % nome_da_relacao(original, x)))
        elif "HTTPS" not in protocolo:
            r.append((False, "%s: esse tráfego é HTTP, e precisa ser cifrado (HTTPS)" % nome_da_relacao(original, x)))

    dono = next((l.split(":", 1)[1].strip() for l in linhas_de(meu["banco"]["texto"])
                 if l.lower().startswith("dono:")), "")
    if dono.lower().rstrip(".") != "api de transferências":
        r.append((False, "o banco: a linha \"Dono:\" precisa dizer, pelo nome, o container que decide a transferência"))
    if all(ok for ok, _ in r):
        r += [(True, "todo container tem tecnologia"), (True, "toda seta diz o quê e o protocolo, cifrado"),
              (True, "o banco tem dono")]
    return r
