# -*- coding: utf-8 -*-
"""Peças comuns às verificações (só biblioteca padrão do Python 3)."""
import base64
import html
import os
import re
import sys
import unicodedata
import zlib
from urllib.parse import unquote
from xml.etree import ElementTree

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Cores só quando a saída é um terminal (no Windows antigo, ou num arquivo, sem cor).
if sys.stdout.isatty() and os.environ.get("NO_COLOR") is None:
    VERDE, AMARELO, VERMELHO, NEGRITO, FIM = "\033[92m", "\033[93m", "\033[91m", "\033[1m", "\033[0m"
else:
    VERDE = AMARELO = VERMELHO = NEGRITO = FIM = ""

# Saída em UTF-8 mesmo em consoles que não usam UTF-8 por padrão.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

# --------------------------------------------------------------------------
# O manifesto dos templates: o que cada um vira na pasta da equipe e em qual
# entrega ele é exigido. scripts/nova_equipe.py copia a partir daqui, e as
# verificações conferem a partir daqui.
# --------------------------------------------------------------------------
TEMPLATES = [
    # (template, destino na pasta da equipe, entrega: "1", "2" ou "banca")
    ("templates/equipe_README.md", "README.md", "1"),
    ("templates/diagramas/event_storming.drawio", "lab1/event_storming.drawio", "1"),
    ("templates/glossario.md", "lab1/glossario.md", "1"),
    ("templates/mapa_contextos.md", "lab1/mapa_contextos.md", "1"),
    ("templates/diagramas/mapa_contextos.drawio", "lab1/mapa_contextos.drawio", "1"),
    ("templates/questoes_decisoes.md", "lab1/questoes_decisoes.md", "1"),
    ("templates/checklist_revisao_lab1.md", "lab1/revisao_cruzada.md", "1"),
    ("templates/adr.md", "adr/ADR-001-fronteiras-dos-contextos.md", "1"),
    ("templates/requisitos.md", "lab2/requisitos.md", "2"),
    ("templates/diagramas/c4_contexto.drawio", "lab2/c4_contexto.drawio", "2"),
    ("templates/diagramas/c4_containers.drawio", "lab2/c4_containers.drawio", "2"),
    ("templates/diagramas/c4_componentes.drawio", "lab2/c4_componentes.drawio", "2"),
    ("templates/sequencias.md", "lab2/sequencias.md", "2"),
    ("templates/perguntas_arquitetura.md", "lab2/perguntas_arquitetura.md", "2"),
    ("templates/tradeoffs.md", "lab2/tradeoffs.md", "2"),
    ("templates/checklist_revisao_lab2.md", "lab2/revisao_cruzada.md", "2"),
    ("templates/apresentacao.md", "banca/apresentacao.md", "banca"),
]

# Templates de consulta: ficam em templates/ mas não são copiados para a equipe.
TEMPLATES_CONSULTA = ["templates/checklist_revisao_adr.md"]

# Diagramas opcionais: se a equipe não mexeu, não há o que exportar.
DIAGRAMAS_OPCIONAIS = ["lab1/mapa_contextos.drawio"]

EXPORTACOES = (".png", ".svg", ".pdf", ".jpg", ".jpeg")
MARCA = "(preencha)"
MINIMO_ADRS = {"1": 1, "2": 3, "banca": 3}


