# -*- coding: utf-8 -*-
"""j2: as contas de capacidade batem com a ficha."""
from apoio import modulo

FICHA = {
    "TRANSFERENCIAS_POR_DIA": 1728000, "SEGUNDOS_NO_DIA": 86400, "PICO_EM_RELACAO_A_MEDIA": 10,
    "CONSULTAS_POR_TRANSFERENCIA": 20, "AVISOS_POR_TRANSFERENCIA": 2, "LANCAMENTOS_POR_TRANSFERENCIA": 2,
    "BYTES_POR_LANCAMENTO": 300, "LIMITE_DO_PROVEDOR_POR_SEGUNDO": 500, "MINUTOS_NO_MES": 43200,
}
CONTAS = [
    ("media_por_segundo", 20), ("pico_por_segundo", 200), ("consultas_por_segundo_no_pico", 4000),
    ("avisos_por_segundo_no_pico", 400), ("gigabytes_por_ano", 378.4),
    ("minutos_fora_por_mes_transferir", 43.2), ("minutos_fora_por_mes_consultar", 21.6),
    ("avisos_por_segundo_no_pico_10x", 4000), ("provedor_aguenta_o_pico_de_hoje", True),
    ("provedor_aguenta_o_pico_10x", False), ("avisos_parados_apos_1h_de_pico_10x", 12600000),
]


def conferir(caminho):
    m = modulo(caminho)
    mexidos = [n for n, v in FICHA.items() if getattr(m, n, None) != v]
    if mexidos:
        return [(False, "os números da ficha mudaram no arquivo (%s): o que se corrige são as contas" % ", ".join(mexidos))]
    r = [(True, "os números da ficha continuam os mesmos")]
    for nome, certo in CONTAS:
        valor = getattr(m, nome, None)
        if isinstance(certo, bool):
            ok = valor is certo
        else:
            ok = isinstance(valor, (int, float)) and not isinstance(valor, bool) and abs(valor - certo) <= certo * 0.01
        r.append((ok, "%s %s" % (nome, "bate" if ok else "não bate: deu %s" % valor)))
    return r
