# 🏦 O caso: Banco Sudoers — transferir, acompanhar e avisar

> ⬅️ [README principal](../README.md) · leia antes do Lab 1 (ou nos primeiros 15 minutos dele)

Este enunciado é **autossuficiente**: dá para fazer o B6 inteiro sem ter
terminado nenhum lab do B5. Quem fez o B5 vai reconhecer o banco, os nomes
e as regras: é o mesmo caso, agora visto de cima.

---

## O produto

O Banco Sudoers vai lançar no app um produto com três capacidades:

1. **Transferir** dinheiro entre contas do próprio banco (transferência interna);
2. **Acompanhar** o dinheiro: consultar o **saldo** e o **extrato**;
3. **Avisar**: quem envia e quem recebe são **notificados** da transferência.

Neste bloco, o sistema que você vai desenhar se chama **Transferências
Sudoers**, e o aplicativo do cliente, **App Sudoers**.

No B5, o time de dados construiu e protegeu o **banco de dados** desse
produto. No B6, você é a pessoa de **arquitetura**: precisa entender como o
negócio funciona, decidir como o sistema inteiro se organiza em volta desse
banco e **defender** as decisões diante de falhas e de crescimento.

> 🎯 **O que você vai produzir:** artefatos, não código. Quadro de
> domínio, glossário, contextos, requisitos, diagramas C4, tabela de
> trade-offs, ADRs e a análise de falhas. Ninguém precisa implementar API,
> fila, Kafka, Kubernetes ou serviço novo, nem subir o ambiente Docker do
> B5.

> 🔗 **O que você já viu em outros blocos** (ajuda, mas não é
> pré-requisito): no B1, uma API REST de transferência com contrato OpenAPI
> e a publicação de um evento de confirmação em mensageria; no B5, o banco
> de dados deste produto. Essas tecnologias podem aparecer nas suas
> decisões como **alternativas**, nunca como resposta obrigatória.

### Uma transferência, contada pelo negócio

Ana abre o app e vê o saldo: R$ 1.200,00. Escolhe "Transferir", digita a
agência e a conta de Bruno, que também é cliente do Banco Sudoers, e o
valor: R$ 150,00. Confirma. O app mostra **"Transferência confirmada"** e o
saldo novo, R$ 1.050,00. Segundos depois, Ana recebe um aviso "Você enviou
R$ 150,00 para Bruno S." e Bruno recebe "Você recebeu R$ 150,00 de Ana P.".
Os dois veem o movimento no extrato.

Nem sempre é assim. O saldo pode não bastar, a conta de Bruno pode estar
bloqueada, o celular de Ana pode perder o sinal no meio, Ana pode tocar duas
vezes em "Confirmar", o fornecedor que entrega os avisos pode estar fora do
ar. **O negócio precisa de uma resposta para cada um desses casos**, e a
arquitetura precisa garanti-la.

---

## Quem participa

