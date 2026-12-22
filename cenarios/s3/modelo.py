# -*- coding: utf-8 -*-
"""
O que cada operação usa para funcionar.

Os componentes e a chance de cada um estar de pé (números didáticos):
"""
DISPONIBILIDADE = {
    "login": 0.9999,
    "api_transferencias": 0.9999,
    "api_consulta": 0.9999,
    "banco_primario": 0.9995,      # já com o failover do s2
    "replica_1": 0.999,
    "replica_2": 0.999,
    "enviador": 0.999,
    "provedor": 0.995,
}


def rota(operacao, no_ar):
    """operacao: "transferir", "consultar" (saldo e extrato) ou "guardar_aviso"
    (anotar o aviso para ser enviado). no_ar: o conjunto do que está de pé agora.

    Devolva a lista dos componentes que vai usar, ou None se não dá para atender."""
    if operacao == "transferir":
        precisa = ["login", "api_transferencias", "banco_primario", "enviador", "provedor"]
    elif operacao == "consultar":
        precisa = ["login", "api_transferencias", "banco_primario"]
    else:
        precisa = ["provedor"]
    if all(c in no_ar for c in precisa):
        return precisa
    return None
