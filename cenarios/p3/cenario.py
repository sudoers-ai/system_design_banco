# -*- coding: utf-8 -*-
"""p3: o provedor cai e a transferência segue; nenhum aviso se perde nem repete."""
import itertools

from apoio import funcao, modulo

POR_SEGUNDO = 200          # transferências por segundo, no pico da ficha
LIMITE = 500               # contrato do provedor
FORA_DO_AR = (5, 65)       # do segundo 5 ao 65
FIM_DOS_PEDIDOS = 90
PRAZO = 600                # segundos para zerar a fila depois que o provedor volta


class Fila:
    def __init__(self):
        self.itens, self.numero = {}, 0

    def adicionar(self, aviso):
        self.numero += 1
        aviso["_n"] = self.numero
        self.itens[self.numero] = aviso

    def pendentes(self, limite=None):
        return list(itertools.islice(self.itens.values(), limite))

    def marcar_enviado(self, aviso):
        self.itens.pop(aviso.get("_n"), None)


class Provedor:
    def __init__(self):
        self.agora, self.chamadas, self.maximo, self.total = 0, 0, 0, 0
        self.aceitos = {}

    def no_segundo(self, agora):
        self.agora, self.chamadas = agora, 0

    def enviar(self, aviso):
        self.chamadas += 1
        self.total += 1
        self.maximo = max(self.maximo, self.chamadas)
        if FORA_DO_AR[0] <= self.agora < FORA_DO_AR[1]:
            raise ConnectionError("provedor fora do ar")
        if self.chamadas > LIMITE or self.total % 997 == 0:
            return False
        chave = (aviso.get("transferencia"), aviso.get("para"))
        self.aceitos[chave] = self.aceitos.get(chave, 0) + 1
        return True


def transferencia(n):
    return {"id": n, "valor": 150.0,
            "origem": {"cliente": "c%d-o" % n, "nome": "Helena Prado Siqueira", "cpf": "111.222.333-44",
                       "conta": "0001-98765", "saldo": 7321.09},
            "destino": {"cliente": "c%d-d" % n, "nome": "Igor Matias Fontoura", "cpf": "555.666.777-88",
                        "conta": "0001-45678", "saldo": 88.40}}


def texto_certo(aviso, quem, primeiro, inicial, proibidos):
    texto = str(aviso.get("texto"))
    return (aviso.get("para") == quem and ("150,00" in texto or "150.00" in texto)
            and primeiro in texto and ("%s %s" % (primeiro, inicial)) in texto
            and not any(p in texto for p in proibidos))


def conferir(caminho):
    m = modulo(caminho)
    montar = funcao(m, "montar_avisos")
    confirmar, despachar = funcao(m, "confirmar_transferencia"), funcao(m, "despachar")
    r = []

    avisos = list(montar(transferencia(1)))
    ok = len(avisos) == 2 and texto_certo(
        avisos[0], "c1-o", "Igor", "F", ["Matias", "Fontoura", "555", "666", "7321", "7.321", "45678", "88,40"]
    ) and texto_certo(
        avisos[1], "c1-d", "Helena", "S", ["Prado", "Siqueira", "111.222", "333-44", "98765", "7321", "7.321"])
    r.append((ok, "cada aviso tem o valor, o primeiro nome e a inicial da outra pessoa, e nada mais"))

    fila, provedor, proximo = Fila(), Provedor(), itertools.count(1)
    bem, total, zerou = True, 0, None
    for agora in range(FORA_DO_AR[1] + PRAZO):
        provedor.no_segundo(agora)
        if agora < FIM_DOS_PEDIDOS:
            for _ in range(POR_SEGUNDO):
                try:
                    bem = confirmar(transferencia(next(proximo)), provedor, fila).get("situacao") == "confirmada" and bem
                except ConnectionError:
                    bem = False
                total += 1
        sincronas = provedor.chamadas
        provedor.no_segundo(agora)
        try:
            despachar(fila, provedor, agora)
        except ConnectionError:
            pass
        provedor.maximo = max(provedor.maximo, sincronas)
        if agora >= FIM_DOS_PEDIDOS and not fila.itens:
            zerou = agora
            break

    r.append((bem, "com o provedor fora do ar, a transferência é respondida como confirmada"))
    entregues = len(provedor.aceitos)
    r.append((entregues == total * 2,
              "nenhum aviso se perdeu (%d de %d entregues)" % (entregues, total * 2)))
    r.append((all(v == 1 for v in provedor.aceitos.values()), "nenhum aviso chegou repetido"))
    r.append((provedor.maximo <= LIMITE,
              "nunca mais de %d envios no mesmo segundo (o máximo foi %d)" % (LIMITE, provedor.maximo)))
    r.append((zerou is not None, "a fila zerou em até %d minutos depois que o provedor voltou" % (PRAZO // 60)))
    return r
