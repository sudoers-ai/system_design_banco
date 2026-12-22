# -*- coding: utf-8 -*-
"""
Os avisos de uma transferência.

provedor.enviar(aviso)   devolve True se aceitou e False se recusou; fora do ar,
                         levanta ConnectionError. O contrato é de 500 por segundo
                         e ele NÃO percebe aviso repetido.
fila                     uma tabela de avisos, gravada no banco:
                           fila.adicionar(aviso)
                           fila.pendentes(limite=None) -> os não enviados, do mais antigo
                           fila.marcar_enviado(aviso)
"""


def reais(valor):
    return ("%.2f" % valor).replace(".", ",")


def montar_avisos(transferencia):
    """transferencia: id, valor, origem e destino (cliente, nome, cpf, conta, saldo)."""
    o, d = transferencia["origem"], transferencia["destino"]
    return [
        {"para": o["cliente"], "transferencia": transferencia["id"],
         "texto": "Você enviou R$ %s para %s (CPF %s). Seu saldo: R$ %s" % (
             reais(transferencia["valor"]), d["nome"], d["cpf"], reais(o["saldo"]))},
        {"para": d["cliente"], "transferencia": transferencia["id"],
         "texto": "Você recebeu R$ %s de %s, conta %s" % (
             reais(transferencia["valor"]), o["nome"], o["conta"])},
    ]


def confirmar_transferencia(transferencia, provedor, fila):
    """Roda depois de o banco confirmar. Devolve a resposta para o app."""
    for aviso in montar_avisos(transferencia):
        provedor.enviar(aviso)
    return {"situacao": "confirmada"}


def despachar(fila, provedor, agora):
    """Roda uma vez por segundo, num processo à parte. agora: o segundo atual."""
    for aviso in fila.pendentes():
        fila.marcar_enviado(aviso)
        provedor.enviar(aviso)
