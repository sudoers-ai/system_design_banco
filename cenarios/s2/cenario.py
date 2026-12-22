# -*- coding: utf-8 -*-
"""s2: nada confirmado se perde com uma máquina ou uma zona fora, e a escrita não para."""
import itertools
import re

from apoio import funcao, modulo


def ler_plano(m):
    plano = getattr(m, "PLANO", None)
    try:
        standbys = [(str(s["nome"]), str(s["zona"]).upper()) for s in plano["standbys"]]
        k = plano["confirmacoes"]
    except (TypeError, KeyError):
        return None
    if (not 1 <= len(standbys) <= 3 or len({n for n, _ in standbys}) != len(standbys)
            or any(not re.match(r"^[ABC]$", z) for _, z in standbys)
            or not isinstance(k, int) or not 0 <= k <= len(standbys)):
        return None
    return standbys, k


def conferir(caminho):
    m = modulo(caminho)
    promover = funcao(m, "promover")
    plano = ler_plano(m)
    if not plano:
        return [(False, "o PLANO precisa ter de 1 a 3 standbys com nomes diferentes, zonas A, B ou C e "
                        "confirmacoes de 0 ao número de standbys")]
    standbys, k = plano
    zona = dict(standbys)
    nomes = [n for n, _ in standbys]
    # quem pode ter confirmado: quaisquer k standbys (o pior caso é o que interessa)
    quem_confirmou = [set(c) for c in itertools.combinations(nomes, k)]

    quedas = [("o primário", True, set())]
    quedas += [("o %s" % n, False, {n}) for n in nomes]
    perdas_maquina = []
    perdas_zona = []
    promocao_ruim = []
    for letra in "ABC":
        quedas.append(("a zona %s" % letra, letra == "A", {n for n, z in standbys if z == letra}))

    for nome_queda, primario_caiu, mortos in quedas:
        if not primario_caiu:
            continue                      # o primário segue com tudo
        lista = perdas_zona if nome_queda.startswith("a zona") else perdas_maquina
        vivos = [n for n in nomes if n not in mortos]
        for confirmaram in quem_confirmou:
            if not confirmaram - mortos:
                lista.append(nome_queda)
                continue
            for ordem in itertools.permutations(vivos):
                lidos = [{"nome": n, "zona": zona[n], "posicao": 100 if n in confirmaram else 90} for n in ordem]
                escolhido = promover(lidos)
                if escolhido not in vivos or escolhido not in confirmaram:
                    promocao_ruim.append(nome_queda)

    travadas = [n for n in nomes if len(nomes) - 1 < k]
    r = [(not perdas_maquina, "caindo uma máquina qualquer, nada confirmado se perde"),
         (not perdas_zona, "caindo uma zona inteira, nada confirmado se perde"),
         (not travadas, "com um standby fora, as transferências continuam sendo confirmadas")]
    if perdas_maquina or perdas_zona:
        r.append((False, "o escolhido para assumir tem tudo o que foi confirmado (antes, garanta que alguém tenha)"))
    else:
        r.append((not promocao_ruim, "o escolhido para assumir tem tudo o que foi confirmado"))
    return r
