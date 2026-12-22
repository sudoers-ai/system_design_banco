# 🏛️ Banco Sudoers — System Design e Domínio

> 🗺️ **Na Jornada, este curso é «A transferência que precisa aguentar».** Você vai entender como o negócio funciona, decidir como o sistema se organiza e provar que ele aguenta falhas e crescimento.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/system_design_banco) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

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
> * as **verificações** da estrutura das entregas (`make conferir`);
> * o **[passo a passo](#-na-jornada-você-faz-sozinho)** para quem faz sozinho e nove **[chamados do dia a dia](./cenarios/README.md)**.
>
> O seu trabalho é decidir e justificar, não preencher formulário.

---

## 🧭 Na Jornada: você faz sozinho

Na Jornada de Dados não há equipe nem banca: o projeto é seu, na pasta
`entregas/meu`, e cada etapa tem a sua prova. Onde um roteiro de lab diz
"a equipe", leia "você".

```bash
make subir            # cria a sua pasta (não liga servidor nenhum)
make conferir e=1     # confere a etapa 1
make status           # o que já passou, o que conta e o que é extra
```

| Etapa | O que você faz | Conta? | A prova |
|---|---|---|---|
| 0 | [Começar](./trilha/00_comecar/README.md) | base | `make conferir e=0` |
| 1 | [O quadro da transferência](./trilha/01_quadro/README.md) | **conta** | `make conferir e=1` |
| 2 | [A linguagem do negócio](./trilha/02_glossario/README.md) | **conta** | `make conferir e=2` |
| 3 | [Os contextos e o primeiro ADR](./trilha/03_contextos/README.md) | **conta** | `make conferir e=3` |
| 4 | [Requisitos e contas](./trilha/04_requisitos/README.md) | **conta** | `make conferir e=4` |
| 5 | [C4 de contexto](./trilha/05_c4_contexto/README.md) | **conta** | `make conferir e=5` |
| 6 | [C4 de containers e os donos dos dados](./trilha/06_c4_containers/README.md) | **conta** | `make conferir e=6` |
| 7 | [C4 de componentes](./trilha/07_c4_componentes/README.md) | **conta** | `make conferir e=7` |
| 8 | [O fluxo, as falhas e as sete perguntas](./trilha/08_falhas/README.md) | **conta** | `make conferir e=8` |
| 9 | [Trade-offs e ADRs](./trilha/09_decisoes/README.md) | **conta** | `make conferir e=9` |
| 10 | [Revisar o próprio trabalho](./trilha/10_revisao/README.md) | extra | `make conferir e=10` |
| 11 | [Preparar a defesa](./trilha/11_defesa/README.md) | extra | `make conferir e=11` |

São **9 etapas que contam**. Depois (ou no meio), os
**[chamados do dia a dia](./cenarios/README.md)**: três Júnior, três Pleno e três Sênior, com
problemas de verdade do mesmo sistema (`make cenarios`).

A conferência vê se o que cada etapa pede está lá. Ela não diz se a sua
decisão é a melhor: em arquitetura há mais de uma resposta certa. Antes de
dar por pronto, passe pelo [checklist](./docs/checklist.md). No Windows, comece
pelo [guia do WSL2](./docs/windows.md).

---

## 🎯 O que você vai aprender

Os encontros e a banca abaixo são o formato das turmas em equipe.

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

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/system_design_banco.git
cd system_design_banco
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/system_design_banco ~/jornada/` (se você baixou em outro lugar, troque `~/system_design_banco` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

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
| [`trilha/`](./trilha/00_comecar/README.md) | o passo a passo de quem faz sozinho, uma pasta por etapa |
| [`cenarios/`](./cenarios/README.md) | os chamados do dia a dia (`make cenario c=j1`) |
| [`entregas/`](./entregas/README.md) | a sua pasta (`make subir`) ou a de cada equipe (`make equipe`) e como entregar pelo Git |
| [`instrutor/`](./instrutor/README.md) | preparação, cronogramas, guia das aulas conceituais, avaliação |
| [`docs/`](./docs/) | ferramentas, conceitos do bloco, caminho de retomada |
| [`verificacoes/`](./verificacoes/README.md) | as conferências automáticas (e o que elas **não** fazem) |

---

## 🧰 Comandos

```bash
make ajuda                            # lista os comandos
make verificar                        # confere a máquina
make subir                            # sozinho: cria entregas/meu
make conferir e=1                     # sozinho: confere uma etapa
make status                           # sozinho: etapas feitas, que contam e extras
make cenario c=j1                     # abre um chamado (c=0 desfaz os abertos)
make dica c=j1                        # a próxima dica (são 3)
make conferir c=j1                    # confere o chamado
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
* [✅ Checklist antes de dar por pronto](./docs/checklist.md)
* [🪟 Windows com WSL2](./docs/windows.md)
* [🧰 Ferramentas](./docs/ferramentas.md): draw.io, Miro, Git; Windows, Ubuntu, Mac e computador da empresa
* [🏦 O repositório do B5](https://github.com/sudoers-ai/database_engineer_banco): o banco de dados deste mesmo produto
* [👩‍🏫 Material do instrutor](./instrutor/README.md)

## 📺 Recursos complementares

Opcional: para ver o assunto explicado de outro jeito, no canal.

| Quando | Aula |
|---|---|
| Antes de começar | [Capítulo 02 - As Rotas do Comércio e os Protocolos da Conexão](https://www.youtube.com/watch?v=GS_rhAobD1E&list=PLN6BLxkzCZuM) |
| Etapa 4 e chamados `s1` e `s3` | [NoSQL na Prática \| Aula 11 – Teorema CAP: consistência, disponibilidade e tolerância a partições](https://www.youtube.com/watch?v=6-USXehk-xk) |
| Etapa 4 | [DBRE com PostgreSQL \| Aula 03 – Confiabilidade, monitoramento e observabilidade](https://www.youtube.com/watch?v=UJb3nFhQ34s) |
| Etapa 6 | [DBRE com PostgreSQL \| Aula 02 – Banco ou aplicação: quem leva a culpa e o papel do DBRE](https://www.youtube.com/watch?v=1NKde0WwIb8) |
| Etapa 6 e chamado `s1` | [NoSQL na Prática \| Aula 18 – Replicação e sharding: como escalar leitura e escrita (base do MongoDB)](https://www.youtube.com/watch?v=jRneTpNoCb0) |
| Etapa 8 e chamado `s2` | [DBRE com PostgreSQL \| Aula 23 – Durabilidade, WAL e streaming: ler o log para fazer CDC](https://www.youtube.com/watch?v=lddXcbE1zPs) |
| Etapa 8 e chamado `s2` | [DBRE com PostgreSQL \| Aula 51 – Réplica fora do ar e réplica síncrona: o que acontece com o primário](https://www.youtube.com/watch?v=wvbYRaL7_10) |
| Chamado `s2` | [DBRE com PostgreSQL \| Aula 48 – Log shipping x streaming: latência, RPO, failover e failback](https://www.youtube.com/watch?v=nl3nCJ2iUKg) |
| Chamado `s2` | [DBRE com PostgreSQL \| Aula 53 – Failover manual: promover a réplica, timeline e que ficou para trás](https://www.youtube.com/watch?v=c7_klZschnw) |
| Etapa 9 | [NoSQL na Prática \| Aula 12 – CAP na prática: AP, CP, CA e o PACELC](https://www.youtube.com/watch?v=tyFp53i6Fzw) |

📖 Para ler: [As Rotas do Comércio e os Protocolos da Conexão](https://medium.com/@aquino.vale/cap%C3%ADtulo-2-as-rotas-do-com%C3%A9rcio-e-os-protocolos-da-conex%C3%A3o-5638d79707ac), no Medium, sobre como redes e protocolos ligam sistemas.

---

## 🤝 Contribuição

Antes de enviar uma mudança, rode as verificações de quem mantém o
repositório (sem rede e sem Docker, alguns segundos):

```bash
make checar                          # links, caminhos, templates, diagramas e tempos dos roteiros
python3 verificacoes/autoteste.py    # cria uma equipe de teste e roda os comandos dos roteiros
make testar-sem-solucao SIM=1        # a prova pública (apaga entregas/meu e chamados/)
```

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece pelo [caso](./caso/README.md). Sozinho, siga para a [etapa 0](./trilha/00_comecar/README.md); em equipe, para o [Lab 1](./labs/1_dominio/README.md)
