# -*- coding: utf-8 -*-
"""
A API de transferências e a consulta da situação pela chave.

banco      o banco financeiro (o do B5):
             banco.transferir(chave, origem, destino, valor) -> resposta
                 {"situacao": "confirmada", "transferencia": n}
                 {"situacao": "recusada", "motivo": "..."}   e nada fica gravado
             banco.buscar(chave)   -> a transferência gravada (origem, destino, valor) ou None
             banco.titular(conta)  -> o cliente dono da conta
registro   uma tabela de solicitações que todas as instâncias enxergam:
             registro.gravar(chave, cliente, situacao, motivo=None)
             registro.ler(chave)   -> {"cliente", "situacao", "motivo"} ou None

Qualquer instância pode cair no meio de um pedido.
"""


def atender(solicitacao, banco, registro):
    """solicitacao: chave, cliente, origem, destino, valor."""
    resposta = banco.transferir(solicitacao["chave"], solicitacao["origem"],
                                solicitacao["destino"], solicitacao["valor"])
    if resposta["situacao"] == "confirmada":
        registro.gravar(solicitacao["chave"], solicitacao["cliente"], "confirmada")
    return resposta


def situacao(chave, cliente, banco, registro):
    """O que o app (e o atendimento) pergunta depois de não receber resposta.
    Respostas: {"situacao": "confirmada"}, {"situacao": "recusada", "motivo": "..."}
    ou {"situacao": "nao_recebida"}."""
    linha = registro.ler(chave)
    if linha is None:
        return {"situacao": "nao_recebida"}
    return {"situacao": linha["situacao"], "motivo": linha["motivo"]}