| Quem | Tipo | O que faz no produto |
|---|---|---|
| **Cliente** | pessoa | titular de uma ou mais contas; transfere, consulta saldo e extrato, recebe avisos |
| **Destinatário** | pessoa | titular da conta que recebe; também é cliente do Banco Sudoers |
| **Atendente da central** | pessoa | quando um cliente liga, confirma se uma transferência aconteceu (com dados mínimos: nome abreviado, CPF mascarado) |
| **Analista de prevenção a fraudes** | pessoa | bloqueia e desbloqueia contas suspeitas |
| **Login Sudoers** | sistema que já existe | autentica o cliente e entrega ao app um token de acesso. Não faz parte do produto |
| **Cadastro de clientes e contas** | processo de outro time | abre contas, encerra contas e mantém dados cadastrais. Não faz parte do produto, mas o produto precisa saber se a conta existe, de quem é e em que situação está |
| **Provedor de notificações** | empresa contratada | entrega os avisos no celular (push) e por e-mail, por uma API HTTPS. Detalhes na [ficha de requisitos](./ficha_requisitos.md#restrições) |

---

## Objetivos do negócio

| # | Objetivo |
|---|---|
| O1 | Transferir entre contas do banco **sem duplicidade e sem criar nem sumir com dinheiro** |
| O2 | O cliente **acompanha** o próprio dinheiro: saldo e extrato coerentes com o que foi confirmado |
| O3 | Quem envia e quem recebe **ficam sabendo** da transferência em poucos segundos |
| O4 | Diante de qualquer falha, o cliente **consegue descobrir** o que aconteceu com o pedido dele |
| O5 | Aguentar o **crescimento previsto** (10 vezes) sem redesenhar tudo |

---

## Regras de negócio

As regras R1 a R10 são **as mesmas do B5** (Lab 1, "O enunciado"), com a
mesma numeração. As regras R11 a R15 são novas: nascem das capacidades que
o B6 acrescenta.

| # | Regra | Origem |
|---|---|---|
| R1 | Um **cliente** tem nome, CPF (único), e-mail, telefone, data de nascimento e renda mensal informada. | B5 |
| R2 | Um cliente pode ter **uma ou mais contas**. Toda conta pertence a exatamente um cliente. | B5 |
| R3 | A conta é identificada por **agência (4 dígitos) + número (6 dígitos)**, únicos juntos. | B5 |
| R4 | A conta tem **saldo** e **situação**: ativa, bloqueada ou encerrada. Só conta **ativa** envia ou recebe. | B5 |
| R5 | Uma **transferência** tem conta de origem, conta de destino (diferentes), valor e descrição opcional. | B5 |
| R6 | O valor é em reais, **maior que zero**, com **no máximo 2 casas decimais**. Não pode haver erro de arredondamento. | B5 |
| R7 | **Sem cheque especial**: a conta nunca fica com saldo negativo. Sem saldo, a transferência é recusada. | B5 |
| R8 | Débito na origem e crédito no destino acontecem **juntos ou não acontecem**. | B5 |
| R9 | O app pode reenviar a mesma solicitação (rede caiu, cliente clicou duas vezes). A mesma solicitação **nunca** é processada duas vezes. | B5 |
| R10 | O extrato mostra cada movimento da conta: data, tipo (crédito ou débito), valor e a transferência de origem. | B5 |
| R11 | Depois da confirmação, quem enviou e quem recebeu são **notificados**. O aviso **não faz parte** da transferência: se ele falhar, a transferência continua confirmada. Nenhum aviso de transferência confirmada pode se perder; ele pode atrasar. | B6 |
| R12 | O aviso leva só o necessário: valor e primeiro nome com a inicial do sobrenome da outra parte. **Nunca** CPF, saldo ou número completo de conta. | B6 |
| R13 | Se o app ficar sem resposta, o cliente precisa conseguir descobrir, **pela chave da solicitação**, se ela foi **confirmada**, **recusada** (e por quê) ou se **não chegou** ao banco. | B6 |
| R14 | Uma transferência recusada tem um **motivo** que o cliente entende: saldo insuficiente, conta bloqueada, conta encerrada, conta inexistente, valor inválido, origem igual ao destino ou chave já usada com outros dados. | B6 |
| R15 | O cliente só vê saldo, extrato e solicitações das **próprias contas**. O atendente vê transferências com **dados mínimos** (nome abreviado, CPF mascarado), como no B5. | B6 |

## O que o sistema mais vai fazer (padrões de acesso)

P1 a P4 vêm do B5. P5 e P6 são novos.

| # | Operação | Frequência |
|---|---|---|
| P1 | Extrato de **uma conta** num **período** (o mês, os últimos 30 dias) | altíssima: toda abertura do app |
| P2 | Saldo de uma conta | altíssima |
| P3 | Uma transferência pela chave da solicitação (para responder ao reenvio) | alta |
| P4 | Transferências de uma conta (enviadas e recebidas) num período | média: atendimento e auditoria |
| P5 | Situação de uma solicitação pela chave, depois de um timeout (R13) | média, com picos quando a rede falha |
| P6 | Avisos ainda não entregues, para tentar de novo (R11) | contínua, cresce quando o provedor falha |

Os números (quantas por segundo, em quanto tempo) estão na
**[ficha de requisitos](./ficha_requisitos.md)**, usada no Lab 2.

---

## Limites do escopo

| Dentro do produto | Fora do produto (não desenhe) |
|---|---|
| transferência interna entre contas do Banco Sudoers | PIX, TED, boleto, câmbio, outras divisas |
| saldo e extrato | agendamento, limites diários, tarifas e juros |
| situação de uma solicitação pela chave | abertura, encerramento e cadastro de contas (é do time de Cadastro) |
| avisos de transferência para quem envia e quem recebe | autenticação do cliente (é do Login Sudoers) |
| bloqueio e desbloqueio de contas pelo analista, numa tela interna, e o efeito disso nas transferências | a investigação de fraude em si (o analista decide bloquear) |
| consulta do atendimento | contestação, estorno e devolução |
| | entrada de dinheiro de fora (no caso, só por **aportes**, como no B5) |

> Se a sua equipe achar que algo de fora é indispensável, registre como
> **questão em aberto**, não desenhe.

### Simplificações didáticas

As mesmas do B5 (as três primeiras) e mais duas, do B6 (as duas últimas):

* só **transferência interna**; o dinheiro "de fora" entra por **aportes** (um crédito sem transferência);
* uma única divisa (o real) e nenhum juro;
* todos os dados são **sintéticos**;
* os **números** da ficha de requisitos são **didáticos**: foram escolhidos para a turma calcular e decidir. Não são de nenhum banco ou sistema real;
* os sistemas vizinhos (Login Sudoers, Cadastro, Provedor de notificações) **funcionam como descrito** aqui; você não precisa desenhar o lado de dentro deles.

---

## O que já existe (B5) e o que é proposta (B6)

Esta tabela é a fronteira mais importante do bloco. O que está na coluna
do B5 **roda hoje** no container do B5. O que está na coluna do B6 **ainda
não existe**: é o que a sua equipe vai propor, no papel.

| Tema | ✅ Já implementado no B5 | 📐 Proposta de evolução no B6 |
|---|---|---|
| **Modelo de dados** | 4 tabelas no PostgreSQL 17: `clientes`, `contas`, `transferencias`, `lancamentos` | quem é **dono** de cada conjunto de dados numa arquitetura com vários responsáveis |
| **Transferência** | a função `banco.transferir(chave, origem, destino, valor)` debita e credita **na mesma transação** e trava as contas na ordem do id | onde essa regra mora quando há app, API, avisos e atendimento; quem pode chamá-la |
| **Não duplicar (R9)** | coluna `chave_idempotencia uuid UNIQUE`; repetir a chave devolve a mesma transferência, sem debitar de novo | quem gera a chave, como o app reenvia, e como a repetição atravessa as outras partes (o aviso também não pode sair duas vezes?) |
| **Recusa (R14)** | a função recusa com uma mensagem de erro e **desfaz tudo**: a recusa não deixa registro no banco | como o cliente descobre que foi recusada (R13), se a recusa precisa ser registrada e onde |
| **Saldo e extrato** | saldo guardado em `contas`, extrato em `lancamentos` com índice `(conta_id, criado_em)` | como atender 4.000 consultas/s no pico e 40.000/s com 10× (réplica? cache? defasagem aceitável?) |
| **Integridade** | `banco.auditoria()` confere as invariantes: saldo = créditos − débitos, soma dos saldos = soma dos aportes | como manter essas invariantes quando houver mais de um componente e mais de um armazenamento |
| **Avisos (R11, R12)** | **não existem** | tudo: quando, como e por quem o aviso sai, sem atrasar nem comprometer a transferência |
| **App e canais** | **não existem**: o "app" é o psql, e um comando de carga simula muitos clientes | o app, a API e a autenticação pelo Login Sudoers |
| **Situação pela chave (R13, P5)** | só para a transferência **confirmada** (P3); recusada e não recebida são indistinguíveis | as três respostas (confirmada, recusada, não chegou) |
| **Acesso** | perfis `perfil_aplicacao` (lê contas, transferências e lançamentos; só altera dados por meio de `transferir()`; sem `UPDATE` em `contas`), `perfil_atendimento` (só a visão `vw_atendimento_transferencias`), `perfil_admin` | quem acessa o quê **entre componentes**, não só entre pessoas |
| **Recuperação** | backup lógico (`pg_dump`) com RPO e RTO **medidos**; o RPO medido **não é zero** | como chegar às metas da ficha (nenhuma transferência confirmada perdida; volta em 30 min) |
| **Criptografia** | TLS com `verify-full`, backup cifrado com `gpg`, renda cifrada com `pgcrypto` | protocolos e proteção em cada relação entre os containers |

### Para quem não fez o B5: o banco em uma figura

```mermaid
erDiagram
    clientes ||--o{ contas : "tem"
    contas ||--o{ transferencias : "origem"
    contas ||--o{ transferencias : "destino"
    contas ||--o{ lancamentos : "extrato"
    transferencias ||--o{ lancamentos : "1 débito + 1 crédito"
    clientes {
        bigint id PK
        char cpf UK
        text nome
    }
    contas {
        bigint id PK
        bigint cliente_id FK
        numeric saldo "nunca negativo"
        text status "ativa, bloqueada, encerrada"
    }
    transferencias {
        bigint id PK
        uuid chave_idempotencia UK
        bigint conta_origem_id FK
        bigint conta_destino_id FK
        numeric valor
    }
    lancamentos {
        bigint id PK
        bigint conta_id FK
        bigint transferencia_id FK "nulo = aporte"
        char tipo "C ou D"
        numeric valor
    }
```

Em uma frase: **toda transferência confirmada é uma linha em
`transferencias` e dois lançamentos (um débito e um crédito), gravados junto
com a atualização dos dois saldos, numa única transação**. Quem quiser ver
o código: o arquivo
[`02_transferencia.sql`](https://github.com/sudoers-ai/database_engineer_banco/blob/main/labs/1_modelagem/sql/02_transferencia.sql)
do repositório do B5.

---

## Para começar

* **Lab 1** usa este enunciado: [Domínio e responsabilidades](../labs/1_dominio/README.md).
* **Lab 2** acrescenta os números: [ficha de requisitos](./ficha_requisitos.md) e [Arquitetura e decisões](../labs/2_arquitetura/README.md).
