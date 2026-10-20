# 👩‍🏫 Material do instrutor

> ⬅️ [README principal](../README.md)

> 🔒 **Solução de referência.** O pacote comentado (domínio, contextos,
> C4 de referência com alternativas válidas, ADRs de exemplo, respostas
> esperadas às perguntas e aos cartões da banca) fica **fora deste
> repositório**, que é público e é o mesmo dos alunos. Peça à coordenação
> o pacote `system_design_banco_coordenacao` (arquivo `.zip`).

## Visão geral

| | Lab 1 | Lab 2 | Banca |
|---|---|---|---|
| Tema | Domínio e responsabilidades | Arquitetura e decisões | System Design final |
| Duração | 180 min | 180 min | 180 min |
| Entregáveis | quadro de Event Storming, glossário revisado, mapa de contextos, questões e decisões, ADR-001 (rascunho) | requisitos, C4 (contexto, containers, componentes), sequências, perguntas da arquitetura, trade-offs, 3 ADRs | o conjunto consolidado + apresentação |
| Conferência da estrutura | `make conferir nome=<equipe> lab=1` | `make conferir nome=<equipe> lab=2` | `make conferir nome=<equipe> lab=banca` |
| Revisão cruzada | 1.6 (15 min) | 2.7 (25 min) | — |

Critério de sucesso do bloco: a turma conclui os dois labs e defende na
banca um conjunto coerente de **domínio, requisitos, diagramas,
trade-offs, ADRs e comportamento diante de falhas**.

### Os seis encontros

Todos online, pelo Teams, das 09h às 12h.

