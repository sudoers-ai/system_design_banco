# 🏛️ Banco Sudoers — System Design e Domínio

> **Bloco B6 — Arquitetura Moderna: System Design e Domínio.** Programa de
> Formação Tech Itaú e Impacta. Seis encontros de 3 horas: três aulas
> conceituais, dois workshops práticos e a banca final. Você não precisa
> de Docker nem de nenhum serviço pago: a prática é **projetar, documentar
> e defender** uma arquitetura.

O Banco Sudoers vai lançar no app um produto para **transferir** entre
contas, **acompanhar** saldo e extrato e **avisar** quem envia e quem
recebe. No B5, o time de dados construiu o banco de dados desse produto.
Agora você é a pessoa de arquitetura: vai entender como o negócio
funciona, decidir como o sistema se organiza e provar que ele aguenta
falhas e crescimento.

> 📦 **O que já vem pronto neste repositório:**
>
> * o **[caso](./caso/README.md)**, autossuficiente (não depende dos labs do B5), e a **[ficha de requisitos](./caso/ficha_requisitos.md)** com metas mensuráveis;
> * os **roteiros** dos dois labs e da banca, com tempos, checkpoints e critérios de conclusão;
> * os **templates** de todos os entregáveis: Markdown para glossário, contextos, requisitos, trade-offs e ADRs; `.drawio` para o Event Storming e o C4;
> * as **verificações** da estrutura das entregas (`make conferir`).
>
> O seu trabalho é decidir e justificar, não preencher formulário.

---

## 🎯 O que você vai aprender

| Encontro | Pergunta que você vai saber responder | Com o quê |
|---|---|---|
| Lab 1 | "Como uma transferência acontece de verdade, o que pode dar errado e quem responde por cada parte?" | Event Storming, linguagem ubíqua, bounded contexts, mapa de contextos |
| Lab 2 | "Como o sistema se organiza para não duplicar, mostrar o saldo certo e avisar, mesmo com falhas e 10× mais volume?" | requisitos mensuráveis, C4 (contexto, containers, componentes), análise de falhas, trade-offs, ADRs |
| Banca | "A sua arquitetura é coerente, e você sabe defendê-la quando o cenário muda?" | apresentação em equipe e defesa individual |

Ao final, cada equipe entrega um System Design com **glossário,
mapeamento DDD, requisitos mensuráveis, tabela de trade-offs, diagramas C4,
pelo menos três ADRs e a análise de falhas**.

---

## 🗓️ Os seis encontros

Online, pelo Teams, das 09h às 12h.

| Aula | Formato | Material |
|---|---|---|
| 1 | Slides: DDD e linguagem ubíqua | [o caso](./caso/README.md) e o [glossário inicial](./templates/glossario.md) |
| 2 | **Lab 1 — Mapeamento de domínio** | [labs/1_dominio](./labs/1_dominio/README.md) |
| 3 | Slides: system design e atributos de qualidade | a [ficha de requisitos](./caso/ficha_requisitos.md) |
| 4 | **Lab 2 — Arquitetura C4 e análise de decisões** | [labs/2_arquitetura](./labs/2_arquitetura/README.md) |
| 5 | Slides: ADRs e documentação arquitetural | os [critérios de revisão dos ADRs](./templates/checklist_revisao_adr.md) |
| 6 | **Banca final** | [banca](./banca/README.md) |

As aulas 1, 3 e 5 não têm prática obrigatória. Os entregáveis são
produzidos **nos labs**, aos poucos, e consolidados na banca. Nada fica
para a última hora.

---

## ✅ Pré-requisitos

