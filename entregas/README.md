# 📦 Entregas das equipes

Cada equipe tem **uma pasta** aqui, criada a partir dos templates:

```bash
make equipe nome=equipe-1
```

(Sem `make`: `python3 scripts/nova_equipe.py equipe-1`.) O comando copia os
templates e **nunca apaga** um arquivo que já exista: rodar de novo só
repõe o que faltar.

## A estrutura de uma pasta de equipe

```
entregas/equipe-1/
├── README.md                     capa: integrantes, papéis, link do quadro
├── lab1/
│   ├── event_storming.drawio     (ou o quadro no Miro, com o link no README)
│   ├── event_storming.png        a exportação do quadro (ou .pdf)        ← você exporta
│   ├── glossario.md
│   ├── mapa_contextos.md
│   ├── mapa_contextos.drawio     opcional (+ .png)
│   ├── questoes_decisoes.md
│   └── revisao_cruzada.md        preenchido pela equipe revisora
├── lab2/
│   ├── requisitos.md
│   ├── c4_contexto.drawio        + c4_contexto.png                        ← você exporta
│   ├── c4_containers.drawio      + c4_containers.png                      ← você exporta
│   ├── c4_componentes.drawio     + c4_componentes.png                     ← você exporta
│   ├── sequencias.md
│   ├── perguntas_arquitetura.md
│   ├── tradeoffs.md
│   └── revisao_cruzada.md
├── adr/
│   ├── ADR-001-fronteiras-dos-contextos.md   Lab 1
│   └── ADR-002-...md, ADR-003-...md, ...     Lab 2 (pelo menos três)
└── banca/
    └── apresentacao.md
```

| Arquivo | Quando | Template |
|---|---|---|
| `README.md` | Lab 1 | [equipe_README.md](../templates/equipe_README.md) |
| `lab1/event_storming.drawio` | Lab 1 | [event_storming.drawio](../templates/diagramas/event_storming.drawio) |
| `lab1/glossario.md` | Lab 1 (termos 📌 da Aula 1) | [glossario.md](../templates/glossario.md) |
| `lab1/mapa_contextos.md` e `.drawio` | Lab 1 | [mapa_contextos.md](../templates/mapa_contextos.md), [mapa_contextos.drawio](../templates/diagramas/mapa_contextos.drawio) |
| `lab1/questoes_decisoes.md` | Lab 1 (atualizado no Lab 2) | [questoes_decisoes.md](../templates/questoes_decisoes.md) |
| `lab1/revisao_cruzada.md` | Lab 1 | [checklist_revisao_lab1.md](../templates/checklist_revisao_lab1.md) |
| `lab2/requisitos.md` | Lab 2 | [requisitos.md](../templates/requisitos.md) |
| `lab2/c4_*.drawio` | Lab 2 | [diagramas/](../templates/diagramas/) |
| `lab2/sequencias.md` | Lab 2 | [sequencias.md](../templates/sequencias.md) |
| `lab2/perguntas_arquitetura.md` | Lab 2 | [perguntas_arquitetura.md](../templates/perguntas_arquitetura.md) |
| `lab2/tradeoffs.md` | Lab 2 | [tradeoffs.md](../templates/tradeoffs.md) |
| `lab2/revisao_cruzada.md` | Lab 2 | [checklist_revisao_lab2.md](../templates/checklist_revisao_lab2.md) |
| `adr/ADR-NNN-*.md` | Lab 1, Lab 2, revisados depois da Aula 5 | [adr.md](../templates/adr.md) |
| `banca/apresentacao.md` | Aula 5 e consolidação da banca | [apresentacao.md](../templates/apresentacao.md) |

## Conferir a estrutura

```bash
make conferir nome=equipe-1 lab=1      # ou lab=2, ou lab=banca (tudo)
```

Ele mostra ✅ (ok), ⚠️ (lembrete: campos `(preencha)`, exportação faltando)
e ❌ (arquivo obrigatório faltando, diagrama que não abre, menos ADRs que
o mínimo).

