# -*- coding: utf-8 -*-
"""
O plano de cópias do banco financeiro.

O primário fica na zona A. Cada standby é uma cópia em outra máquina, numa das
zonas A, B ou C (uma zona é um prédio com energia e rede próprias).

confirmacoes: quantos standbys precisam ter gravado a transferência antes de o
banco responder "confirmada" (0 = não espera ninguém). Vale QUAIS responderem
primeiro, e os mais próximos do primário costumam responder antes.
"""

PLANO = {
    "standbys": [{"nome": "standby1", "zona": "A"}],   # no máximo 3
    "confirmacoes": 0,
}


def promover(sobreviventes):
    """O primário morreu. sobreviventes: os standbys que continuam de pé, em
    qualquer ordem, cada um com "nome", "zona" e "posicao" (até onde do log ele
    recebeu). Devolve o nome do novo primário."""
    return sobreviventes[0]["nome"]
