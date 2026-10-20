# 🎤 Guia das aulas conceituais (1, 3 e 5)

> ⬅️ [Material do instrutor](./README.md)

Este guia lista **assuntos, exemplos e perguntas** para o professor
preparar os slides. Não é um roteiro fechado. As aulas são online (Teams),
de 3 horas, e **não têm prática obrigatória**: perguntas à turma e
discussões curtas no chat são bem-vindas, exercícios avaliados não.

Todos os exemplos usam o caso [Banco Sudoers](../caso/README.md), para que
a turma chegue ao lab já falando a língua do produto.

---

## Aula 1 — DDD e linguagem ubíqua

**02/12 · prepara o [Lab 1](../labs/1_dominio/README.md)**

### Objetivos

Ao fim da aula, a turma sabe explicar: o que é domínio e subdomínio;
por que a linguagem ubíqua importa; o que é um bounded context e por que
ele **não** é uma tabela nem um microsserviço; como funciona um Event
Storming.

### Roteiro sugerido

| Bloco | Min | Assunto |
|---|---|---|
| 1 | 20 | O produto: o caso, os atores, as regras R1–R15, a tabela "o que já existe (B5) × o que é proposta (B6)" |
| 2 | 30 | Domínio e subdomínios: núcleo, suporte, genérico. Onde está a vantagem do Banco Sudoers neste produto? |
| 3 | 35 | Linguagem ubíqua: os termos 📌 do [glossário](../templates/glossario.md), discutidos com a turma |
| — | 10 | intervalo |
| 4 | 35 | Bounded contexts e mapa de contextos: fronteiras, tipos de relação, montante e jusante |
| 5 | 30 | Contexto × tabela × serviço: os três erros clássicos |
| 6 | 20 | Event Storming: a técnica, as cores, como será o Lab 1 |

### Exemplos do caso para os slides

* **Termos para discutir** (o glossário inicial da aula):
  * **cliente**: a pessoa titular, ou o "cliente" de software (o app que chama a API)?
  * **conta**: agência e número, ou o acesso do Login Sudoers ("minha conta do app")? É o exemplo perfeito de dois contextos com a mesma palavra;
  * **saldo × saldo disponível**: neste produto são iguais, porque não há bloqueio judicial, reserva nem cheque especial (R7). Pergunte o que mudaria se houvesse. É o tipo de diferença que nasce na conversa com o negócio, não no banco de dados;
  * **transferência solicitada × transferência efetivada**: o pedido do cliente e o fato consumado. No B5, a recusa desfaz tudo, e a solicitação recusada não deixa rastro. Isso basta para a R13?
* **Subdomínios**: transferência e integridade do saldo (núcleo: é onde mora a confiança do cliente); avisos (suporte, ou genérico, comprado de um provedor); identidade (genérico, já existe no Login Sudoers).
* **Relações de contexto**: o produto é **conformista** com o Login Sudoers (aceita o token como vem); com o Provedor de notificações, uma **camada anticorrupção** faz sentido (traduzir "transferência confirmada" para o formato do provedor e isolar as repetições que ele não elimina).
* **Contexto não é tabela**: as quatro tabelas do B5 (`clientes`, `contas`, `transferencias`, `lancamentos`) não viram quatro contextos. Débito, crédito e saldo precisam ser verdade **ao mesmo tempo** (R8): separá-los em contextos diferentes empurra o problema para uma transação distribuída.
* **Contexto não é microsserviço**: um monólito modular pode ter vários contextos bem delimitados; um contexto pode ter duas aplicações (escrita e consulta).

### Perguntas para a turma

* Se o Banco Sudoers comprasse outro banco, que termos mudariam de sentido?
* Quem é o dono da regra "conta bloqueada não transfere"? O analista de fraudes, o time de contas, o produto de transferências?
* Um aviso que falha é um problema de quem?

### Armadilhas comuns

* Confundir DDD com "um serviço por entidade".
* Achar que a linguagem ubíqua é um dicionário único para a empresa toda (ela vale **dentro** de um contexto).
* Começar pelo banco de dados: o B5 modelou dados; o B6 começa pelo comportamento.

### Deixe pronto para o Lab 1

* Equipes formadas e a pasta de cada uma criada (`make equipe`).
* Quadros do Miro criados, ou a turma sabendo abrir o `event_storming.drawio`.

### Referências