> O `make conferir` confere **arquivos e organização**, não a qualidade da
> arquitetura. Uma pasta sem nenhum aviso pode ter um domínio mal
> delimitado ou um ADR sem justificativa. Quem avalia o conteúdo é o
> instrutor, com a [rubrica](../banca/rubrica.md).

> Esta pasta **não vai para o git por padrão** (só este README): assim
> ninguém publica uma entrega sem querer. Para entregar, siga o passo a
> passo abaixo.

## Como entregar pelo Git

A turma entrega pelo repositório de treinamento que o instrutor indicar no
Git corporativo (GitHub Enterprise), **cada equipe no seu branch**, com um
**pull request** para revisão. Os comandos são os mesmos no Windows (no
terminal do Ubuntu), no Ubuntu e no Mac.

> O github.com está bloqueado na rede? O instrutor coloca este material no
> repositório de treinamento: clone direto de lá
> (`git clone https://SEU-GITHUB-ENTERPRISE/ORGANIZACAO/REPOSITORIO.git`) e,
> nos comandos abaixo, use `origin` no lugar de `turma` (pule o
> `git remote add`).

**Uma vez, no começo do bloco, cada pessoa:**

```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@empresa.com.br"
git remote add turma https://SEU-GITHUB-ENTERPRISE/ORGANIZACAO/REPOSITORIO.git
```

As duas primeiras linhas dizem ao git quem assina os commits (já
configurou? `git config user.email` mostra; pule). A terceira aponta para o
repositório de treinamento (o endereço vem do instrutor).

**Uma pessoa da equipe** cria a pasta e o branch, e faz o primeiro envio:

```bash
git checkout -b b6/equipe-1
make equipe nome=equipe-1
git add -f entregas/equipe-1/
git commit -m "Equipe 1: pasta de entregas"
git push -u turma b6/equipe-1
```

**As outras pessoas** pegam o branch da equipe **antes de editar qualquer
coisa** (e não rodam `make equipe`: a pasta já vem no branch):

```bash
git fetch turma
git checkout -b b6/equipe-1 turma/b6/equipe-1
```

### Trabalho em paralelo

Durante os labs, cada pessoa pode preencher **arquivos diferentes** (uma
desenha o C4, outra escreve o glossário, outra os requisitos) e enviar o
que fez. Para enviar, sempre nesta ordem:

```bash
git add -f entregas/equipe-1/
git status --short
git commit -m "Lab 1: glossário"
git pull --no-rebase --no-edit turma b6/equipe-1
git push turma b6/equipe-1
```

O `git pull` traz e junta o que as outras pessoas já enviaram; o `git push`
envia o seu. Antes de começar a editar de novo, o mesmo
`git pull --no-rebase --no-edit turma b6/equipe-1` traz a versão mais nova.
O `--no-rebase` diz ao git para **juntar** os dois históricos (sem ele, o
git pergunta como juntar e para com `fatal: Need to specify how to
reconcile divergent branches`); o `--no-edit` evita que ele abra um editor
de texto para a mensagem da junção. O `git status --short` lista o que vai no commit:
confira que são só arquivos da pasta da equipe. Na primeira vez, abra o **pull request** do
branch no GitHub Enterprise; nas próximas, o mesmo pull request recebe os
commits novos (e serve para a revisão cruzada deixar comentários).

* O `-f` é necessário porque a pasta é ignorada pelo git de propósito.
* **Um arquivo, uma pessoa por vez.** Duas pessoas editando o mesmo arquivo ao mesmo tempo geram conflito no `git pull`. Se acontecer, chame o instrutor ou o assistente.
* O `.drawio` é texto (XML), mas não é fácil de mesclar: **uma pessoa por diagrama**.
* Os dados do caso são sintéticos, mas o hábito vale: antes do `git add`, releia o que vai subir.