| Encontro | Data | Formato | Material neste repositório | Entregável do cronograma oficial → onde é produzido |
|---|---|---|---|---|
| Aula 1 — DDD e linguagem ubíqua | 02/12 | conceitual, com slides | [guia da aula](./aulas_conceituais.md#aula-1--ddd-e-linguagem-ubíqua), [o caso](../caso/README.md), [glossário](../templates/glossario.md) (termos 📌) | glossário inicial: o professor apresenta os termos 📌 na aula; as equipes validam no **Lab 1** |
| Aula 2 — Lab 1 | 04/12 | workshop | [Lab 1](../labs/1_dominio/README.md) | mapa de domínio, glossário revisado e decisões iniciais |
| Aula 3 — System design e atributos de qualidade | 09/12 | conceitual, com slides | [guia da aula](./aulas_conceituais.md#aula-3--system-design-e-atributos-de-qualidade), [ficha de requisitos](../caso/ficha_requisitos.md) | requisitos e tabela inicial de trade-offs: o professor mostra a ficha e um exemplo da matriz; as equipes preenchem no **Lab 2** (2.1 e 2.6) |
| Aula 4 — Lab 2 | 11/12 | workshop | [Lab 2](../labs/2_arquitetura/README.md) | C4, tabela de trade-offs e rascunhos de três ADRs |
| Aula 5 — ADRs e documentação arquitetural | 16/12 | conceitual, com slides | [guia da aula](./aulas_conceituais.md#aula-5--adrs-e-documentação-arquitetural), [critérios de revisão dos ADRs](../templates/checklist_revisao_adr.md), [roteiro da apresentação](../templates/apresentacao.md) | critérios de revisão dos ADRs e organização da apresentação: entregues na aula; a revisão acontece na **consolidação da banca** (ou antes, opcionalmente) |
| Aula 6 — Banca | 18/12 | banca | [Banca](../banca/README.md), [rubrica](../banca/rubrica.md), [cartões](../banca/cartoes_cenario.md), [perguntas](../banca/perguntas_individuais.md) | System Design final consolidado e avaliado |

> As aulas 1, 3 e 5 **não têm prática obrigatória**. O cronograma oficial
> lista entregáveis nelas; aqui, o professor os **apresenta** (glossário
> inicial, ficha e matriz de trade-offs, critérios de revisão) e as equipes
> os **produzem nos labs e na consolidação da banca**. Confirme esse arranjo
> com a coordenação, se ela esperar uma entrega no dia da aula conceitual.

### O B5 em paralelo

O B5 (banco de dados) e o B6 correm na mesma quinzena, em dias alternados.
O B6 **não depende** dos labs do B5: o [caso](../caso/README.md) traz tudo
o que é preciso, inclusive a figura do modelo e a tabela "o que já existe
× o que é proposta". Se a turma já tiver feito o Lab 1 do B5 (03/12), use
isso a favor: a função `transferir()` e a chave de idempotência dão
respostas concretas a "onde débito e crédito são confirmados" e "como
evitar duplicidade". Os perfis de acesso e a visão do atendimento são do
**Lab 3 do B5 (17/12)**, depois do Lab 2 do B6: o caso os descreve, mas a
turma ainda não os terá feito.

## Preparação

### Duas semanas antes

* [ ] Confirme com a TI que a turma acessa, nas máquinas corporativas: **draw.io** (`app.diagrams.net`, ou o draw.io Desktop instalado), o **quadro colaborativo homologado** (Miro ou equivalente, com permissão de **edição** para convidados da turma) e o **GitHub Enterprise** com permissão de push no repositório de treinamento.
* [ ] Crie o repositório de treinamento no GitHub Enterprise e **coloque nele o material**, para que os pull requests das equipes tenham uma base (`main`) e para que a turma possa clonar de lá se o github.com estiver bloqueado na rede:

  ```bash
  git clone https://github.com/sudoers-ai/system_design_banco.git
  cd system_design_banco
  git remote add turma https://SEU-GITHUB-ENTERPRISE/ORGANIZACAO/REPOSITORIO.git
  git push turma main
  ```

  Anote o endereço: os alunos usam em [como entregar](../entregas/README.md#como-entregar-pelo-git).
* [ ] Peça à coordenação o pacote da solução de referência.

### Uma semana antes

* [ ] Envie aos alunos o link do repositório e peça: clonar, `make verificar` e abrir um `.drawio` dos templates no draw.io ([Ferramentas](../docs/ferramentas.md)).
* [ ] Forme as **equipes** (até 25 alunos = 5 equipes de até 5) e dê nomes simples: `equipe-1` a `equipe-5`. Mantenha as equipes nos dois labs e na banca.
* [ ] Defina o **ciclo da revisão cruzada em carrossel**: duas revisoras de cada equipe vão à sala da equipe seguinte (1→2, 2→3, ..., 5→1) enquanto as demais ficam e apresentam. No Lab 2, gire o ciclo (1→3, 2→4, ...) para variar. Nas salas simultâneas do Teams, o organizador reatribui as revisoras e depois as devolve. É a "crítica cruzada entre duplas" da ementa: uma dupla de cada equipe critica o trabalho de outra.
* [ ] Se houver Miro: crie um quadro por equipe (ou peça a uma pessoa de cada equipe que crie) e confirme o acesso de edição.

### Na véspera de cada encontro

* [ ] `make checar` e `python3 verificacoes/autoteste.py` no repositório (menos de 10 s).
* [ ] Prepare as **salas simultâneas** do Teams, uma por equipe, e combine com o assistente quem visita quais salas.
* [ ] Lab 1: tenha os [cartões de situações](../labs/1_dominio/cartoes_situacoes.md) prontos para colar no chat.
* [ ] Banca: imprima ou abra a [rubrica](../banca/rubrica.md) e a [ficha de avaliação](#ficha-de-avaliação-da-banca); prepare o sorteio dos cartões (4 cartões × 2 variantes).

## Cronograma detalhado

### Lab 1 — 180 min

| Min | Seção | O que acontece | Ponto de atenção |
|---|---|---|---|
| 0–15 | 1.1 | sala principal: o caso, os atores, a legenda; equipes vão para as salas | deixe clara a tabela "B5 × B6": nada do B6 existe ainda |
| 15–55 | 1.2 | tempestade de eventos, linha do tempo, revisão dos nomes | eventos técnicos ("registro inserido", "API chamada"); o "último evento" único (há dois desfechos: confirmada e recusada) |
| 55–85 | 1.3 | comandos, atores, regras, resultados, sistemas externos | "o sistema" como ator; ninguém pôs a regra de repetição (R9) |
| 85–115 | 1.4 | os cinco cartões | cartão 1: no B5 a recusa não deixa registro → como responder à R13? cartão 4: confundir "mesma chave" com "nova solicitação" |
| 115–150 | 1.5 | contextos e relações | um contexto por tabela; débito e crédito separados por uma fronteira; pular direto para microsserviços |
| 150–180 | 1.6 | revisão em carrossel (15: mover as revisoras e devolvê-las) e registro de decisões (15); exportação; `make conferir` | a revisora impondo a própria solução; o quadro não exportado |

### Lab 2 — 180 min

| Min | Seção | O que acontece | Ponto de atenção |
|---|---|---|---|
| 0–15 | 2.1 | ficha de requisitos, cinco metas, contas, premissas, restrições | metas sem número; a conta dos avisos contra o limite de 500/s do provedor |
| 15–40 | 2.2 | C4 de contexto | app, API e banco dentro do contexto (é nível 2); esquecer o atendente ou o analista de fraudes |
| 40–75 | 2.3 | C4 de containers e donos dos dados | "container = Docker"; armazenamento sem dono; seta sem protocolo |
| 75–105 | 2.4 | componentes de um container | detalhar o app em vez de quem decide a transferência; descer até o nível de classe |
| 105–130 | 2.5 | sequência principal e uma falha | não marcar onde débito e crédito são confirmados; estado final incoerente (aviso duplicado ou perdido sem dizer) |
| 130–155 | 2.6 | tabela de trade-offs e três ADRs | alternativa espantalho; custo da escolhida em branco; decisão no ADR que não aparece no C4 |
| 155–180 | 2.7 | revisão em carrossel; `make conferir` | devolva as revisoras aos 17 min: os 8 min finais são para cada equipe responder |

### Banca — 180 min

| Min | Bloco | O que acontece | Ponto de atenção |
|---|---|---|---|
| 0–10 | Abertura | regras, rubrica, sorteio da ordem | lembre que todos respondem individualmente |
| 10–30 | Consolidação | equipes nas salas: coerência, ADRs, exportações, roteiro, entrega | passe nas salas perguntando "o C4 e os ADRs dizem a mesma coisa?" |
| 30–155 | Apresentações | 5 × (12 de apresentação + 13 de perguntas) | cronometre: com atraso, encurte o cartão de cenário, nunca as perguntas individuais |
| 155–180 | Feedback | comparação das soluções e feedback | compare decisões diferentes e mostre por que cada uma era defensável |

> **Turma com menos de 5 equipes:** use o tempo que sobrar para mais
> perguntas individuais, não para apresentações mais longas. **Com 6
> equipes:** 10 + 10 min por equipe (120 min) e feedback de 30 min.

## Avaliação

* A [rubrica](../banca/rubrica.md) é pública: 6 critérios da equipe (0 a 3) e a **defesa individual** (0 a 3, por pessoa).
* O [banco de perguntas](../banca/perguntas_individuais.md) é público; as respostas esperadas estão no pacote de referência.
* **Aceite arquiteturas diferentes.** Monólito modular ou vários serviços, fila ou outbox, réplica ou cache: o que se avalia é a coerência com os requisitos e a defesa.
* O `make conferir` **não é nota**. Ele só diz se os arquivos estão lá.

### Ficha de avaliação da banca

Copie uma por equipe.

**Equipe:** ______ · **Cartão sorteado:** ______ · **Ordem:** ______

| Critério da equipe | 0–3 | Observação |
|---|---|---|
| 1. Clareza do domínio e das responsabilidades | | |
| 2. Requisitos mensuráveis | | |
| 3. Coerência dos níveis C4 | | |
| 4. Justificativa das decisões e alternativas | | |
| 5. Tratamento de falhas e integridade | | |
| 6. Consistência entre domínio, diagramas e ADRs | | |
| **Nota da equipe (0–18)** | | |

| Integrante | Pergunta(s) feita(s) | 7. Defesa individual (0–3) | Observação |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |

## Limitações conhecidas

* Os **números da ficha** são didáticos e coerentes entre si, mas não vêm de nenhum sistema real. Diga isso à turma: a discussão é sobre cumprir as metas, não sobre se elas são realistas.
* O draw.io sem conta **não edita em conjunto**: uma pessoa desenha por vez. Com OneDrive ou SharePoint liberados no draw.io, a edição simultânea funciona, mas não é necessária.
* O **Miro** depende da licença e da homologação da empresa. O `event_storming.drawio` cobre o lab inteiro sem ele.
* O `make conferir` confere estrutura (arquivos, campos, diagramas que abrem, exportações, número de ADRs). Ele **não** sabe se uma exportação corresponde à última versão do diagrama, a não ser pela data do arquivo, que o git não preserva.
* O B6 propõe arquitetura **no papel**: nenhuma decisão é implementada ou medida. As "evidências" são a coerência entre os artefatos e as contas da equipe.

## Manutenção

```bash
make checar                          # links, templates, diagramas e tempos (sem rede, ~2 s)
python3 verificacoes/autoteste.py    # cria uma equipe de teste, roda os comandos dos roteiros e confere (~5 s)
bash scripts/exportar_diagramas.sh   # reexporta os PNGs dos templates (precisa de Docker)
```

Mudou um diagrama de `templates/diagramas/`? Abra-o no draw.io, salve e
reexporte o PNG (pelo draw.io ou com o script acima). Mudou um tempo num
roteiro? Mude também a tabela do roteiro, o ⏱️ da seção e o cronograma
acima: o `make checar` confere os três contra o plano de aula.
