# -*- coding: utf-8 -*-
"""s3: transferir 99,9% e consultar 99,95%, sem arrastar o que não é essencial."""
import itertools

from apoio import funcao, modulo

DISPONIBILIDADE = {
    "login": 0.9999, "api_transferencias": 0.9999, "api_consulta": 0.9999, "banco_primario": 0.9995,
    "replica_1": 0.999, "replica_2": 0.999, "enviador": 0.999, "provedor": 0.995,
}
COPIAS = {"banco_primario", "replica_1", "replica_2"}
# operação: (nome na tela, o que sempre precisa estar na rota, precisa de alguma cópia, meta)
OPERACOES = {
    "transferir": ("transferir", {"login", "api_transferencias", "banco_primario"}, False, 0.999),
    "consultar": ("consultar", {"login", "api_consulta"}, True, 0.9995),
    "guardar_aviso": ("guardar o aviso", {"banco_primario"}, False, 0.999),
}


def pct(x):
    return ("%.3f%%" % (x * 100)).replace(".", ",")


def conferir(caminho):
    m = modulo(caminho)
    rota = funcao(m, "rota")
    nomes = sorted(DISPONIBILIDADE)
    r = []
    for operacao, (rotulo, essenciais, copia, meta) in OPERACOES.items():
        total, pulou = 0.0, False
        for estado in itertools.product((True, False), repeat=len(nomes)):
            no_ar = {n for n, de_pe in zip(nomes, estado) if de_pe}
            chance = 1.0
            for n, de_pe in zip(nomes, estado):
                chance *= DISPONIBILIDADE[n] if de_pe else 1 - DISPONIBILIDADE[n]
            usa = rota(operacao, set(no_ar))
            if not usa or not set(usa) <= no_ar:
                continue
            if not essenciais <= set(usa) or (copia and not COPIAS & set(usa)):
                pulou = True
                continue
            total += chance
        if pulou:
            r.append((False, "%s: há rota que deixa de passar pelo que não pode faltar" % rotulo))
        else:
            r.append((total >= meta, "%s: %s de disponibilidade (meta %s)" % (rotulo, pct(total), pct(meta))))
    return r
