# -*- coding: utf-8 -*-
"""p1: uma chave por pedido, do app até o banco, mesmo com várias instâncias."""
from apoio import funcao, modulo

PEDIDO = {"origem": "0001-1111", "destino": "0001-2222", "valor": 150.0}


class Banco:
    """A função do banco: grava uma vez por chave; a mesma chave com outros dados é recusada."""

    def __init__(self):
        self.feitas = {}

    def transferir(self, chave, origem, destino, valor):
        dados = (origem, destino, valor)
        if chave in self.feitas:
            numero, antigos = self.feitas[chave]
            if antigos != dados:
                return {"situacao": "recusada", "motivo": "chave já usada com outros dados"}
        else:
            numero = len(self.feitas) + 1
            self.feitas[chave] = (numero, dados)
        return {"situacao": "confirmada", "transferencia": numero}


class Api:
    """3 instâncias atrás de um balanceador que distribui um pedido para cada uma."""

    def __init__(self, atender):
        self.atender, self.banco = atender, Banco()
        self.memorias, self.proxima = [{}, {}, {}], 0

    def __call__(self, solicitacao, instancia=None):
        if instancia is None:
            instancia, self.proxima = self.proxima % 3, self.proxima + 1
        return self.atender(dict(solicitacao), self.banco, self.memorias[instancia])


def conferir(caminho):
    m = modulo(caminho)
    app, atender = funcao(m, "app_confirmar"), funcao(m, "api_atender")
    r = []

    api, pedido = Api(atender), dict(PEDIDO)
    a, b = app(pedido, api), app(pedido, api)
    r.append((len(api.banco.feitas) == 1 and a == b and a.get("situacao") == "confirmada",
              "dois toques no botão, na mesma tela: uma transferência e a mesma resposta"))

    api, pedido, perdidas = Api(atender), dict(PEDIDO), [1]

    def rede_ruim(solicitacao):
        resposta = api(solicitacao)
        if perdidas:
            perdidas.pop()
            raise TimeoutError("a resposta não voltou")
        return resposta

    a = app(pedido, rede_ruim)
    r.append((len(api.banco.feitas) == 1 and a.get("situacao") == "confirmada",
              "a resposta se perdeu e o app tentou de novo: uma transferência, confirmada"))

    api = Api(atender)
    mesma = dict(PEDIDO, chave="c-1")
    respostas = [api(mesma, instancia=i) for i in (0, 1, 2, 0)]
    r.append((len(api.banco.feitas) == 1 and all(x == respostas[0] for x in respostas),
              "o mesmo pedido em instâncias diferentes: uma transferência e a mesma resposta"))

    api = Api(atender)
    api(dict(PEDIDO, chave="c-2"), instancia=0)
    outras = [api(dict(PEDIDO, chave="c-2", valor=900.0), instancia=i) for i in (0, 1)]
    r.append((len(api.banco.feitas) == 1 and all(x.get("situacao") != "confirmada" for x in outras),
              "a mesma chave com outro valor não é respondida como confirmada"))

    api = Api(atender)
    a, b = app(dict(PEDIDO), api), app(dict(PEDIDO), api)
    r.append((len(api.banco.feitas) == 2 and a.get("transferencia") != b.get("transferencia"),
              "duas transferências de propósito, iguais em tudo: continuam duas"))
    return r