def ler(caminho):
    with open(caminho if os.path.isabs(caminho) else os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def rel(caminho):
    return os.path.relpath(caminho, RAIZ)


def arquivos(extensao):
    """Arquivos do repositório com a extensão, fora de pastas ocultas e das pastas
    das equipes (entregas/<equipe>/); o entregas/README.md entra."""
    for pasta, subpastas, nomes in os.walk(RAIZ):
        dentro_de_entregas = os.path.basename(pasta) == "entregas"
        # chamados/ e saida/ são trabalho de quem estuda, fora do git
        subpastas[:] = sorted(s for s in subpastas if not s.startswith(".") and s != "__pycache__"
                              and s not in ("chamados", "saida")
                              and not dentro_de_entregas)
        for n in sorted(nomes):
            if n.endswith(extensao):
                yield rel(os.path.join(pasta, n))


def ancora(titulo):
    """A âncora que o GitHub gera para um título."""
    t = re.sub(r"[`*_]", "", titulo).strip().lower()
    t = "".join(c for c in t if c.isalnum() or c in " -" or unicodedata.category(c).startswith("L"))
    return t.replace(" ", "-")


def sem_codigo(texto):
    return re.sub(r"```.*?```", "", texto, flags=re.S)


def ancoras_de(md):
    return {ancora(t) for t in re.findall(r"^#+\s+(.*)$", sem_codigo(ler(md)), re.M)}


# --------------------------------------------------------------- draw.io
def modelos_drawio(caminho):
    """Lê um .drawio e devolve [(nome_da_pagina, mxGraphModel)].

    Aceita os dois formatos que o draw.io grava: XML aberto e página
    comprimida (base64 + deflate). Levanta ValueError se não abrir."""
    try:
        raiz = ElementTree.fromstring(ler(caminho))
    except ElementTree.ParseError as erro:
        raise ValueError("XML inválido (%s)" % erro)
    if raiz.tag != "mxfile":
        raise ValueError("não é um arquivo do draw.io (falta <mxfile>)")
    paginas = []
    for d in raiz.findall("diagram"):
        modelo = d.find("mxGraphModel")
        if modelo is None:
            dado = (d.text or "").strip()
            if not dado:
                raise ValueError("página %r vazia" % d.get("name"))
            try:
                xml = unquote(zlib.decompress(base64.b64decode(dado), -15).decode("utf-8"))
                modelo = ElementTree.fromstring(xml)
            except Exception as erro:  # noqa: BLE001 - qualquer falha = não abre
                raise ValueError("página %r comprimida ilegível (%s)" % (d.get("name"), erro))
        paginas.append((d.get("name") or "?", modelo))
    if not paginas:
        raise ValueError("nenhuma página")
    return paginas


def celulas_de(modelo):
    """As caixas e setas de uma página: id, texto, estilo, tipo, origem, destino.

    Quando a pessoa usa "Editar dados" no draw.io, a célula ganha um elemento
    por fora (<object> ou <UserObject>), com o texto em "label": vale também."""
    raiz = modelo.find("root")
    celulas = []
    for filho in list(raiz) if raiz is not None else []:
        if filho.tag == "mxCell":
            c, ident, texto = filho, filho.get("id"), filho.get("value") or ""
        else:
            c, ident, texto = filho.find("mxCell"), filho.get("id"), filho.get("label") or ""
            if c is None:
                continue
        celulas.append({"id": ident, "texto": texto, "estilo": c.get("style") or "",
                        "caixa": c.get("vertex") == "1", "seta": c.get("edge") == "1",
                        "origem": c.get("source"), "destino": c.get("target"),
                        "pai": c.get("parent")})
    return celulas


def celulas_drawio(caminho):
    """As células da PRIMEIRA página. Setas com o rótulo numa caixa filha
    (o draw.io faz isso ao mover o rótulo) recebem o texto da filha."""
    celulas = celulas_de(modelos_drawio(caminho)[0][1])
    por_id = {c["id"]: c for c in celulas}
    for c in celulas:
        pai = por_id.get(c["pai"])
        if pai is not None and pai["seta"] and c["texto"]:
            pai["texto"] = (pai["texto"] + "<br>" + c["texto"]) if pai["texto"] else c["texto"]
    return celulas


def linhas_de(texto):
    """O texto de uma caixa do draw.io como linhas simples (sem HTML)."""
    t = re.sub(r"(?i)<br\s*/?>|</(div|p|li|h\d)>|<(div|p|li)\b[^>]*>", "\n", texto or "")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ")
    return [" ".join(l.split()) for l in t.split("\n") if l.strip()]


# as cores da legenda do curso e as equivalentes da paleta do draw.io
CORES_DE_NOTA = {
    "evento": ["#FFB570", "#FFE6CC", "#FFCC99"],
    "comando": ["#A9C4EB", "#DAE8FC", "#99CCFF"],
    "ator": ["#FFF2CC", "#FFFF99"],
    "regra": ["#E1D5E7", "#CC99FF"],
    "resultado": ["#D5E8D4", "#CDEB8B"],
    "sistema externo": ["#F5D0E8", "#FFCCE6"],
    "dúvida": ["#E85C5C", "#F8CECC", "#FF9999"],
}


def tipo_da_cor(estilo):
    """O tipo de nota do Event Storming pela cor de preenchimento (ou None)."""
    achado = re.search(r"fillColor=(#[0-9A-Fa-f]{6})", estilo or "")
    if not achado:
        return None

    def rgb(cor):
        return [int(cor[i:i + 2], 16) for i in (1, 3, 5)]

    alvo = rgb(achado.group(1))
    perto, tipo = min((sum((a - b) ** 2 for a, b in zip(alvo, rgb(c))), t)
                      for t, cores in CORES_DE_NOTA.items() for c in cores)
    return tipo if perto <= 600 else None


def abrir_drawio(caminho):
    """Lê um .drawio e devolve [(nome_da_pagina, n_elementos, textos)].
    Levanta ValueError se não abrir."""
    paginas = []
    for nome, modelo in modelos_drawio(caminho):
        celulas = modelo.findall(".//mxCell")
        textos = [c.get("value") or "" for c in celulas]
        n = sum(1 for c in celulas if c.get("vertex") == "1" or c.get("edge") == "1")
        paginas.append((nome, n, textos))
    return paginas


def exportacao_de(caminho_drawio):
    base = os.path.splitext(caminho_drawio)[0]
    for ext in EXPORTACOES:
        if os.path.exists(base + ext):
            return base + ext
    return None


class Relatorio:
    def __init__(self):
        self.ok = self.avisos = self.erros = 0

    def bom(self, msg):
        self.ok += 1
        print("  %s✅%s %s" % (VERDE, FIM, msg))

    def aviso(self, msg):
        self.avisos += 1
        print("  %s⚠️ %s %s" % (AMARELO, FIM, msg))

    def erro(self, msg):
        self.erros += 1
        print("  %s❌%s %s" % (VERMELHO, FIM, msg))

    def titulo(self, msg):
        print("\n%s%s%s" % (NEGRITO, msg, FIM))
