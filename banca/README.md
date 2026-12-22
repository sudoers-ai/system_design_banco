# 🎓 Banca final — System Design do Banco Sudoers

> A banca é uma opção das turmas em equipe. Para quem faz sozinho, na Jornada,
> ela não entra na conta: veja o [passo a passo](../README.md#-na-jornada-você-faz-sozinho).

> ⬅️ Anterior: [Lab 2 — Arquitetura e decisões](../labs/2_arquitetura/README.md) · [README principal](../README.md) · Aula 6 · ⏱️ 180 min

> **A pergunta da banca:** "A arquitetura da sua equipe é coerente, do
> domínio aos ADRs, e cada pessoa sabe defendê-la quando o cenário muda?"

Cada equipe apresenta o **System Design completo**: domínio, requisitos,
diagramas C4, trade-offs, ADRs e o comportamento diante de falhas. Depois,
**todos os integrantes** respondem perguntas individualmente, incluindo um
cartão de mudança de cenário sorteado na hora.

> **Não há arquitetura certa.** Soluções diferentes são aceitas quando as
> decisões são coerentes com os requisitos e bem justificadas. A banca
> avalia a coerência e a defesa, não a semelhança com uma resposta.

**Objetivos**

* consolidar os artefatos dos dois labs num conjunto coerente;
* apresentar a arquitetura em 12 minutos, do negócio aos detalhes;
* defender individualmente as decisões diante de perguntas e de mudanças de cenário;
* comparar soluções diferentes para o mesmo problema.

**Pré-requisitos**

* os entregáveis dos Labs 1 e 2 no Git, com a revisão cruzada respondida;
* os ADRs revisados com os [critérios da Aula 5](../templates/checklist_revisao_adr.md) (pode ser na consolidação);
* o roteiro da apresentação em `entregas/<equipe>/banca/apresentacao.md` ([template](../templates/apresentacao.md));
* todos os integrantes com câmera e microfone funcionando no Teams.

| Bloco | Atividade | Tempo |
|---|---|---|
| [Abertura](#abertura) | Abertura: regras, ordem e sorteio | 10 min |
| [Consolidação](#consolidação-final) | Consolidação final nas salas das equipes | 20 min |
| [Apresentações](#apresentações-e-perguntas) | Cinco equipes: 12 min de apresentação + 13 min de perguntas | 125 min |
| [Feedback](#feedback-e-comparação) | Feedback e comparação das soluções | 25 min |

---

## Abertura

⏱️ 10 min · sala principal

O instrutor:

1. relembra as regras: 12 minutos de apresentação **cronometrados**, todos
   os integrantes falam, todos respondem perguntas individuais;
2. mostra a [rubrica](./rubrica.md) (ela é pública);
3. sorteia a **ordem** das equipes;
4. explica os [cartões de mudança de cenário](./cartoes_cenario.md): o
   cartão de cada equipe é sorteado **na hora**, depois da apresentação.

## Consolidação final

⏱️ 20 min · salas simultâneas

Último ajuste da equipe. Prioridades, nesta ordem:

1. **Coerência:** o glossário, os diagramas, a tabela de trade-offs e os
   ADRs dizem a mesma coisa? (o mesmo nome para o mesmo container, a mesma
   decisão em todos os lugares)
2. **ADRs:** passe os [critérios de revisão](../templates/checklist_revisao_adr.md)
   nos três ADRs principais.
3. **Exportações:** todo `.drawio` mudado foi exportado de novo?
4. **Roteiro:** quem fala o quê nos 12 minutos (`banca/apresentacao.md`).
5. **Entrega:** confira e envie.

<!-- rodar: shell -->
```bash
make conferir nome=equipe-exemplo lab=banca
```

> Troque `equipe-exemplo` pelo nome da sua equipe. O `lab=banca` confere
> tudo: Lab 1, Lab 2, os ADRs e o roteiro da apresentação. Depois,
> `git add -f`, `git commit` e `git push`, como em
> [como entregar](../entregas/README.md#como-entregar-pelo-git).

✅ **Checkpoint da consolidação:** `make conferir nome=<equipe> lab=banca`
sem ❌; os três ADRs passaram nos critérios de revisão; o roteiro diz quem
fala o quê; a última versão está no Git.

## Apresentações e perguntas

⏱️ 125 min · sala principal · 25 min por equipe

| Min (de cada equipe) | O que acontece | Quem |
|---|---|---|
| 0–12 | **Apresentação**: produto e domínio → requisitos → C4 (contexto, containers, componentes) → falhas → trade-offs e ADRs | todos os integrantes falam |
| 12–17 | **Cartão de mudança de cenário**: o instrutor sorteia um cartão e uma pessoa para responder primeiro; as outras complementam depois | uma pessoa sorteada, depois a equipe |
| 17–25 | **Perguntas individuais**: pelo menos uma por integrante, sobre qualquer artefato | cada pessoa responde **sozinha** |

* As perguntas vêm do [banco de perguntas](./perguntas_individuais.md) e
  dos próprios artefatos da equipe. Quem apresentou pouco também responde.
* Enquanto uma equipe apresenta, as outras assistem com a câmera ligada e
  anotam **uma pergunta** para a equipe; o instrutor pode usar algumas.
* Responder "não sei, mas eu procuraria em..." é melhor do que inventar.

**Exemplo parcial de resposta a um cartão** (formato, de uma arquitetura
hipotética, sobre o cartão C1):

> "No nosso C4 de containers, os três pedidos chegam a instâncias
> diferentes da API de entrada. As três chamam a função de transferência
> no banco financeiro, onde a chave da solicitação é única (ADR-004): a
> primeira grava, as outras duas esperam e recebem a mesma transferência
> (sequência, passo 3). Os avisos foram gravados uma vez, junto com a
> transferência (ADR-003). O risco que aceitamos é..."

Ela aponta o **container**, o **passo** e o **ADR**, diz o estado final e
termina reconhecendo um limite.

## Feedback e comparação

⏱️ 25 min · sala principal

O instrutor compara as soluções lado a lado, sem eleger uma vencedora:

1. **Onde as equipes decidiram diferente** (organização, comunicação,
   armazenamento) e **por quê** cada escolha era defensável;
2. o que **todas** resolveram bem, e o problema que mais equipes deixaram
   em aberto;
3. o que mudaria com os números do cenário 10×;
4. feedback individual combinado com cada pessoa (no chat privado ou
   depois da aula).

---

## 📦 O que a equipe entrega na banca

O **System Design final consolidado**, em `entregas/<equipe>/`:

| Artefato | Onde |
|---|---|
| Quadro de domínio e glossário | `lab1/event_storming.*`, `lab1/glossario.md` |
| Mapeamento DDD (contextos e relações) | `lab1/mapa_contextos.md` |
| Requisitos mensuráveis | `lab2/requisitos.md` |
| Diagramas C4 (editáveis e exportados) | `lab2/c4_*.drawio` e `lab2/c4_*.png` |
| Comportamento diante de falhas | `lab2/sequencias.md`, `lab2/perguntas_arquitetura.md` |
| Tabela de trade-offs | `lab2/tradeoffs.md` |
| Pelo menos três ADRs | `adr/` |
| Roteiro da apresentação e o que mudou | `banca/apresentacao.md` |

## ✔️ Critérios de conclusão

* [ ] a equipe apresentou dentro dos 12 minutos, com todos os integrantes falando;
* [ ] cada integrante respondeu pelo menos uma pergunta individual;
* [ ] a equipe respondeu ao cartão de mudança de cenário;
* [ ] o System Design final está no Git e `make conferir nome=<equipe> lab=banca` não mostra ❌.

A avaliação segue a [rubrica](./rubrica.md). O critério oficial de
aprovação do bloco é o da Impacta.