* Eric Evans, *Domain-Driven Design* (2003), partes II e IV.
* Vaughn Vernon, *Domain-Driven Design Distilled* (2016): curto, bom para slides.
* Alberto Brandolini, *Introducing EventStorming* (Leanpub).
* Context Mapper e DDD Crew (github.com/ddd-crew): padrões de relação de contexto, com figuras.

---

## Aula 3 — System design e atributos de qualidade

**09/12 · prepara o [Lab 2](../labs/2_arquitetura/README.md)**

### Objetivos

Ao fim da aula, a turma sabe: transformar "rápido e disponível" em metas
mensuráveis; estimar volume a partir de premissas; comparar comunicação
síncrona e assíncrona, monólito modular e microsserviços; raciocinar
sobre consistência, idempotência e falhas; ler os níveis do C4; montar uma
matriz de alternativas, benefícios, custos e riscos.

### Roteiro sugerido

| Bloco | Min | Assunto |
|---|---|---|
| 1 | 25 | Requisitos funcionais, restrições, premissas e atributos de qualidade |
| 2 | 30 | Metas mensuráveis e estimativas: a [ficha de requisitos](../caso/ficha_requisitos.md) linha por linha |
| 3 | 30 | Síncrono × assíncrono; monólito modular × microsserviços |
| — | 10 | intervalo |
| 4 | 35 | Consistência, idempotência e falhas: o que um timeout **não** diz |
| 5 | 25 | Os níveis do C4 (contexto, containers, componentes) |
| 6 | 25 | A matriz de trade-offs: alternativas, benefícios, custos, riscos |

### Exemplos do caso para os slides

* **De vago a mensurável**: "a transferência tem que ser rápida" → "p95 ≤ 800 ms medido na entrada do sistema". Explique p95 e p99 com o exemplo do app que desiste aos 5 s: menos de 1% de 1.728.000 ainda pode ser até ~17 mil clientes sem resposta por dia.
* **Disponibilidade em minutos**: 99,9% ao mês = 43,2 min; 99,95% = 21,6 min; 99,5% = 3,6 h. Por que consultar tem meta maior que transferir? (O cliente olha o saldo muito mais do que transfere; a consulta pode sobreviver com dados alguns segundos atrasados, RNF-I4.)
* **Estimativa encadeada**: 1.728.000 transferências/dia → 20/s → pico 200/s → 4.000 consultas/s → 400 avisos/s, abaixo do limite de 500/s do provedor. **Com 10×, 4.000 avisos/s**: o limite estoura. O que fazer? (Fila e entrega no ritmo do provedor, atraso aceitável pela R11, negociação de contrato...)
* **Síncrono × assíncrono**: chamar o Provedor de notificações **dentro** da transferência acopla a disponibilidade dela à do provedor (99,5% < 99,9%). Mostre a conta.
* **Timeout**: a transferência pode ter sido confirmada, recusada ou nem ter chegado. Só a chave da solicitação e um lugar que saiba responder resolvem (R13). A chave de idempotência do B5 já resolve a repetição; e a **recusa**?
* **O "envio duplo"**: gravar no banco e publicar uma mensagem são duas operações; se a segunda falha, o aviso se perde. Apresente o padrão **outbox** como **uma** das alternativas (não como a resposta).
* **Monólito modular × microsserviços**: com um time e um PostgreSQL obrigatório (RS1), o que os microsserviços realmente compram aqui? Em que cenário (10×, times separados) a resposta muda?
* **C4**: mostre os templates de `templates/diagramas/` e explique "container ≠ Docker".
* **Matriz de trade-offs**: preencha **uma linha ao vivo** com a turma, de uma decisão que não seja a deles (ex.: cache do extrato: benefício latência; custo memória e invalidação; risco mostrar extrato desatualizado além dos 5 s).

### Perguntas para a turma

* O que é mais grave: o cliente ver o saldo 3 s atrasado, ou não conseguir ver o saldo?
* Se o Provedor de notificações responder com erro, mas tiver entregado, o que acontece no reenvio?
* Qual parte do produto vocês deixariam cair primeiro num pico?

### Armadilhas comuns

* Tratar microsserviços como evolução natural ("é mais moderno").
* Escolher tecnologia antes do requisito ("vamos de Kafka").
* Acreditar que "assíncrono" resolve tudo: ele troca latência por complexidade e por consistência eventual.

### Deixe pronto para o Lab 2

* A turma com o draw.io abrindo os templates de C4.
* A ficha de requisitos lida.

