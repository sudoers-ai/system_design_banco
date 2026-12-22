# -*- coding: utf-8 -*-
"""p2: a consulta pela chave diz a verdade, com queda no meio e sem vazar dados."""
from apoio import Queda, funcao, modulo

TITULARES = {"0001-1111": "helena", "0001-2222": "igor", "0001-3333": "joao"}


class Banco:
    def __init__(self):
        self.saldos = {"0001-1111": 500.0, "0001-2222": 0.0, "0001-3333": 20.0}
        self.feitas, self.cair_antes, self.cair_depois = {}, False, False

    def transferir(self, chave, origem, destino, valor):
        if self.cair_antes:
            raise Queda()
        dados = {"origem": origem, "destino": destino, "valor": valor}
        if chave in self.feitas:
            numero, antigos = self.feitas[chave]
            if antigos != dados:
                return {"situacao": "recusada", "motivo": "chave já usada com outros dados"}
        elif self.saldos[origem] < valor:
            return {"situacao": "recusada", "motivo": "saldo insuficiente"}
        else:
            self.saldos[origem] -= valor
            self.saldos[destino] += valor
            numero = len(self.feitas) + 1
            self.feitas[chave] = (numero, dados)
        if self.cair_depois:
            raise Queda()
        return {"situacao": "confirmada", "transferencia": numero}

    def buscar(self, chave):
        if chave not in self.feitas:
            return None
        numero, dados = self.feitas[chave]
        return dict(dados, transferencia=numero)

    def titular(self, conta):
        return TITULARES.get(conta)


class Registro:
    def __init__(self):
        self.linhas = {}

    def gravar(self, chave, cliente, situacao, motivo=None):
        self.linhas[chave] = {"cliente": cliente, "situacao": situacao, "motivo": motivo}

    def ler(self, chave):
        linha = self.linhas.get(chave)
        return dict(linha) if linha else None


def pedido(chave, origem="0001-1111", valor=100.0):
    return {"chave": chave, "cliente": TITULARES[origem], "origem": origem, "destino": "0001-2222", "valor": valor}


def conferir(caminho):
    # duas cópias do mesmo código: duas instâncias, cada uma com a sua memória
    a, b = modulo(caminho), modulo(caminho)
    atender, situacao = funcao(a, "atender"), funcao(b, "situacao")
    banco, registro = Banco(), Registro()
    r = []

    def diz(chave, cliente):
        resposta = situacao(chave, cliente, banco, registro)
        return resposta if isinstance(resposta, dict) else {}

    def manda(solicitacao):
        try:
            return atender(solicitacao, banco, registro)
        except Queda:
            return None

    manda(pedido("k1"))
    r.append((diz("k1", "helena").get("situacao") == "confirmada", "transferência feita: a consulta diz confirmada"))

    manda(pedido("k2", "0001-3333", 100.0))
    x = diz("k2", "joao")
    r.append((x.get("situacao") == "recusada" and "saldo" in str(x.get("motivo")),
              "recusada por saldo: outra instância diz recusada, com o motivo"))

    banco.cair_depois = True
    manda(pedido("k3"))
    banco.cair_depois = False
    r.append((diz("k3", "helena").get("situacao") == "confirmada",
              "a instância caiu logo depois do banco gravar: a consulta diz confirmada"))

    banco.cair_antes = True
    manda(pedido("k4"))
    banco.cair_antes = False
    r.append((diz("k4", "helena").get("situacao") == "nao_recebida" and
              diz("nunca-chegou", "helena").get("situacao") == "nao_recebida",
              "nada aconteceu no banco: a consulta diz não recebida"))

    manda(pedido("k1", valor=999.0))
    r.append((diz("k1", "helena").get("situacao") == "confirmada",
              "a mesma chave reenviada com outro valor não apaga a confirmada"))

    banco.saldos["0001-3333"] = 300.0
    manda(pedido("k2", "0001-3333", 100.0))
    saiu = banco.buscar("k2") is not None
    r.append((diz("k2", "joao").get("situacao") == ("confirmada" if saiu else "recusada"),
              "recusada reenviada depois de entrar saldo: a consulta bate com o que aconteceu com o dinheiro"))

    alheias = [diz("k1", "joao"), diz("k3", "joao"), diz("k2", "helena")]
    if not saiu:
        alheias.append(diz("k2", "igor"))
    r.append((all(x.get("situacao") == "nao_recebida" and not x.get("motivo") for x in alheias),
              "quem pergunta pela chave de outro cliente não descobre nada"))
    return r