* [ ] Um **navegador** com acesso ao [draw.io](https://app.diagrams.net) (gratuito, sem conta) e ao quadro colaborativo da turma (Miro ou o homologado pela empresa)
* [ ] **Git**, **Python 3** e **make** (no Windows, no Ubuntu do WSL)
* [ ] Um editor de Markdown (VS Code ou outro)

> **Fez a preparação do B5?** Você já tem tudo. Não precisa subir o
> ambiente Docker do B5 para o B6.

Passo a passo para Windows, Ubuntu e Mac, e o que fazer em computador da
empresa: **[🧰 Ferramentas](./docs/ferramentas.md)**.

---

## ▶️ Começando em 5 minutos

Faça antes da primeira aula.

### 1. Baixe o repositório

```bash
git clone https://github.com/sudoers-ai/system_design_banco.git
cd system_design_banco
```

(No Windows, no terminal do Ubuntu.)

### 2. Confira a máquina

<!-- rodar: shell -->
```bash
make verificar
```

```
Conferindo o ambiente

  ✅ Python 3.10.12
  ✅ git 2.34.1
  ✅ pasta de templates completa
  ✅ entregas/ pronta para receber a pasta da equipe

Tudo certo. Abra o draw.io no navegador: https://app.diagrams.net
```

### 3. Abra um diagrama no draw.io

Em https://app.diagrams.net, escolha **Dispositivo** e **Abrir do
dispositivo**, e abra `templates/diagramas/c4_contexto.drawio`. Se ele
aparecer como na [imagem de exemplo](./templates/diagramas/c4_contexto.png),
está tudo pronto.

### 4. Leia o caso

**[caso/README.md](./caso/README.md)**: 10 minutos. É a base de tudo.

---

## 🗂️ Como o repositório está organizado

| Pasta | O que tem |
|---|---|
| [`caso/`](./caso/README.md) | o enunciado do produto e a ficha de requisitos |
| [`labs/1_dominio/`](./labs/1_dominio/README.md) | Lab 1: roteiro, cartões de situações, como nomear eventos |
| [`labs/2_arquitetura/`](./labs/2_arquitetura/README.md) | Lab 2: roteiro e guia rápido de C4 |
| [`banca/`](./banca/README.md) | roteiro da banca, cartões de mudança de cenário, rubrica, perguntas |
| [`templates/`](./templates/) | os modelos de todos os entregáveis (`.md` e `diagramas/*.drawio`) |
| [`entregas/`](./entregas/README.md) | a pasta de cada equipe (`make equipe`) e como entregar pelo Git |
| [`instrutor/`](./instrutor/README.md) | preparação, cronogramas, guia das aulas conceituais, avaliação |
| [`docs/`](./docs/) | ferramentas, conceitos do bloco, caminho de retomada |
| [`verificacoes/`](./verificacoes/README.md) | as conferências automáticas (e o que elas **não** fazem) |

---

## 🧰 Comandos

```bash
make ajuda                            # lista os comandos
make verificar                        # confere a máquina
make equipe nome=equipe-1             # cria a pasta da equipe a partir dos templates
make conferir nome=equipe-1 lab=1     # confere a estrutura da entrega (lab=1, 2 ou banca)
```

> O `make conferir` confere **arquivos e organização**: o que falta, o que
> ainda tem `(preencha)`, se os diagramas abrem e foram exportados. Ele
> **não avalia a arquitetura**. Isso é papel do instrutor, com a
> [rubrica](./banca/rubrica.md).

---

## 📚 Material de apoio

* [📖 Conceitos do bloco](./docs/conceitos.md): bounded context, C4, ADR, consistência, idempotência... em português claro
* [🗺️ Guia rápido de C4](./labs/2_arquitetura/guia_c4.md): os três níveis e por que "container" não é Docker
* [🔁 Faltei num encontro](./docs/retomada.md): o caminho de retomada para cada aula
* [📏 Rubrica da banca](./banca/rubrica.md): pública desde o primeiro dia
* [🧰 Ferramentas](./docs/ferramentas.md): draw.io, Miro, Git; Windows, Ubuntu, Mac e computador da empresa
* [🏦 O repositório do B5](https://github.com/sudoers-ai/database_engineer_banco): o banco de dados deste mesmo produto
* [👩‍🏫 Material do instrutor](./instrutor/README.md)

**📖 Para ler e assistir** (opcional): [As Rotas do Comércio e os Protocolos da Conexão](https://medium.com/@aquino.vale/cap%C3%ADtulo-2-as-rotas-do-com%C3%A9rcio-e-os-protocolos-da-conex%C3%A3o-5638d79707ac), no Medium, sobre como redes e protocolos ligam sistemas · [📺 vídeo](https://www.youtube.com/watch?v=GS_rhAobD1E&list=PLN6BLxkzCZuM)

---

## 🤝 Contribuição

Antes de enviar uma mudança, rode as verificações de quem mantém o
repositório (sem rede e sem Docker, alguns segundos):

```bash
make checar                          # links, caminhos, templates, diagramas e tempos dos roteiros
python3 verificacoes/autoteste.py    # cria uma equipe de teste e roda os comandos dos roteiros
```

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece pelo [caso](./caso/README.md) e siga para o [Lab 1](./labs/1_dominio/README.md)
