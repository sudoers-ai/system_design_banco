# 2️⃣ Lab 2 — Arquitetura e decisões

> ⬅️ Anterior: [Lab 1 — Domínio e responsabilidades](../1_dominio/README.md) · [README principal](../../README.md) · Lab 2 de 2 · Aula 4 · ⏱️ 180 min

> **A pergunta do negócio:** "Como o sistema se organiza para transferir
> sem duplicar, mostrar o saldo certo e avisar as partes, mesmo quando algo
> falha ou o volume cresce dez vezes?"

Você transforma o entendimento de negócio do Lab 1 numa arquitetura: metas
mensuráveis, diagramas C4 em três níveis, o comportamento diante de falhas
e as primeiras decisões registradas. Não existe arquitetura certa: existe
arquitetura **coerente com os requisitos** e **bem defendida**.

**Objetivos**

* transformar requisitos e restrições em metas mensuráveis que guiam as decisões;
* desenhar o C4 de **contexto**, **containers** e **componentes** com responsabilidades, interfaces, protocolos, armazenamentos e relações;
* definir **quem é dono** de cada conjunto de dados;
* descrever o fluxo principal e pelo menos um cenário de falha, passo a passo;
* comparar alternativas por benefícios, custos e riscos e registrar pelo menos **três ADRs**;
* revisar a arquitetura de outra equipe e responder à revisão da sua.

**Pré-requisitos**