### Referências

* Len Bass, Paul Clements, Rick Kazman, *Software Architecture in Practice* (4ª ed., 2021): cenários de atributos de qualidade.
* Mark Richards e Neal Ford, *Fundamentals of Software Architecture* (2020): estilos e trade-offs.
* Martin Kleppmann, *Designing Data-Intensive Applications* (2017): consistência, replicação, idempotência.
* Simon Brown, c4model.com.
* ISO/IEC 25010: modelo de qualidade de produto de software.

---

## Aula 5 — ADRs e documentação arquitetural

**16/12 · prepara a [Banca](../banca/README.md)**

### Objetivos

Ao fim da aula, a turma sabe: a estrutura e os estados de um ADR; como
escrever contexto, alternativas, decisão, justificativa, consequências e
condições de revisão; como comunicar a mesma decisão para públicos
técnico e de negócio; como ligar decisões a requisitos; como revisar o
conjunto de ADRs e organizar a apresentação final.

### Roteiro sugerido

| Bloco | Min | Assunto |
|---|---|---|
| 1 | 25 | Por que registrar decisões: o "por que fizemos assim?" seis meses depois |
| 2 | 35 | A estrutura do [template de ADR](../templates/adr.md), campo a campo, e os estados (proposto, aceito, substituído, descontinuado) |
| 3 | 30 | Análise de exemplos bons e ruins (abaixo) |
| — | 10 | intervalo |
| 4 | 25 | Um ADR, dois públicos: o resumo para o negócio |
| 5 | 25 | Rastreabilidade: requisito → trade-off → ADR → diagrama, e de volta |
| 6 | 30 | Os [critérios de revisão](../templates/checklist_revisao_adr.md), a [rubrica](../banca/rubrica.md) e a organização da apresentação ([roteiro](../templates/apresentacao.md)) |

### Exemplos para os slides

* **ADR ruim** (para a turma criticar): "Decidimos usar mensageria porque é mais escalável." (Sem contexto, sem alternativa, sem custo, sem número, sem condição de revisão.)
* **O mesmo ADR, bom**: contexto com o limite de 500 avisos/s do provedor e a disponibilidade de 99,5%; alternativas (chamada direta na transferência, outbox + processo de envio, fila gerenciada); custos (mais um componente, consistência eventual, avisos atrasados) e riscos (aviso duplicado porque o provedor não elimina repetição); decisão; condição de revisão ("se o provedor passar a aceitar chave de deduplicação").
* **ADR substituído**: mostre um ADR "aceito" que o cartão 10× derruba, e o novo ADR que o substitui, com o antigo marcado "substituído por ADR-00N". Mudança justificada vale ponto.
* **Exemplo completo do formato**: o [ADR-000 do Lab 2](../labs/2_arquitetura/README.md#exemplo-de-adr), sobre `numeric(15,2)` do B5.
* **Dois públicos**: o resumo para o negócio de "registrar recusas" diz "o cliente consegue saber, depois de uma falha de conexão, se a transferência foi recusada e por quê", sem falar de tabela.
* **Decisões que a banca vai ver**: organização da solução, comunicação, armazenamento e integridade. Mostre como cada uma se liga a uma pergunta do `perguntas_arquitetura.md`.

### Perguntas para a turma

* Que decisão da sua equipe ninguém registrou, mas todo mundo "sabe"?
* Um ADR pode ser mudado depois de aceito? (Não: ele é **substituído** por outro.)
* Quem lê um ADR daqui a um ano, e o que essa pessoa precisa encontrar?

### Armadilhas comuns

* ADR como ata de reunião (várias decisões num arquivo).
* A alternativa perdedora escrita para perder.
* Documentar tudo no fim: o template está disponível desde o Lab 1 justamente para evitar isso.

### Deixe pronto para a banca

* Cada equipe sabe o que revisar na consolidação (os critérios) e quem apresenta cada parte (o roteiro de 12 min).
* Explique a dinâmica dos cartões de mudança de cenário (sem revelar qual cai para quem).

### Referências

* Michael Nygard, "Documenting Architecture Decisions" (2011), o texto que deu origem aos ADRs.
* adr.github.io e o modelo MADR (Markdown Architectural Decision Records).
* Olaf Zimmermann, "Y-Statements" (forma curta de registrar decisões).
* Simon Brown, *Software Architecture for Developers*, vol. 2 (documentação leve).
