# 1️⃣ Lab 1 — Domínio e responsabilidades

> ⬅️ [README principal](../../README.md) · Lab 1 de 2 · Aula 2 (04/12/2026) · ⏱️ 180 min

> **A pergunta do negócio:** "Como uma transferência acontece de verdade,
> o que pode dar errado no caminho e quem responde por cada parte?"

Hoje ninguém desenha caixas de sistema. Você vai entender como o negócio
funciona **antes** de escolher uma arquitetura: os acontecimentos de uma
transferência, quem os provoca, que regras decidem, o que pode dar errado e
onde estão as fronteiras naturais do domínio. O resultado é o mapa que o
Lab 2 transforma em arquitetura.

**Objetivos**

* descrever o fluxo de transferência como uma sequência de **eventos de negócio**;
* ligar cada evento ao **comando** que o provoca, ao **ator** que decide e às **regras** que valem;
* explorar as **exceções** (saldo insuficiente, conta bloqueada, repetição, timeout, aviso que falha) e registrar as **dúvidas**;
* construir a **linguagem ubíqua** do produto num glossário;
* propor **bounded contexts** com responsabilidades e relações justificadas;
* registrar as primeiras **decisões** e as questões que continuam em aberto.

**Pré-requisitos**

* [O caso](../../caso/README.md) — dá para ler nos primeiros 15 minutos, mas chegar com ele lido ajuda;
* a Aula 1 (DDD e linguagem ubíqua). Faltou? [Caminho de retomada](../../docs/retomada.md#faltei-na-aula-1);
* a equipe formada (até 5 pessoas) e a sala da equipe no Teams;
* o quadro da equipe: no **Miro** (ou no quadro colaborativo homologado), ou no arquivo [`event_storming.drawio`](../../templates/diagramas/event_storming.drawio) (veja [Ferramentas](../../docs/ferramentas.md#o-quadro-de-event-storming));
* a pasta de entregas da equipe criada **por uma pessoa** da equipe (2 min, de preferência antes da aula):

<!-- rodar: shell -->
```bash
make equipe nome=equipe-exemplo
```

> Troque `equipe-exemplo` pelo nome que o instrutor der à sua equipe (ex.:
> `equipe-1`). O comando copia todos os templates para
> `entregas/<nome>/` e não apaga nada que já exista.

| Seção | Atividade | Tempo |
|---|---|---|
| [1.1](#11-o-caso-os-atores-e-os-objetivos) | Leitura do caso, atores e objetivos | 15 min |
| [1.2](#12-os-acontecimentos-da-transferência) | Acontecimentos do fluxo de transferência | 40 min |
| [1.3](#13-comandos-regras-e-resultados) | Comandos, regras e resultados | 30 min |
| [1.4](#14-exceções-e-dúvidas) | Exceções e dúvidas | 30 min |
| [1.5](#15-bounded-contexts-e-relações) | Bounded contexts e relações | 35 min |
| [1.6](#16-revisão-cruzada-e-registro-de-decisões) | Revisão cruzada e registro de decisões | 30 min |

> 🧑‍💻 **Aula online.** O instrutor abre o lab na sala principal do Teams e
> depois distribui as equipes em **salas simultâneas**. Uma pessoa da equipe
> compartilha a tela com o quadro; todas editam o quadro ao mesmo tempo
> (Miro) ou se revezam (draw.io). O glossário e os outros arquivos
> Markdown podem ser preenchidos em paralelo, cada pessoa num arquivo
> ([trabalho em paralelo](../../entregas/README.md#trabalho-em-paralelo)).
> Dúvida que trava a equipe: chame o
> instrutor ou o assistente pelo chat da reunião.

---

## 1.1 O caso, os atores e os objetivos

⏱️ 15 min · individual, depois na equipe

1. Leia [o caso](../../caso/README.md) inteiro (10 min). Preste atenção na
   tabela **"O que já existe (B5) e o que é proposta (B6)"**.
2. Na equipe (5 min), combinem:
   * quem são os **atores** (pessoas e sistemas) e o que cada um quer;
   * quais dos objetivos O1 a O5 são mais difíceis de cumprir, e por quê;
   * quem vai **compartilhar a tela** e quem vai **anotar o glossário**
     enquanto o quadro anda (o glossário cresce durante o lab inteiro, não
     só no fim).
3. Abra o quadro da equipe. Ele já vem com a **legenda**:

| Cor | Tipo de nota | O que escrever | Exemplo (de outro fluxo) |
|---|---|---|---|
| 🟧 laranja | **Evento** | algo que **aconteceu** no negócio, no passado | `Conta bloqueada` |
| 🟦 azul | **Comando** | a **intenção** de alguém, no imperativo | `Bloquear conta` |
| 🟨 amarelo | **Ator** | **quem** dá o comando (pessoa ou papel) | `Analista de prevenção a fraudes` |
| 🟪 lilás | **Regra** | o que **decide** ou o que acontece **automaticamente** ("sempre que...") | `Só conta ativa pode ser bloqueada` |
| 🟩 verde | **Resultado / informação** | o que alguém **vê** ou **consulta** para decidir | `Situação da conta` |
| 🩷 rosa | **Sistema externo** | sistema fora do produto que participa | `Cadastro de clientes e contas` |
| 🟥 vermelho | **Dúvida** | pergunta sem resposta, risco, discordância | `Bloqueio interrompe transferência em andamento?` |

> Usando o Miro: crie as notas com essas cores. Usando o draw.io: duplique
> as notas da legenda (`Ctrl+D`; no Mac, `Cmd+D`) e arraste. Detalhes em
> [Ferramentas](../../docs/ferramentas.md#o-quadro-de-event-storming).

✅ **Checkpoint 1.1:** a equipe sabe dizer, em uma frase, o que o produto
faz e para quem; o quadro está aberto e compartilhado.

---

## 1.2 Os acontecimentos da transferência

⏱️ 40 min · equipe

**Só eventos (laranja), por enquanto.** Nada de comandos, sistemas ou
setas.

1. **Tempestade (15 min).** Cada pessoa escreve, em silêncio, todos os
   eventos que imagina no fluxo de transferência, do momento em que o
   cliente decide transferir até o momento em que os dois lados sabem que
   o dinheiro mudou de conta. Não discuta ainda; repetição não tem
   problema.
2. **Linha do tempo (15 min).** Coloquem os eventos da esquerda para a
   direita, na ordem em que acontecem. Juntem os repetidos. Quando dois
   nomes parecerem a mesma coisa, discutam: **são mesmo** a mesma coisa?
3. **Revisão dos nomes (10 min).** Passem cada nota pelas
   **[orientações para nomear eventos](./nomeando_eventos.md)**. Reescrevam
   os nomes técnicos ("Registro inserido", "API chamada") como
   acontecimentos do negócio.

**Exemplo parcial.** O primeiro evento do fluxo pode ser
`Transferência solicitada`. E o último? Há um só "último"?

> 💡 Quando aparecer uma palavra que a equipe usa com sentidos diferentes
> ("confirmada", "processada", "conta", "saldo"), **pare e anote no
> glossário** (`entregas/<equipe>/lab1/glossario.md`). É a linguagem
> ubíqua nascendo.

✅ **Checkpoint 1.2:** uma linha do tempo do **fluxo principal** (a
transferência que dá certo), com pelo menos 6 eventos nomeados como
acontecimentos do negócio, e pelo menos 3 termos novos no glossário.

---

## 1.3 Comandos, regras e resultados

⏱️ 30 min · equipe

Agora, para cada evento da linha do tempo, pergunte **o que o provocou**:

1. **Comando (azul):** que intenção causou o evento? Escreva no imperativo,
   à esquerda do evento.
2. **Ator (amarelo):** quem deu o comando? Cole junto do comando. Se o
   evento acontece **sozinho** em reação a outro, não há ator: é uma
   **regra** (lilás), do tipo "sempre que X, então Y".
3. **Regras (lilás):** que regras de negócio decidem se o comando vira o
   evento? Cite o número (R1 a R15).
4. **Resultado / informação (verde):** o que o ator **precisa ver** para
   decidir, ou o que passa a ver depois?
5. **Sistemas externos (rosa):** onde o fluxo depende de algo fora do
   produto (Login Sudoers, Cadastro, Provedor de notificações)?

**Exemplo parcial** (o fluxo do **bloqueio**, não o da transferência):

```
[Analista de prevenção a fraudes] → (Bloquear conta) → «Só conta ativa pode ser bloqueada (hipótese: confirmar com o negócio)» → 🟧 Conta bloqueada → 🟩 Situação da conta: bloqueada
                                                                                          └→ «Sempre que uma conta é bloqueada, novas transferências dela e para ela são recusadas (R4)»
```

> **Cuidado com o "sistema" como ator.** "O sistema debita a conta" esconde
> a decisão. Pergunte: **por que** debita? Porque uma regra mandou, ou
> porque alguém pediu?

✅ **Checkpoint 1.3:** todo evento do fluxo principal tem o comando ou a
regra que o provoca; as regras R4, R7, R8 e R9 aparecem no quadro; pelo
menos um sistema externo está no lugar certo.

---

## 1.4 Exceções e dúvidas

⏱️ 30 min · equipe · cerca de 6 min por cartão

O fluxo feliz é a parte fácil. Abra os
**[cartões de situações](./cartoes_situacoes.md)** e passe pelos cinco:

| Cartão | Situação |
|---|---|
| 1 | Saldo insuficiente |
| 2 | Conta bloqueada |
| 3 | Solicitação repetida |
| 4 | Timeout depois da confirmação |
| 5 | Falha no aviso |

Para cada cartão, coloque no quadro, **abaixo** do fluxo principal:

* os **eventos** novos que a situação cria (eles também têm nome de negócio);
* as **regras** que decidem o que acontece;
* o que o **cliente vê** (verde);
* as **dúvidas** (vermelho) que a equipe não sabe responder. **Dúvida não é
  defeito**: é o que o negócio ainda precisa decidir, e vale ponto na
  banca quando bem formulada.

Leve as dúvidas para `entregas/<equipe>/lab1/questoes_decisoes.md`
(seção 1) enquanto elas aparecem.

✅ **Checkpoint 1.4:** os cinco cartões têm pelo menos um evento ou uma
regra no quadro; há pelo menos 3 dúvidas registradas, com quem poderia
respondê-las.

---

## 1.5 Bounded contexts e relações

⏱️ 35 min · equipe

Olhe o quadro de longe. Que partes **mudam juntas**, falam a **mesma
língua** e têm o **mesmo dono**? Desenhe fronteiras em volta delas.

1. **Agrupe (15 min).** Desenhe no quadro um contorno em volta de cada
   grupo de notas e dê um nome. Use estas pistas:
   * **a língua muda:** a mesma palavra quer dizer outra coisa (para o
     Login, "conta" é o acesso ao app; para o banco, é agência e número);
   * **as regras andam juntas:** o que precisa ser verdade **ao mesmo
     tempo** (débito e crédito, R8) dificilmente fica em lados opostos de
     uma fronteira;
   * **o dono é outro:** quem decide sobre aquilo? Quem responderia por
     um erro ali?
   * **o ritmo é outro:** o que muda toda semana (texto do aviso) e o que
     quase nunca muda (a regra do saldo).
2. **Preencha o mapa (20 min)** em `entregas/<equipe>/lab1/mapa_contextos.md`:
   para cada contexto, a responsabilidade em uma frase, os termos próprios,
   os dados que ele guarda, as regras que ele garante e os eventos que
   publica ou consome, e se ele é **núcleo, suporte ou genérico**. Depois,
   as **relações** entre os contextos (quem depende de quem e de que tipo
   é a relação). Se quiser o desenho, use
   [`mapa_contextos.drawio`](../../templates/diagramas/mapa_contextos.drawio).

**Exemplo parcial** (uma linha do mapa, de um contexto que **não é** do
produto):

| Contexto | Responsabilidade | Termos próprios | Dados que guarda | Por que é separado |
|---|---|---|---|---|
| Identidade (Login Sudoers) | saber quem é a pessoa usando o app | usuário, sessão, token, "conta de acesso" | credenciais, sessões | outro dono, outra língua ("conta" aqui não é conta bancária) e outro ritmo |

> ⚠️ **Duas armadilhas que a banca vai perguntar:**
>
> * **Um contexto por tabela.** `clientes`, `contas`, `transferencias` e
>   `lancamentos` são tabelas do B5, não contextos. Um contexto agrupa
>   linguagem e regras; ele pode ter várias tabelas, e uma tabela pode
>   interessar a vários contextos (com donos diferentes).
> * **Um microsserviço por contexto.** Contexto é uma fronteira de
>   **modelo e linguagem**, não de implantação. Como os contextos viram
>   aplicações (uma só, várias) é uma decisão do **Lab 2**, com ADR.
>
> Não existe um mapa certo. Existe mapa **justificado**: para cada
> fronteira, a equipe sabe dizer por que aquilo não está junto com o
> vizinho.

✅ **Checkpoint 1.5:** de 3 a 6 contextos nomeados, cada um com
responsabilidade em uma frase; cada relação tem um tipo e um motivo; a
classificação (núcleo, suporte ou genérico) está escrita.

---

## 1.6 Revisão cruzada e registro de decisões

⏱️ 30 min · 15 min de revisão + 15 min de registro

**Revisão cruzada em carrossel (15 min).** Cada equipe escolhe **duas
revisoras**. O instrutor as move para a sala da **equipe seguinte** (as
revisoras da 1 vão para a sala da 2, as da 2 para a 3, ..., as da última
para a 1). As outras pessoas ficam na própria sala e apresentam o trabalho
às revisoras que chegam. Assim, toda equipe revisa e é revisada **ao mesmo
tempo**.

| Min | O que acontece |
|---|---|
| 0–5 | a equipe revisada mostra o quadro e o mapa de contextos |
| 5–15 | as revisoras aplicam o **[checklist de revisão do Lab 1](../../templates/checklist_revisao_lab1.md)**, conversam e escrevem as observações em `entregas/<equipe-revisada>/lab1/revisao_cruzada.md` (na tela da equipe revisada, ou como comentário no pull request) |

As revisoras voltam para a sala da própria equipe no registro de decisões.

> Revisar não é corrigir. A revisora aponta o que **não está claro** ou
> **não está justificado**; quem decide mudar é a equipe revisada.

**Registro de decisões (15 min).** De volta à sala da equipe:

1. Respondam às observações da revisão na última coluna do
   `revisao_cruzada.md` (aceita, recusada por quê, ou pendente).
2. Fechem o `questoes_decisoes.md`: as **questões em aberto** (com quem
   decidiria cada uma) e as **decisões iniciais** (o que a equipe já
   decidiu e por quê).
3. Comecem o **ADR 001**, sobre as fronteiras dos contextos:
   `entregas/<equipe>/adr/ADR-001-fronteiras-dos-contextos.md`. Basta o
   contexto, a decisão e as alternativas consideradas; ele será revisado
   no Lab 2 e na Aula 5.
4. **Exporte o quadro** (PNG ou PDF) para
   `entregas/<equipe>/lab1/event_storming.png` (ou `.pdf`). Se usou o
   Miro, ponha também o link do quadro no `README.md` da equipe. Como
   exportar: [Ferramentas](../../docs/ferramentas.md#exportar).

### Confira a entrega

🖥️ **No seu terminal**, na pasta do repositório:

<!-- rodar: shell -->
```bash
make conferir nome=equipe-exemplo lab=1
```

```
Conferindo entregas/equipe-exemplo (lab 1)

Lab 1
  ⚠️  README.md: 10 campo(s) "(preencha)"
  ❌ quadro de Event Storming não encontrado: edite lab1/event_storming.drawio ou exporte o quadro do Miro para lab1/event_storming.png (ou .pdf)
  ⚠️  lab1/glossario.md: 57 campo(s) "(preencha)"
...
Isto confere a presença e a organização dos arquivos.
A qualidade do domínio e da arquitetura é avaliada pelo instrutor.
```

Essa é a saída de uma pasta **recém-criada**, antes do lab. Os ⚠️ somem à medida que os arquivos são preenchidos. O ❌ do quadro some
quando a equipe edita o `event_storming.drawio` ou exporta o quadro do
Miro. Outro ❌ quer dizer arquivo faltando ou diagrama que não abre.

> O `make conferir` confere **arquivos**, não ideias: um mapa com tudo
> preenchido pode estar mal justificado. Quem avalia o conteúdo é o
> instrutor, com a [rubrica da banca](../../banca/rubrica.md).

Depois, entregue pelo Git: [como entregar](../../entregas/README.md#como-entregar-pelo-git).

---

## 📦 Entregáveis do Lab 1

| Entregável | Arquivo em `entregas/<equipe>/` | Template |
|---|---|---|
| Quadro de Event Storming | `lab1/event_storming.drawio` **ou** o link do Miro no `README.md`, e a exportação `lab1/event_storming.png` (ou `.pdf`) | [event_storming.drawio](../../templates/diagramas/event_storming.drawio) |
| Glossário revisado | `lab1/glossario.md` | [glossario.md](../../templates/glossario.md) |
| Bounded contexts com responsabilidades justificadas | `lab1/mapa_contextos.md` (e, se quiser, `lab1/mapa_contextos.drawio` + exportação) | [mapa_contextos.md](../../templates/mapa_contextos.md) |
| Questões em aberto e decisões iniciais | `lab1/questoes_decisoes.md` e o rascunho de `adr/ADR-001-fronteiras-dos-contextos.md` | [questoes_decisoes.md](../../templates/questoes_decisoes.md), [adr.md](../../templates/adr.md) |
| Revisão cruzada recebida | `lab1/revisao_cruzada.md` | [checklist_revisao_lab1.md](../../templates/checklist_revisao_lab1.md) |

## ✔️ Critérios de conclusão

O Lab 1 está concluído quando:

* [ ] o quadro tem o fluxo principal e os cinco cartões de situação, e está exportado;
* [ ] todo evento tem nome de acontecimento do negócio, no passado;
* [ ] o glossário tem pelo menos 10 termos, com as ambiguidades resolvidas (ou registradas como dúvida);
* [ ] cada contexto tem responsabilidade, dados e regras, e cada fronteira tem justificativa;
* [ ] há questões em aberto com responsável e decisões iniciais com motivo;
* [ ] o ADR 001 tem pelo menos contexto, decisão e alternativas;
* [ ] a revisão cruzada foi recebida e respondida;
* [ ] `make conferir nome=<equipe> lab=1` não mostra ❌, e a entrega está no Git.

## 🆘 Problemas comuns

| O que aconteceu | O que fazer |
|---|---|
| O Miro não abre ou pede assinatura | Use o quadro homologado indicado pelo instrutor ou o [`event_storming.drawio`](../../templates/diagramas/event_storming.drawio) no draw.io (sem conta). Veja [Ferramentas](../../docs/ferramentas.md#o-quadro-de-event-storming) |
| A equipe não sai da discussão sobre um nome | Escreva os dois nomes, ponha uma nota vermelha de dúvida e siga. Decidam no 1.6 |
| O quadro virou um fluxograma de telas ("clicou em OK") | Volte às [orientações para nomear eventos](./nomeando_eventos.md): o que **o negócio** registraria? |
| Todo mundo quer desenhar microsserviços | Anote como dúvida para o Lab 2. Hoje o assunto é o negócio |
| `make: command not found` | No Windows, use o terminal do **Ubuntu (WSL)**. Sem `make`, rode o comando equivalente de [Ferramentas](../../docs/ferramentas.md#sem-make) |

---

# ➡️ Continue em [Lab 2 — Arquitetura e decisões](../2_arquitetura/README.md)