* o Lab 1 da equipe (quadro, glossário, mapa de contextos). Faltou? [Caminho de retomada](../../docs/retomada.md#faltei-no-lab-1);
* a Aula 3 (system design e atributos de qualidade). Faltou? [Caminho de retomada](../../docs/retomada.md#faltei-na-aula-3);
* o **draw.io** abrindo na sua máquina: no navegador, em https://app.diagrams.net (sem conta), ou o aplicativo instalado ([Ferramentas](../../docs/ferramentas.md#drawio));
* a [ficha de requisitos](../../caso/ficha_requisitos.md) aberta numa aba;
* o [guia rápido de C4](./guia_c4.md), para consultar durante o lab.

| Seção | Atividade | Tempo |
|---|---|---|
| [2.1](#21-requisitos-e-restrições) | Requisitos e restrições | 15 min |
| [2.2](#22-c4-de-contexto) | C4 de contexto | 25 min |
| [2.3](#23-c4-de-containers) | C4 de containers | 35 min |
| [2.4](#24-componentes-de-um-container) | Componentes de um container selecionado | 30 min |
| [2.5](#25-fluxo-e-análise-de-falhas) | Fluxo e análise de falhas | 25 min |
| [2.6](#26-trade-offs-e-adrs-iniciais) | Trade-offs e ADRs iniciais | 25 min |
| [2.7](#27-revisão-cruzada) | Revisão cruzada | 25 min |

> 🧑‍💻 **Aula online.** As equipes trabalham nas salas simultâneas do
> Teams. O draw.io no navegador não edita a várias mãos ao mesmo tempo: uma
> pessoa desenha compartilhando a tela enquanto as outras preenchem os
> arquivos Markdown (requisitos, perguntas, sequências). Combinem quem faz
> o quê no começo de cada seção, cada pessoa num arquivo diferente, e
> juntem pelo Git como em
> [trabalho em paralelo](../../entregas/README.md#trabalho-em-paralelo).

---

## 2.1 Requisitos e restrições

⏱️ 15 min · equipe

1. Leia a [ficha de requisitos](../../caso/ficha_requisitos.md) (5 min).
2. Preencha `entregas/<equipe>/lab2/requisitos.md` (10 min):
   * as **cinco metas** que mais pesam na sua arquitetura, com número,
     unidade e onde se mede;
   * pelo menos **duas contas** feitas pela equipe (o que cada uma decide);
   * as **premissas** mantidas, mudadas ou novas;
   * como cada **restrição** (RS1 a RS5) aparece na arquitetura.

**Exemplo parcial** (uma conta que decide alguma coisa):

| Pergunta | Conta | Resultado | O que isso decide |
|---|---|---|---|
| O provedor aguenta o pico de avisos? | 200 transferências/s × 2 avisos | 400/s, abaixo do limite de 500/s; **com 10×, 4.000/s** | (a equipe completa) |

✅ **Checkpoint 2.1:** cinco metas com número, unidade e onde se mede; pelo menos duas
contas; as restrições RS1 e RS3 aparecem com consequência.

---

## 2.2 C4 de contexto

⏱️ 25 min · uma pessoa desenha, as outras revisam

Abra `entregas/<equipe>/lab2/c4_contexto.drawio` no draw.io (Arquivo →
Abrir do dispositivo). O template já tem o **Cliente**, o sistema em foco
(**Transferências Sudoers**) e um exemplo de relação.

1. Troque as caixas tracejadas pelas **pessoas** e **sistemas externos**
   do caso (Lab 1, seção 1.1). Apague as que sobrarem.
2. Escreva em cada seta **verbo + o quê + [protocolo]**.
3. Neste nível, o produto é **uma caixa só**: nada de app, API, fila ou
   banco aqui dentro.
4. **Exporte** como `c4_contexto.png`, na mesma pasta
   ([como exportar](../../docs/ferramentas.md#exportar)).

> 💡 Os atores e sistemas externos do quadro do Lab 1 (notas amarelas e
> rosas) são o ponto de partida. Se algo aparece aqui e não estava no
> quadro, ou o contrário, discutam por quê.

✅ **Checkpoint 2.2:** todas as pessoas e sistemas externos do caso estão
no diagrama, toda seta tem rótulo e protocolo, e o PNG foi exportado.

---

## 2.3 C4 de containers

⏱️ 35 min · equipe

Abra `entregas/<equipe>/lab2/c4_containers.drawio`. O template traz o
**App Sudoers** e o **Banco de dados financeiro** (PostgreSQL do B5,
restrição RS1); o resto é decisão da equipe.

> 📦 **Container, no C4, não é container Docker.** É uma **aplicação ou um
> armazenamento** que precisa estar rodando para o sistema funcionar: o
> app no celular, uma API, um processo que roda em segundo plano, um banco
> de dados, uma fila. Onde ele roda (Docker, máquina virtual, serviço
> gerenciado, celular) é outro assunto. Veja o [guia rápido de C4](./guia_c4.md#container-não-é-container-docker).

1. **Dos contextos aos containers (10 min).** Olhe o seu mapa de
   contextos. Cada contexto vira um container? Vários contextos dividem
   uma aplicação? Um contexto precisa de duas (uma para escrever, outra
   para consultar)? **Não existe regra fixa**: essa é a primeira decisão
   da tabela de trade-offs (seção 2.6).
2. **Desenhe (20 min).** Para cada container: nome, `[Container:
   tecnologia]`, responsabilidade em uma frase e a **interface** que ele
   oferece aos outros (as operações de uma API, como "solicitar
   transferência" e "consultar situação pela chave"; as mensagens que
   publica; a função `transferir()` do banco). Para cada armazenamento: o
   que guarda e **qual container é o dono**. Para cada seta: verbo, o quê
   e protocolo (HTTPS/JSON, SQL sobre TLS, mensagens...).
3. **Donos dos dados (5 min).** Preencha a tabela "Responsabilidade pelos
   dados" em `entregas/<equipe>/lab2/perguntas_arquitetura.md`.
4. Exporte como `c4_containers.png`.

Enquanto desenha, comece a responder as perguntas de
`perguntas_arquitetura.md`. Elas são a prova de que a arquitetura funciona:

| # | Pergunta |
|---|---|
| 1 | Quem pode alterar o saldo? |
| 2 | Onde débito e crédito são confirmados? |
| 3 | Como evitar processamento duplicado? |
| 4 | Como consultar o resultado após um timeout? |
| 5 | O que acontece se a notificação estiver indisponível? |
| 6 | O que muda se o volume crescer dez vezes? |
| 7 | Quem é responsável por cada conjunto de dados? |

✅ **Checkpoint 2.3:** todo container tem tecnologia, responsabilidade e interface;
todo armazenamento tem dono; toda seta tem protocolo; as perguntas 1, 2 e
7 já têm resposta.

---

## 2.4 Componentes de um container

⏱️ 30 min · equipe

Escolha **um** container para detalhar. Recomendação: aquele onde a
transferência é **decidida** (onde as perguntas 1, 2 e 3 são respondidas).
Se escolherem outro, justifiquem no título do diagrama.

Abra `entregas/<equipe>/lab2/c4_componentes.drawio`:

1. Escreva na borda o nome do container escolhido, **igual** ao do
   diagrama de containers.
2. Troque as caixas tracejadas pelos **componentes**: agrupamentos de
   código com uma responsabilidade cada (o template traz um exemplo, o
   controlador que recebe o pedido). Pense no caminho do pedido: o que
   confere, o que procura repetição, o que chama o banco, o que registra
   o resultado, o que dispara o aviso?
3. Fora da borda, os mesmos containers e sistemas do diagrama anterior.
   As setas que entram na borda chegam à **interface** do container (o
   componente que atende aquela operação).
4. Exporte como `c4_componentes.png`.

> Componente **não** é classe nem arquivo. Se o diagrama tem 20 caixas,
> provavelmente desceu demais. De 4 a 8 costuma bastar.

✅ **Checkpoint 2.4:** o container detalhado existe no diagrama de
containers com o mesmo nome; cada componente tem uma responsabilidade; dá
para seguir o pedido de transferência de ponta a ponta.

---

## 2.5 Fluxo e análise de falhas

⏱️ 25 min · equipe

Preencha `entregas/<equipe>/lab2/sequencias.md`:

1. **Fluxo principal (10 min):** do toque em "Confirmar" até os dois
   avisos aceitos pelo provedor, passo a passo, com os nomes dos
   containers do seu C4. Marque o passo **exato** em que débito e crédito
   são confirmados e o passo em que o cliente recebe a resposta.
2. **Pelo menos um cenário de falha (15 min).** Escolha um:
   * **timeout depois da confirmação** (cartão 4 do Lab 1): a
     transferência foi confirmada, mas a resposta se perdeu. Como o app
     descobre o resultado? Ele reenvia? Com qual chave? Quantos avisos
     saem?
   * **aviso indisponível** (cartão 5): o provedor está fora por 1 hora.
     O que acontece com a transferência? E com os avisos dessa hora?

   Termine com o **estado final**: quantas transferências, quantos
   débitos, quantos avisos, o que o cliente vê. E diga qual invariante do
   B5 poderia quebrar e o que impede.

**Exemplo parcial** (o primeiro passo do fluxo principal):

| Passo | De | Para | Mensagem / ação | Protocolo | Dados principais | O que pode falhar aqui |
|---|---|---|---|---|---|---|
| 1 | App Sudoers | (o seu container de entrada) | solicitar transferência | HTTPS | token, chave da solicitação, destino, valor | a resposta se perde na volta (cartão 4) |

✅ **Checkpoint 2.5:** o fluxo principal mostra onde débito e crédito são
confirmados; o cenário de falha termina num estado coerente; as perguntas
3, 4 e 5 têm resposta.

---

## 2.6 Trade-offs e ADRs iniciais

⏱️ 25 min · equipe · 10 min de tabela + 15 min de ADRs

1. **Tabela de trade-offs (10 min):** em `entregas/<equipe>/lab2/tradeoffs.md`,
   pelo menos **três decisões**, cada uma com pelo menos duas alternativas
   e os **benefícios, custos e riscos** de cada uma (inclusive da
   escolhida). Sugestões:

   | Decisão | Exemplos de alternativas (não são as únicas) |
   |---|---|
   | **Organização da solução** | uma aplicação com módulos bem separados (monólito modular) · uma aplicação por contexto · separar escrita e consulta |
   | **Comunicação entre componentes** | chamada síncrona (HTTPS) · mensagem assíncrona (fila, evento) · registrar o aviso na mesma transação e enviar depois |
   | **Armazenamento e integridade** | um banco para tudo · réplica de leitura para saldo e extrato · cache · banco separado para avisos · registrar ou não as recusas |

2. **ADRs (15 min):** transforme as três decisões em ADRs. A regra: **pelo
   menos três ADRs, cobrindo os três temas** (organização da solução,
   comunicação, armazenamento e integridade). O recorte e os títulos são
   da equipe. O ADR-001 do Lab 1 continua lá: revise-o se as fronteiras
   mudaram; se ele já trata da organização da solução, ele pode ser o ADR
   desse tema. Copie o template para cada ADR novo:

<!-- rodar: shell -->
```bash
cp -n templates/adr.md entregas/equipe-exemplo/adr/ADR-002-organizacao-da-solucao.md
cp -n templates/adr.md entregas/equipe-exemplo/adr/ADR-003-comunicacao-entre-componentes.md
cp -n templates/adr.md entregas/equipe-exemplo/adr/ADR-004-armazenamento-e-integridade.md
```

   (Troque `equipe-exemplo` pelo nome da sua equipe. Os nomes dos arquivos
   são sugestões: renomeie para o que a equipe decidiu, mantendo o padrão
   `ADR-NNN-titulo-curto.md`.)

   Hoje basta o **rascunho**: contexto, alternativas, decisão e as
   consequências principais. A Aula 5 aprofunda a estrutura e entrega os
   [critérios de revisão](../../templates/checklist_revisao_adr.md); a
   versão final é defendida na banca.

> Uma decisão que aparece no diagrama precisa estar num ADR, e vice-versa.
> Se a tabela diz "fila" e o C4 não tem fila, alguém vai perguntar.

✅ **Checkpoint 2.6:** três decisões na tabela, cada alternativa com custo
e risco; três ADRs com contexto, alternativas e decisão; as perguntas 6 e
7 têm resposta.

---

## 2.7 Revisão cruzada

⏱️ 25 min · em carrossel, como no Lab 1

Cada equipe manda **duas revisoras** (de preferência outras pessoas, não as
do Lab 1) para a sala da equipe que o instrutor indicar; as demais ficam e
apresentam. O instrutor pode usar o mesmo ciclo do Lab 1 ou girá-lo (a 1
revisa a 3, a 2 a 4, ...), para que cada equipe ouça revisoras novas.

| Min | O que acontece |
|---|---|
| 0–7 | a equipe revisada apresenta: contexto → containers → componentes → fluxo de falha |
| 7–17 | as revisoras aplicam o [checklist de revisão do Lab 2](../../templates/checklist_revisao_lab2.md) e conversam; escrevem as observações em `entregas/<equipe-revisada>/lab2/revisao_cruzada.md` |
| 17–25 | as revisoras voltam para a sua sala; cada equipe responde na última coluna e ajusta o que der; o resto vira pendência para a banca |

> A pergunta não é "vocês fariam igual?", é "as decisões são coerentes com
> os requisitos?". Duas arquiteturas diferentes podem estar ambas certas.

### Confira a entrega

🖥️ **No seu terminal**, na pasta do repositório:

<!-- rodar: shell -->
```bash
make conferir nome=equipe-exemplo lab=2
```

```
Conferindo entregas/equipe-exemplo (lab 2)
...
  ✅ lab2/c4_contexto.drawio abre (1 página(s), 28 elementos)
  ⚠️  lab2/c4_contexto.drawio: 13 elemento(s) ainda com "(preencha)"
  ⚠️  lab2/c4_contexto.drawio sem exportação (.png, .svg ou .pdf) ao lado
...
Isto confere a presença e a organização dos arquivos.
A qualidade do domínio e da arquitetura é avaliada pelo instrutor.
```

(Saída da pasta ainda com o template. No fim do lab, os diagramas não
têm mais `(preencha)` e cada um tem o seu `.png` ao lado.)

Depois, entregue pelo Git: [como entregar](../../entregas/README.md#como-entregar-pelo-git).

---

## 📦 Entregáveis do Lab 2

| Entregável | Arquivo em `entregas/<equipe>/` | Template |
|---|---|---|
| C4 de contexto, containers e componentes (editáveis + exportados) | `lab2/c4_contexto.drawio` + `.png`, `lab2/c4_containers.drawio` + `.png`, `lab2/c4_componentes.drawio` + `.png` | [diagramas/](../../templates/diagramas/) |
| Requisitos e premissas | `lab2/requisitos.md` | [requisitos.md](../../templates/requisitos.md) |
| Sequência do fluxo principal e de pelo menos uma falha | `lab2/sequencias.md` | [sequencias.md](../../templates/sequencias.md) |
| Respostas às sete perguntas e donos dos dados | `lab2/perguntas_arquitetura.md` | [perguntas_arquitetura.md](../../templates/perguntas_arquitetura.md) |
| Tabela de alternativas, benefícios, custos e riscos | `lab2/tradeoffs.md` | [tradeoffs.md](../../templates/tradeoffs.md) |
| Pelo menos três ADRs iniciais | `adr/ADR-002-...md`, `adr/ADR-003-...md`, `adr/ADR-004-...md` (e o ADR-001 revisado) | [adr.md](../../templates/adr.md) |
| Checklist da revisão cruzada | `lab2/revisao_cruzada.md` | [checklist_revisao_lab2.md](../../templates/checklist_revisao_lab2.md) |

## ✔️ Critérios de conclusão

O Lab 2 está concluído quando:

* [ ] as metas que guiam a arquitetura têm número, unidade e onde se mede;
* [ ] os três diagramas C4 estão completos (sem caixas `(preencha)`), coerentes entre si e exportados;
* [ ] todo container tem responsabilidade, tecnologia e interface, toda relação tem protocolo e todo armazenamento tem dono;
* [ ] a sequência principal e pelo menos uma falha terminam num estado coerente;
* [ ] as sete perguntas têm resposta apontando para os artefatos;
* [ ] a tabela tem três decisões, com custos e riscos de cada alternativa;
* [ ] há pelo menos três ADRs com contexto, alternativas, decisão e consequências;
* [ ] a revisão cruzada foi recebida e respondida;
* [ ] `make conferir nome=<equipe> lab=2` não mostra ❌, e a entrega está no Git.

## 🆘 Problemas comuns

| O que aconteceu | O que fazer |
|---|---|
| O draw.io pede para salvar no Google Drive ou no OneDrive | Escolha **Dispositivo** (ou "Salvar no dispositivo"). Não precisa de conta. Veja [Ferramentas](../../docs/ferramentas.md#drawio) |
| O arquivo abriu em branco ou como texto | Abra pelo draw.io (Arquivo → Abrir do dispositivo), não pelo editor de texto |
| As caixas do C4 de contexto viraram app, API e banco | Isso é nível 2. No contexto, o produto é uma caixa só ([guia](./guia_c4.md#os-três-níveis-que-usamos)) |
| "Precisamos de Kafka?" | Ninguém precisa de nada que não justifique. Se a decisão é comunicação assíncrona, a tecnologia é um detalhe do ADR |
| Não sabemos qual container detalhar | Aquele onde o débito e o crédito são decididos |
| `make: command not found` | No Windows, use o terminal do **Ubuntu (WSL)**. Sem `make`: [Ferramentas](../../docs/ferramentas.md#sem-make) |

---

### Exemplo de ADR

Um ADR preenchido, sobre uma decisão **do B5** (para mostrar o formato sem
dar a resposta do B6):

> **ADR-000 — Guardar dinheiro como `numeric(15,2)`**
>
> | | |
> |---|---|
> | **Estado** | aceito |
> | **Requisitos e regras relacionados** | R6 (no máximo 2 casas, sem erro de arredondamento), R7, RNF-I3 |
>
> **Resumo para o negócio.** Os valores em reais são guardados de um jeito
> que nunca arredonda errado: R$ 0,10 + R$ 0,20 dá sempre R$ 0,30.
>
> **Contexto.** O banco soma e subtrai valores o tempo todo (saldo,
> auditoria). Um tipo inexato acumula diferença de centavos e quebra a
> invariante "saldo = créditos − débitos".
>
> | Alternativa | Benefícios | Custos | Riscos |
> |---|---|---|---|
> | A. `numeric(15,2)` | exato (0,1 + 0,2 = 0,3) | um pouco mais lento que inteiro; **arredonda em silêncio** um valor com mais de 2 casas (10,005 vira 10,01) | aceitar um valor arredondado sem o cliente saber, se ninguém validar antes |
> | B. `float` | rápido, ocupa pouco | inexato (0,1 + 0,2 ≠ 0,3) | diferenças de centavos na auditoria |
> | C. inteiro em centavos | exato e rápido | toda leitura precisa dividir por 100 | alguém esquecer a conversão |
>
> **Decisão.** Vamos guardar todo valor monetário como `numeric(15,2)`.
>
> **Justificativa.** R6 exige exatidão; a perda de desempenho é irrelevante
> perto dos 400 lançamentos/s de pico (200 transferências/s × 2).
>
> **Consequências.** Fica melhor: a auditoria fecha no centavo. Fica pior:
> o arredondamento silencioso. Cuidado: por isso, no B5, a função de
> transferência recebe o valor como `numeric` **sem escala** e recusa mais
> de 2 casas antes de gravar (R6).
>
> **Condições de revisão.** Se o produto passar a operar com divisas de
> mais de 2 casas decimais.

---

# ➡️ Continue na [Banca final](../../banca/README.md)
