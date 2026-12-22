# -*- coding: utf-8 -*-
"""O que os chamados (cenarios/<c>/cenario.py) usam. Só biblioteca padrão."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import celulas_drawio, linhas_de, tipo_da_cor  # noqa: E402,F401


class Recusa(Exception):
    """Não dá para conferir (arquivo que não abre, função que falta): a mensagem diz o que fazer."""


class Queda(Exception):
    """A instância caiu no meio do pedido (usada pelas simulações)."""


def modulo(caminho):
    """Carrega o arquivo .py de quem está resolvendo o chamado."""
    if not os.path.isfile(caminho):
        raise Recusa("o arquivo %s não existe: abra o chamado de novo" % os.path.basename(caminho))
    spec = importlib.util.spec_from_file_location("resposta_" + os.path.basename(caminho)[:-3], caminho)
    m = importlib.util.module_from_spec(spec)
    antes = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(m)
    except SyntaxError as erro:
        raise Recusa("o Python não entendeu o arquivo (linha %s: %s)" % (erro.lineno, erro.msg))
    except Exception as erro:  # noqa: BLE001
        raise Recusa("o arquivo deu erro ao carregar: %s: %s" % (type(erro).__name__, erro))
    finally:
        sys.dont_write_bytecode = antes
    return m


def funcao(m, nome):
    f = getattr(m, nome, None)
    if not callable(f):
        raise Recusa("o arquivo precisa continuar tendo a função %s()" % nome)
    return f


def diagrama(caminho):
    """As células de um .drawio de quem está resolvendo o chamado, por id."""
    if not os.path.isfile(caminho):
        raise Recusa("o arquivo %s não existe: abra o chamado de novo" % os.path.basename(caminho))
    try:
        return {c["id"]: c for c in celulas_drawio(caminho)}
    except (ValueError, OSError, UnicodeDecodeError) as erro:
        raise Recusa("o diagrama não abre: %s" % erro)


def titulo_da_caixa(celula):
    linhas = linhas_de(celula["texto"])
    return linhas[0] if linhas else ""
