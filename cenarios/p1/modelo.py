# -*- coding: utf-8 -*-
"""
O caminho de uma transferência: o app pede, a API decide, o banco grava.

app_confirmar   roda no celular, quando o cliente toca em "Confirmar"
api_atender     roda em uma das 3 instâncias da API
"""
import uuid


def app_confirmar(pedido, enviar, novo_uuid=uuid.uuid4):
    """pedido: o formulário aberto na tela (origem, destino, valor). É o MESMO
    dicionário enquanto o cliente não começa outra transferência.
    enviar(solicitacao) manda para a API e devolve a resposta; se a resposta não
    chega a tempo, levanta TimeoutError (a API pode ter feito, ou não)."""
    for tentativa in range(3):
        solicitacao = dict(pedido, chave=str(novo_uuid()))
        try:
            return enviar(solicitacao)
        except TimeoutError:
            pass
    return {"situacao": "verificando"}


def api_atender(solicitacao, banco, memoria):
    """solicitacao: chave, origem, destino, valor.
    banco.transferir(chave, origem, destino, valor) é a função do banco (a do B5):
    grava uma vez por chave e devolve a resposta; a mesma chave com outros dados
    é recusada.
    memoria: um dicionário que só ESTA instância enxerga."""
    chave = str(uuid.uuid4())
    if solicitacao["chave"] in memoria:
        return memoria[solicitacao["chave"]]
    resposta = banco.transferir(chave, solicitacao["origem"], solicitacao["destino"], solicitacao["valor"])
    memoria[solicitacao["chave"]] = resposta
    return resposta
