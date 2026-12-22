# -*- coding: utf-8 -*-
"""j3: cada nota do quadro com a cor do seu tipo (a legenda do Lab 1)."""
import os

from apoio import diagrama, linhas_de, tipo_da_cor

AQUI = os.path.dirname(os.path.abspath(__file__))
CERTO = {
    "n1": "ator", "n2": "comando", "n3": "regra", "n4": "evento", "n5": "regra", "n6": "evento", "n7": "regra",
    "n8": "resultado", "n9": "sistema externo", "n10": "sistema externo", "n11": "dúvida", "n12": "ator",
    "n13": "comando", "n14": "evento",
}


def conferir(caminho):
    original = diagrama(os.path.join(AQUI, "modelo.drawio"))
    meu = diagrama(caminho)
    legenda = [i for i in original if i.startswith("legenda_")]
    mexidas = [i for i in list(CERTO) + legenda
               if i not in meu or linhas_de(meu[i]["texto"]) != linhas_de(original[i]["texto"])]
    if mexidas or any(tipo_da_cor(meu[i]["estilo"]) != tipo_da_cor(original[i]["estilo"]) for i in legenda if i in meu):
        return [(False, "as notas e a legenda precisam continuar lá, com o mesmo texto; só a cor das notas muda "
                        "(make cenario c=j3 devolve o quadro)")]
    erradas = [i for i, tipo in CERTO.items() if tipo_da_cor(meu[i]["estilo"]) != tipo]
    r = [(True, "as notas e a legenda continuam lá")]
    if not erradas:
        return r + [(True, "as %d notas estão com a cor do seu tipo" % len(CERTO))]
    for i in erradas:
        r.append((False, "a cor não é a do tipo da nota \"%s\"" % " ".join(linhas_de(meu[i]["texto"]))))
    return r
