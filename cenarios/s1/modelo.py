# -*- coding: utf-8 -*-
"""
Para onde vai cada consulta de saldo e extrato.

Premissas do time de Plataforma (números didáticos):
"""
CAPACIDADE_PRIMARIO = 1500     # consultas/s que o primário aguenta além de gravar
CAPACIDADE_REPLICA = 1200      # consultas/s de cada réplica
ATRASO_MAXIMO = 5              # segundos (RNF-I4)
MAXIMO_DE_REPLICAS = 6         # o orçamento

# quantas réplicas de leitura o banco vai ter (elas se chamam replica1, replica2, ...)
REPLICAS = 1


def escolher(leitura, estado):
    """Chamada a cada consulta. Devolve o nome de quem responde
    ("primario", "replica1", ...) ou None para recusar (o app tenta de novo).

    estado: {"primario": {"no_ar": True, "carga": 0},
             "replica1": {"no_ar": True, "carga": 0, "atraso": 0.4}, ...}
    carga é quantas consultas cada um já recebeu neste segundo."""
    return "replica1"
