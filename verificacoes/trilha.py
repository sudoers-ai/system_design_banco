# -*- coding: utf-8 -*-
"""
O passo a passo de quem faz o curso sozinho: a pasta entregas/meu.

    make conferir e=3     confere a etapa 3
    make status           todas as etapas: feitas, a fazer, quais contam

O que confere: se o que a etapa pede está lá (notas, seções, tabelas, setas,
exportações). NÃO confere se o desenho é bom: há mais de uma resposta certa.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import (EXPORTACOES, NEGRITO, RAIZ, VERDE, VERMELHO, FIM, celulas_drawio,  # noqa: E402,F401
                   exportacao_de, linhas_de, tipo_da_cor)

ALUNO = os.path.join(RAIZ, "entregas", "meu")
FALTA = "(preencha"


# ------------------------------------------------------------------ leitura
class Falta(Exception):
    """A etapa não pode ser conferida: a mensagem diz o que fazer."""


def caminho(rel):
    return os.path.join(ALUNO, rel)


def so_o_escrito(t):
    """Sem as instruções (linhas com >), sem os comentários e sem os blocos opcionais."""
    t = re.sub(r"(?s)<details>.*?</details>", "", t)
    t = re.sub(r"(?s)<!--.*?-->", "", t)
    return "\n".join(l for l in t.splitlines() if not l.startswith(">"))


def texto_de(rel):
    """O que está no arquivo da pessoa, sem as instruções (linhas com >) e sem os blocos opcionais."""
    try:
        with open(caminho(rel), encoding="utf-8") as f:
            t = f.read()
    except OSError:
        raise Falta("falta o arquivo entregas/meu/%s" % rel)
    except UnicodeDecodeError:
        raise Falta("entregas/meu/%s não está em UTF-8" % rel)
    return so_o_escrito(t)


def modelo_de(nome):
    """O modelo templates/<nome>, lido como o arquivo da pessoa."""
    with open(os.path.join(RAIZ, "templates", nome), encoding="utf-8") as f:
        return so_o_escrito(f.read())


def sem_modelo(trecho, modelo):
    """O que sobra de `trecho` sem o texto que já vem no `modelo`, mesmo com as linhas quebradas em outro ponto."""
    pedacos = [re.findall(r"[^\s*_#]+", p)
               for linha in modelo.splitlines()
               for p in re.split(r"(?<!\\)\||\(preencha[^)]*\)", linha)
               if any(c.isalnum() for c in p)]
    for palavras in sorted(pedacos, key=lambda p: -len(" ".join(p))):
        padrao = r"[\s*_#]*".join(map(re.escape, palavras))
        trecho = re.sub(r"(?<!\w)%s(?!\w)" % padrao, " ", trecho, count=1)  # uma vez por vez que o modelo traz
    return trecho


def diagrama(rel):
    if not os.path.isfile(caminho(rel)):
        raise Falta("falta o arquivo entregas/meu/%s" % rel)
    try:
        return celulas_drawio(caminho(rel))
    except (ValueError, OSError, UnicodeDecodeError) as erro:
        raise Falta("entregas/meu/%s não abre no draw.io: %s" % (rel, erro))


def secao(texto, titulo):
    """O corpo da primeira seção cujo título começa por `titulo` (até a próxima do mesmo nível)."""
    achado = re.search(r"^(#+)[ \t]+(?:%s)[^\n]*$" % titulo, texto, re.M)
    if not achado:
        return ""
    resto = texto[achado.end():]
    fim = re.search(r"^#{1,%d}[ \t]" % len(achado.group(1)), resto, re.M)
    return resto[:fim.start()] if fim else resto


def tabela(texto):
    """As linhas da primeira tabela, sem o cabeçalho e a linha de traços."""
    linhas = []
    for l in texto.splitlines():
        if l.strip().startswith("|"):
            celulas = re.split(r"(?<!\\)\|", l.strip())[1:]
            if celulas and not celulas[-1]:  # a barra que fecha a linha é opcional
                celulas.pop()
            linhas.append([c.strip() for c in celulas])
        elif linhas:
            break
    return [l for l in linhas[1:] if not all(re.match(r"^:?-*:?$", c) for c in l)]


def cheia(celula):
    limpo = celula.strip(" *_`")
    return bool(limpo) and FALTA not in celula and limpo not in ("-", "—", "–", "...", "…", "?")


def completas(linhas, colunas=None):
    return [l for l in linhas if l and all(cheia(c) for c in l[:colunas])]


def sem_campo(rel, texto):
    n = texto.count(FALTA)
    return (not n, "%s sem nenhum campo \"(preencha)\"%s" % (rel, " (faltam %d)" % n if n else ""))


def depois_de(texto, rotulo):
    """O texto depois de **rótulo:** (até a próxima linha em branco)."""
    achado = re.search(r"\*\*%s[^*]*\*\*(.*?)(?:\n\s*\n|\Z)" % rotulo, texto, re.S)
    return achado.group(1) if achado else ""


def resposta(texto, rotulo, modelo):
    """Há resposta depois de **rótulo:**, além do que o modelo já traz ali."""
    trecho = depois_de(texto, rotulo)
    return FALTA not in trecho and cheia(sem_modelo(trecho, depois_de(modelo, rotulo)).strip())


def exportado(rel):
    nome = os.path.splitext(os.path.basename(rel))[0]
    return (bool(exportacao_de(caminho(rel))),
            "o diagrama está exportado (%s.png, .svg ou .pdf ao lado do .drawio)" % nome)


# ------------------------------------------------------------------ diagramas
def caixas_c4(celulas):
    """[(título, tipo, tecnologia, linhas)] das caixas com [Pessoa], [Container: x], ..."""
    achadas = []
    for c in celulas:
        linhas = linhas_de(c["texto"])
        if not c["caixa"]:
            continue
        # o nome pode ocupar mais de uma linha: a marca [...] vem logo depois dele
        for i, linha in enumerate(linhas[1:4], 1):
            marca = re.match(r"^\[\s*(Pessoa|Sistema de software externo|Sistema de software|Sistema externo|"
                             r"Container|Componente)[^:\]]*(?::\s*([^\]]*))?\]", linha, re.I)
            if marca:
                nome = " ".join(linhas[:i])
                achadas.append((nome, marca.group(1).lower(), (marca.group(2) or "").strip(),
                                [nome] + linhas[i:], c["id"]))
                break
    return achadas


def relacoes(celulas):
    return [c for c in celulas if c["seta"] and c["origem"] and c["destino"]]


def texto_seta(c):
    return " ".join(linhas_de(c["texto"]))


def com_protocolo(seta):
    achado = re.search(r"^(.*?)\[\s*([^\]]+?)\s*\]", texto_seta(seta))
    return bool(achado) and bool(achado.group(1).strip()) and achado.group(2).lower() != "protocolo"


def sobras(celulas):
    return sum(1 for c in celulas if FALTA in c["texto"]
               and not (linhas_de(c["texto"]) or [""])[0].startswith("Como completar"))


def tecnologia_dita(tec):
    return bool(tec) and tec.lower() not in ("tecnologia", "preencha")


# ------------------------------------------------------------------ etapas
TECNICAS = r"\b(insert|update|delete|select|api|endpoint|kafka|http|tabela|registro|banco de dados|fila|log|commit)\b"
NOTAS_DA_LEGENDA = set("c%d" % n for n in range(3, 19))
# o modelo do mapa traz as opções escritas antes do «(preencha)»: elas não são a resposta
OPCOES_DE_TIPO = r"^\W*n[úu]cleo\s*/\s*suporte\s*/\s*gen[ée]ric[oa]\s*:?"


def etapa0():
    return [(sys.version_info >= (3, 8), "Python 3.8 ou mais novo"),
            (os.path.isdir(ALUNO), "a sua pasta entregas/meu existe (make subir)")]


def etapa1():
    celulas = diagrama("lab1/event_storming.drawio")
    notas = {}
    for c in celulas:
        texto = " ".join(linhas_de(c["texto"]))
        tipo = tipo_da_cor(c["estilo"])
        if c["caixa"] and tipo and texto and c["id"] not in NOTAS_DA_LEGENDA:
            notas.setdefault(tipo, set()).add(texto.lower())
    quanto = {t: len(v) for t, v in notas.items()}
    r = []
    for tipo, minimo, plural in (("evento", 8, "eventos (laranja)"), ("comando", 2, "comandos (azul)"),
                                 ("ator", 1, "ator (amarelo)"), ("regra", 4, "regras (lilás)"),
                                 ("resultado", 1, "resultado (verde)"), ("sistema externo", 1, "sistema externo (rosa)"),
                                 ("dúvida", 3, "dúvidas (vermelho)")):
        r.append((quanto.get(tipo, 0) >= minimo,
                  "pelo menos %d %s no quadro (há %d)" % (minimo, plural, quanto.get(tipo, 0))))
    tudo = " ".join(t for v in notas.values() for t in v)
    faltam = [n for n in ("r4", "r7", "r8", "r9") if not re.search(r"\b%s\b" % n, tudo)]
    r.append((not faltam, "as regras R4, R7, R8 e R9 aparecem no quadro%s"
              % (" (falta citar %s)" % ", ".join(f.upper() for f in faltam) if faltam else "")))
    tecnicos = [t for t in notas.get("evento", ()) if re.search(TECNICAS, t)]
    r.append((not tecnicos, "os eventos usam palavras do negócio%s"
              % (" (reveja: %s)" % sorted(tecnicos)[0] if tecnicos else "")))
    questoes = tabela(secao(texto_de("lab1/questoes_decisoes.md"), r"1\. Questões"))
    r.append((len(completas(questoes)) >= 3, "3 questões em aberto registradas no questoes_decisoes.md, com quem decide"))
    r.append(exportado("lab1/event_storming.drawio"))
    return r


def etapa2():
    t = texto_de("lab1/glossario.md")
    termos = tabela(secao(t, "Termos"))
    r = [(len(completas(termos)) >= 11, "os termos do glossário inicial preenchidos (%d completos de 11)"
          % min(11, len(completas(termos))))]
    ambiguas = completas(tabela(secao(t, "Ambiguidades resolvidas")))
    r.append((any("conta" in l[0].lower() for l in ambiguas), "a ambiguidade de \"conta\" resolvida"))
    r.append(sem_campo("glossario.md", t))
    return r


def etapa3():
    t = texto_de("lab1/mapa_contextos.md")
    blocos = re.split(r"^### Contexto:", secao(t, r"1\. Os contextos"), flags=re.M)[1:]
    nomes = [b.splitlines()[0].strip() for b in blocos]
    r = [(3 <= len(blocos) <= 6 and all(cheia(n) for n in nomes) and len(set(nomes)) == len(nomes),
          "de 3 a 6 contextos, cada um com o seu nome (há %d blocos)" % len(blocos))]
    campos = [tabela_toda(b) for b in blocos]
    r.append((bool(blocos) and all(len(l) >= 9 and all(len(x) > 1 and cheia(x[1]) for x in l) for l in campos),
              "todo contexto com as 9 linhas da tabela preenchidas"))
    tipos = [next((x[1].lower() for x in l if len(x) > 1 and "subdom" in x[0].lower()), "") for l in campos]
    tipos = [re.sub(OPCOES_DE_TIPO, "", x) for x in tipos]
    r.append((bool(tipos) and all(re.search(r"n[úu]cleo|suporte|gen[ée]ric", x) for x in tipos)
              and any(re.match(r"\W*n[úu]cleo", x) for x in tipos),
              "todo contexto classificado (núcleo, suporte ou genérico), com pelo menos um núcleo"))
    relacoes_ = completas(tabela(secao(t, r"2\. As relações")))
    tipo_ok = r"parceria|cliente[- ]fornecedor|conformista|anticorrup|acl|servi[çc]o aberto|linguagem publicada|compartilhado|separados"
    r.append((len(relacoes_) >= 2 and all(len(l) >= 5 and re.search(tipo_ok, l[3].lower()) for l in relacoes_),
              "pelo menos 2 relações, cada uma com um tipo da lista e o motivo"))
    r.append((bool(completas(tabela(secao(t, r"3\. Fronteiras")))), "uma fronteira discutida e não adotada, com o motivo"))
    r.append(sem_campo("mapa_contextos.md", t))
    adr = next((a for a in adrs() if a.startswith("ADR-001")), None)
    if not adr:
        return r + [(False, "o ADR-001 (fronteiras dos contextos) está na pasta adr/")]
    a = texto_de("adr/" + adr)
    m = modelo_de("adr.md")
    r.append((corrido(a, m, "Contexto") and len(completas(tabela(secao(a, "Alternativas")), 2)) >= 2
              and corrido(a, m, "Decisão"),
              "o ADR-001 tem contexto, decisão e pelo menos 2 alternativas"))
    return r


def tabela_toda(bloco):
    """As linhas de uma tabela de duas colunas (o cabeçalho vazio não conta)."""
    return [l for l in tabela(bloco) if l and l[0]]


def corrido(texto, modelo, titulo):
    """A seção de texto corrido foi escrita (o que já vem no modelo não conta) e não ficou campo por preencher."""
    trecho = secao(texto, titulo)
    return FALTA not in trecho and len(re.sub(r"[\s*_#|:-]", "", sem_modelo(trecho, secao(modelo, titulo)))) >= 20


def etapa4():
    t = texto_de("lab2/requisitos.md")
    metas = completas(tabela(secao(t, r"2\. Metas")))
    boas = [l for l in metas if len(l) >= 4 and re.search(r"RNF-\w+", l[2])
            and re.search(r"\d", re.sub(r"RNF-\w+", "", l[2]))]
    r = [(len(boas) >= 5, "5 metas com o código da ficha (RNF-...), número e unidade (há %d)" % len(boas))]
    r.append(("(exemplo)" not in t, "a linha de exemplo foi reescrita com o seu motivo (sem \"(exemplo)\")"))
    contas = [l for l in completas(tabela(secao(t, r"3\. Contas"))) if len(l) >= 4 and re.search(r"\d", l[1] + l[2])]
    r.append((len(contas) >= 2, "pelo menos 2 contas com números e o que cada uma decide"))
    r.append((bool(completas(tabela(secao(t, r"4\. Premissas")))), "as premissas, com o que acontece se estiverem erradas"))
    restricoes = [l[0].upper() for l in completas(tabela(secao(t, r"5\. Restri")))]
    r.append(("RS1" in restricoes and "RS3" in restricoes, "as restrições RS1 e RS3 aparecem na arquitetura"))
    r.append(sem_campo("requisitos.md", t))
    return r


def etapa5():
    celulas = diagrama("lab2/c4_contexto.drawio")
    caixas = caixas_c4(celulas)
    titulos = " | ".join(c[0] for c in caixas).lower()
    faltam = [n for n in ("cliente", "atendente", "analista", "login", "cadastro", "provedor") if n not in titulos]
    setas = relacoes(celulas)
    ligadas = {s["origem"] for s in setas} | {s["destino"] for s in setas}
    return [
        (not faltam, "as pessoas e os sistemas externos do caso%s" % (" (faltam: %s)" % ", ".join(faltam) if faltam else "")),
        (not any(c[1] in ("container", "componente") for c in caixas),
         "o produto é uma caixa só (nada de app, API ou banco neste nível)"),
        (all(c[4] in ligadas for c in caixas), "nenhuma caixa solta: todas ligadas por uma seta"),
        (len(setas) >= 6 and all(com_protocolo(s) for s in setas), "toda seta com o quê e [protocolo]"),
        (not sobras(celulas), "o diagrama sem nenhum \"(preencha)\""),
        exportado("lab2/c4_contexto.drawio"),
    ]


def containers():
    return [c for c in caixas_c4(diagrama("lab2/c4_containers.drawio")) if c[1] == "container"]


def etapa6():
    celulas = diagrama("lab2/c4_containers.drawio")
    caixas = caixas_c4(celulas)
    cont = [c for c in caixas if c[1] == "container"]
    nomes = " | ".join(c[0] for c in cont).lower()
    setas = relacoes(celulas)
    ligadas = {s["origem"] for s in setas} | {s["destino"] for s in setas}
    app = {c[4] for c in cont if c[0].lower().startswith("app ")}
    banco = {c[4] for c in cont if "banco de dados financeiro" in c[0].lower()}
    fora = " | ".join(c[0] for c in caixas if c[1].startswith("sistema")).lower()
    r = [
        (bool(app) and bool(banco) and len(cont) >= 3,
         "o App Sudoers, o Banco de dados financeiro e pelo menos mais um container"),
        (bool(cont) and all(tecnologia_dita(c[2]) and len(c[3]) >= 3 for c in cont),
         "todo container com a tecnologia escolhida e a responsabilidade"),
        ("login" in fora and "provedor" in fora, "o Login Sudoers e o Provedor de notificações como sistemas externos"),
        (all(c[4] in ligadas for c in cont), "nenhum container solto"),
        (bool(setas) and all(com_protocolo(s) for s in setas), "toda seta com o quê e [protocolo]"),
        (not any({s["origem"], s["destino"]} & app and {s["origem"], s["destino"]} & banco for s in setas),
         "o app não fala direto com o banco"),
        (not sobras(celulas), "o diagrama sem nenhum \"(preencha)\""),
        exportado("lab2/c4_containers.drawio"),
    ]
    donos = completas(tabela(secao(texto_de("lab2/perguntas_arquitetura.md"), "Responsabilidade pelos dados")), 4)
    r.append((len(donos) >= 6, "a tabela \"Responsabilidade pelos dados\" com dono, quem lê e como (%d linhas)" % len(donos)))
    return r


def etapa7():
    celulas = diagrama("lab2/c4_componentes.drawio")
    caixas = caixas_c4(celulas)
    comps = [c for c in caixas if c[1] == "componente"]
    outros = {c[0].lower() for c in containers()
              if not c[0].lower().startswith(("app ", "banco de dados"))}
    setas = relacoes(celulas)
    ligadas = {s["origem"] for s in setas} | {s["destino"] for s in setas}
    return [
        (any(c[1] == "container" and c[0].lower() in outros for c in caixas),
         "a borda tem o mesmo nome de um container do diagrama de containers"),
        (4 <= len(comps) <= 10, "de 4 a 10 componentes (há %d)" % len(comps)),
        (bool(comps) and all(c[2].lower() not in ("tecnologia", "preencha") and len(c[3]) >= 3 for c in comps),
         "todo componente marcado [Componente] (ou [Componente: tipo]) e com a responsabilidade"),
        (all(c[4] in ligadas for c in comps), "nenhum componente solto"),
        (bool(setas) and all(texto_seta(s) and "[protocolo]" not in texto_seta(s).lower() for s in setas),
         "toda seta com rótulo"),
        (not sobras(celulas), "o diagrama sem nenhum \"(preencha)\""),
        exportado("lab2/c4_componentes.drawio"),
    ]


def etapa8():
    t = texto_de("lab2/sequencias.md")
    principal = secao(t, r"1\. Fluxo principal")
    passos = completas(tabela(principal), 5)
    modelo = modelo_de("sequencias.md")
    nomes = {c[0].lower() for c in containers() if not c[0].lower().startswith(("app ", "banco de dados"))}
    citados = " | ".join(l[1] + " | " + l[2] for l in passos).lower()
    r = [(len(passos) >= 6, "o fluxo principal com pelo menos 6 passos (há %d)" % len(passos)),
         (any(n in citados for n in nomes), "os participantes usam os nomes dos containers do seu C4"),
         (resposta(principal, "Onde o débito", modelo) and resposta(principal, "Em que passo", modelo),
          "onde débito e crédito são confirmados e quando o cliente recebe a resposta")]
    falha = secao(t, r"2\. Cenário de falha")
    r.append((len(completas(tabela(falha))) >= 3 and resposta(falha, "Estado final", modelo)
              and resposta(falha, "Qual invariante", modelo),
              "um cenário de falha com pelo menos 3 passos, o estado final e a invariante"))
    r.append((FALTA not in principal + falha, "as seções 1 e 2 sem nenhum \"(preencha)\""))
    perguntas = completas(tabela(secao(texto_de("lab2/perguntas_arquitetura.md"), "As perguntas")), 4)
    r.append((len(perguntas) >= 7, "as 7 perguntas respondidas, dizendo onde está nos artefatos (%d de 7)" % len(perguntas)))
    return r


def adrs():
    pasta = caminho("adr")
    if not os.path.isdir(pasta):
        return []
    return sorted(a for a in os.listdir(pasta) if re.match(r"^ADR-\d{3}-.*\.md$", a))


def adr_completo(nome):
    a = texto_de("adr/" + nome)
    estado = next((l[1] for l in [x.strip().strip("|").split("|") for x in a.splitlines() if "**Estado**" in x]
                   if len(l) > 1), "")
    m = modelo_de("adr.md")
    revisao = sem_modelo(secao(a, "Condições de revisão"), secao(m, "Condições de revisão")).strip()
    return (FALTA not in a and "ADR-000" not in a and "proposto / aceito" not in estado and cheia(estado)
            and all(corrido(a, m, s) for s in ("Resumo para o negócio", "Contexto", "Decisão",
                                              "Justificativa", "Consequências"))
            and cheia(revisao)
            and len(completas(tabela(secao(a, "Alternativas")), 2)) >= 2
            and bool(re.search(r"\b(RNF-\w+|RS?\d+|RF\d+)\b", a)))


def etapa9():
    t = texto_de("lab2/tradeoffs.md")
    existentes = {a[:7] for a in adrs()}
    r = []
    for n in (1, 2, 3):
        d = secao(t, r"Decisão %d\b" % n)
        linhas = completas(tabela(d))
        adr = re.search(r"\*\*ADR:\*\*\s*(ADR-\d{3})", d)
        r.append((len(linhas) >= 2 and resposta_de_escolha(d) and FALTA not in d and bool(adr) and adr.group(1) in existentes,
                  "decisão %d: 2 alternativas com benefícios, custos e riscos, a escolha e um ADR que existe" % n))
    bons, ruins = [], []
    for a in adrs():
        (bons if adr_completo(a) else ruins).append(a)
    r.append((len(bons) >= 3 and not ruins,
              "pelo menos 3 ADRs completos, com requisito citado e condição de revisão%s"
              % (" (incompleto: %s)" % ", ".join(ruins) if ruins else " (há %d)" % len(bons))))
    return r


def resposta_de_escolha(decisao):
    achado = re.search(r"\*\*Escolha:\*\*(.*?)(?:·|\n|$)", decisao)
    return bool(achado) and cheia(achado.group(1))


def etapa10():
    r = []
    for lab in ("lab1", "lab2"):
        t = texto_de(lab + "/revisao_cruzada.md")
        linhas = tabela(t)
        r.append((bool(linhas) and len(completas(linhas)) == len(linhas) and FALTA not in t,
                  "a sua revisão do %s respondida item por item" % lab.replace("lab", "Lab ")))
    return r


def etapa11():
    t = texto_de("banca/apresentacao.md")
    escrito = sem_modelo(re.sub(r"\(preencha[^)]*\)", " ", t), modelo_de("apresentacao.md"))
    palavras = sum(1 for p in escrito.split() if any(c.isalnum() for c in p))
    return [sem_campo("apresentacao.md", t),
            (palavras >= 150, "o roteiro tem a defesa escrita: 150 palavras suas, sem contar as do modelo (há %d)"
             % palavras)]


# número: (função, título, roteiro, conta)
ETAPAS = {
    0: (etapa0, "O ambiente e a sua pasta", "00_comecar", False),
    1: (etapa1, "O quadro da transferência", "01_quadro", True),
    2: (etapa2, "A linguagem do negócio", "02_glossario", True),
    3: (etapa3, "Os contextos e o primeiro ADR", "03_contextos", True),
    4: (etapa4, "Requisitos e contas", "04_requisitos", True),
    5: (etapa5, "C4 de contexto", "05_c4_contexto", True),
    6: (etapa6, "C4 de containers e os donos dos dados", "06_c4_containers", True),
    7: (etapa7, "C4 de componentes", "07_c4_componentes", True),
    8: (etapa8, "O fluxo, as falhas e as sete perguntas", "08_falhas", True),
    9: (etapa9, "Trade-offs e ADRs", "09_decisoes", True),
    10: (etapa10, "Extra: revisar o próprio trabalho", "10_revisao", False),
    11: (etapa11, "Extra: preparar a defesa", "11_defesa", False),
}


def rodar(n):
    try:
        return ETAPAS[n][0]()
    except Falta as erro:
        return [(False, str(erro))]
    except Exception as erro:  # noqa: BLE001 - um arquivo fora do formato não derruba o status
        return [(False, "não deu para conferir esta etapa: veja se as linhas das tabelas têm todas as colunas "
                        "(%s: %s)" % (type(erro).__name__, erro))]


def conferir(n):
    _, titulo, roteiro, conta = ETAPAS[n]
    tipo = "conta" if conta else ("base" if n == 0 else "extra")
    print("\n  %sEtapa %d — %s%s (%s)" % (NEGRITO, n, titulo, FIM, tipo))
    if n and not os.path.isdir(ALUNO):
        print("\n%s❌ Etapa %d ainda não: crie a sua pasta com make subir%s" % (VERMELHO, n, FIM))
        return 1
    falhas = []
    for ok, texto in rodar(n):
        print("  %s %s" % (VERDE + "✅" + FIM if ok else VERMELHO + "❌" + FIM, texto))
        if not ok:
            falhas.append(texto)
    print()
    if falhas:
        print("  Roteiro: trilha/%s/README.md" % roteiro)
        print("%s❌ Etapa %d ainda não: %s%s" % (VERMELHO, n, falhas[0], FIM))
        return 1
    print("%s✅ Etapa %d aprovada.%s" % (VERDE, n, FIM))
    return 0


def status():
    contam = feitas = 0
    print("\n  %sO seu passo a passo%s  (entregas/meu)\n" % (NEGRITO, FIM))
    for n, (_, titulo, _, conta) in ETAPAS.items():
        ok = (n == 0 or os.path.isdir(ALUNO)) and all(x for x, _ in rodar(n))
        if conta:
            contam += 1
            feitas += ok
        tipo = "conta" if conta else ("base " if n == 0 else "extra")
        print("  %s  etapa %-2d  %s  %s" % (VERDE + "✅" + FIM if ok else "—", n, tipo, titulo))
    print("\n  Etapas que contam: %d de %d feitas. Confira uma com: make conferir e=N\n" % (feitas, contam))
    return 0


def main(args):
    if args == ["status"]:
        return status()
    if len(args) == 2 and args[0] == "conferir" and args[1].isdigit() and int(args[1]) in ETAPAS:
        return conferir(int(args[1]))
    print("  Etapa que não existe. As etapas vão de 0 a %d: make conferir e=1 (a lista: make status)" % max(ETAPAS))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
