# 🔁 Faltei num encontro: como retomar

> ⬅️ [README principal](../README.md)

O trabalho do B6 é **em equipe** e fica no Git: quem falta não perde os
artefatos, perde a conversa. A retomada é ler o que a equipe produziu,
entender as decisões e conseguir **defendê-las sozinho**, porque a banca
faz perguntas individuais a todos.

> Primeiro passo, sempre: atualize a pasta da equipe.
>
> ```bash
> git fetch turma
> git checkout b6/<equipe>     # o branch da sua equipe
> git pull --no-rebase --no-edit turma b6/<equipe>
> ```
>
> (O nome do remoto e do branch estão em [como entregar](../entregas/README.md#como-entregar-pelo-git).)

---

## Faltei na Aula 1

**DDD e linguagem ubíqua** (conceitual). ⏱️ cerca de 45 min.

1. Leia [o caso](../caso/README.md) inteiro.
2. Leia, nos [conceitos](./conceitos.md), as linhas marcadas com a aula 1:
   DDD, subdomínio, linguagem ubíqua, bounded context, mapa de contextos,
   evento de domínio, Event Storming.
3. Abra o [template do glossário](../templates/glossario.md) e tente
   escrever, sozinho, a definição dos termos marcados com 📌. Em especial:
   qual a diferença entre **transferência solicitada** e **transferência
   efetivada**? **Saldo** e **saldo disponível** são a mesma coisa neste
   produto?
4. Leia as [orientações para nomear eventos](../labs/1_dominio/nomeando_eventos.md).

Pronto para o Lab 1.

## Faltei no Lab 1

**Domínio e responsabilidades.** ⏱️ cerca de 1 hora.

1. Faça a retomada da Aula 1, se ainda não fez.
2. Leia o [roteiro do Lab 1](../labs/1_dominio/README.md) e os
   [cartões de situações](../labs/1_dominio/cartoes_situacoes.md).
3. Abra o que a equipe produziu, em `entregas/<equipe>/lab1/`: o quadro
   exportado, o glossário, o mapa de contextos, as questões e decisões e o
   ADR-001.
4. Responda, por escrito, para você mesmo:
   * Que eventos acontecem num **timeout depois da confirmação** (cartão 4)?
   * Por que a equipe separou os contextos **assim**? Que alternativa foi
     descartada?
   * Que dúvida continua em aberto, e quem decide?
5. Leve à equipe, no começo do Lab 2, **uma observação** sobre o que leu
   (algo que não ficou claro). Isso vale como a sua revisão do Lab 1.

## Faltei na Aula 3

**System design e atributos de qualidade** (conceitual). ⏱️ cerca de 45 min.

1. Leia a [ficha de requisitos](../caso/ficha_requisitos.md) com calma,
   incluindo "De onde saem as contas".
2. Leia, nos [conceitos](./conceitos.md), as linhas marcadas com a aula 3:
   atributo de qualidade, disponibilidade, latência, p95/p99, consistência
   forte e eventual, síncrono e assíncrono, monólito modular,
   microsserviços, réplica, cache, outbox, idempotência, timeout,
   trade-off.
3. Faça as contas: quanto tempo fora por mês cabe em 99,9%? Quantos avisos
   por segundo há no pico com 10×, e o que isso tem a ver com o limite do
   provedor?
4. Leia o [guia rápido de C4](../labs/2_arquitetura/guia_c4.md).

Pronto para o Lab 2.

## Faltei no Lab 2

**Arquitetura e decisões.** ⏱️ cerca de 1h30.

1. Faça a retomada da Aula 3, se ainda não fez.
2. Leia o [roteiro do Lab 2](../labs/2_arquitetura/README.md).
3. Abra o que a equipe produziu, em `entregas/<equipe>/lab2/` e
   `entregas/<equipe>/adr/`: os três C4 exportados, a sequência, as
   perguntas da arquitetura, a tabela de trade-offs e os ADRs.
4. Siga uma transferência pelos diagramas, do app ao banco e aos avisos,
   e responda sozinho às **sete perguntas** de
   `perguntas_arquitetura.md` antes de ler as respostas da equipe.
   Compare. Onde você responderia diferente?
5. Escolha **um ADR** e explique-o em voz alta, em 2 minutos, para alguém
   da equipe (ou grave para você mesmo).
6. Leve as divergências à equipe antes da banca.

## Faltei na Aula 5

**ADRs e documentação arquitetural** (conceitual). ⏱️ cerca de 30 min.

1. Leia os [critérios de revisão dos ADRs](../templates/checklist_revisao_adr.md).
2. Passe os critérios num ADR da sua equipe e anote o que falta.
3. Leia o [roteiro da banca](../banca/README.md), a [rubrica](../banca/rubrica.md)
   e os [cartões de mudança de cenário](../banca/cartoes_cenario.md).
4. Combine com a equipe a sua parte nos 12 minutos (`banca/apresentacao.md`).

## Vou faltar na banca

A banca é a avaliação do bloco e tem **defesa individual**. Avise o
instrutor **antes**: a reposição (data, formato) segue a regra da
coordenação do programa.

---

## Treine a defesa individual

Qualquer que seja o encontro perdido, antes da banca você deve conseguir
responder, **sem ler**, pelo menos estas cinco perguntas do
[banco de perguntas](../banca/perguntas_individuais.md): 1, 12, 21, 23
e 25.
