# -*- coding: utf-8 -*-
"""s1: distribuir as consultas sem atraso demais, sem sobrecarga e com uma réplica fora."""
from apoio import funcao, modulo

PICO = 4000
FIXOS = {"CAPACIDADE_PRIMARIO": 1500, "CAPACIDADE_REPLICA": 1200, "ATRASO_MAXIMO": 5, "MAXIMO_DE_REPLICAS": 6}


def um_segundo(escolher, replicas, fora=(), atrasadas=()):
    """Roda um segundo de pico. Devolve (atendidas, recusadas, problemas)."""
    estado = {"primario": {"no_ar": True, "carga": 0}}
    for i in range(1, replicas + 1):
        nome = "replica%d" % i
        estado[nome] = {"no_ar": i not in fora, "carga": 0, "atraso": 30.0 if i in atrasadas else 0.2 + i / 10}
    atendidas, recusadas, problemas = 0, 0, set()
    for n in range(PICO):
        copia = {k: dict(v) for k, v in estado.items()}
        quem = escolher({"cliente": n}, copia)
        if quem is None:
            recusadas += 1
            continue
        if quem not in estado:
            problemas.add("consulta mandada para quem não existe (%s)" % quem)
            continue
        alvo = estado[quem]
        alvo["carga"] += 1
        atendidas += 1
        if not alvo["no_ar"]:
            problemas.add("consulta mandada para quem está fora do ar")
        if alvo.get("atraso", 0) > FIXOS["ATRASO_MAXIMO"]:
            problemas.add("resposta vinda de réplica com mais de 5 s de atraso")
        limite = FIXOS["CAPACIDADE_PRIMARIO" if quem == "primario" else "CAPACIDADE_REPLICA"]
        if alvo["carga"] > limite:
            problemas.add("%s recebeu mais do que aguenta" % ("o primário" if quem == "primario" else "uma réplica"))
    return atendidas, recusadas, problemas


def conferir(caminho):
    m = modulo(caminho)
    escolher = funcao(m, "escolher")
    if any(getattr(m, n, None) != v for n, v in FIXOS.items()):
        return [(False, "as premissas do alto do arquivo mudaram: o que se escolhe é REPLICAS e a função")]
    replicas = getattr(m, "REPLICAS", None)
    if not isinstance(replicas, int) or not 1 <= replicas <= FIXOS["MAXIMO_DE_REPLICAS"]:
        return [(False, "REPLICAS precisa ser um número de 1 a %d" % FIXOS["MAXIMO_DE_REPLICAS"])]
    r = [(True, "%d réplica(s), dentro do orçamento" % replicas)]

    def caso(nome, fora=(), atrasadas=(), precisa=PICO):
        atendidas, _, problemas = um_segundo(escolher, replicas, fora, atrasadas)
        if problemas:
            return (False, "%s: %s" % (nome, "; ".join(sorted(problemas))))
        if atendidas < precisa:
            return (False, "%s: só %d de %d consultas atendidas" % (nome, atendidas, precisa))
        return (True, "%s: %d consultas atendidas, sem atraso nem sobrecarga" % (nome, atendidas))

    todas = tuple(range(1, replicas + 1))
    r.append(caso("tudo no ar"))
    piores = [caso("com a réplica %d fora" % i, fora=(i,)) for i in todas]
    r.append(next((x for x in piores if not x[0]), (True, "com qualquer réplica fora, todas as consultas atendidas")))
    piores = [caso("com a réplica %d atrasada" % i, atrasadas=(i,)) for i in todas]
    r.append(next((x for x in piores if not x[0]), (True, "com qualquer réplica atrasada, ela não responde")))
    r.append(caso("com todas as réplicas atrasadas", atrasadas=todas, precisa=FIXOS["CAPACIDADE_PRIMARIO"]))
    r.append(caso("com todas as réplicas fora", fora=todas, precisa=FIXOS["CAPACIDADE_PRIMARIO"]))
    return r
