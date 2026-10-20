# 📋 Ficha de requisitos — Banco Sudoers: transferir, acompanhar e avisar

> ⬅️ [O caso](./README.md) · usada no [Lab 2](../labs/2_arquitetura/README.md), seção 2.1

> ⚠️ **Números didáticos.** Todos os valores desta ficha foram escolhidos
> para a turma calcular e decidir. São coerentes entre si, mas **não são**
> do Itaú, de nenhum banco nem de nenhum sistema real. Na banca, ninguém vai
> perguntar "isso é realista?". A pergunta vai ser "a sua arquitetura
> cumpre isso?".

**Siglas desta ficha:** R = regra de negócio (no [caso](./README.md#regras-de-negócio));
RF = requisito funcional; RNF = requisito não funcional (V = volume,
L = latência, D = disponibilidade, I = integridade, S = segurança,
O = operação); RS = restrição; PR = premissa. Cite os códigos nos
requisitos, nos trade-offs e nos ADRs.

---

## Requisitos funcionais

| # | O sistema precisa... | Regras |
|---|---|---|
| RF1 | permitir que o cliente **solicite uma transferência** interna, informando conta de destino, valor, descrição opcional e uma **chave da solicitação** | R5, R6, R9 |
| RF2 | **confirmar ou recusar** a transferência, com o motivo da recusa, sem nunca debitar sem creditar e sem processar a mesma chave duas vezes | R4, R7, R8, R9, R14 |
| RF3 | devolver, na resposta da confirmação, o **saldo da conta de origem** depois da transferência (no B5, `transferir()` devolve só o id da transferência) | RNF-I4 |
| RF4 | informar a **situação de uma solicitação pela chave**: confirmada, recusada (com motivo) ou não recebida | R13 |
| RF5 | mostrar o **saldo** e o **extrato** por período das contas do próprio cliente | R10, R15 |
| RF6 | **avisar** quem enviou e quem recebeu depois da confirmação, sem dado sensível | R11, R12 |
| RF7 | permitir que o **atendente** confirme se uma transferência aconteceu, com dados mínimos | R15 |
| RF8 | impedir transferências de e para contas **bloqueadas ou encerradas** a partir do momento do bloqueio | R4 |
| RF9 | permitir que o **analista de prevenção a fraudes** bloqueie e desbloqueie contas, numa tela interna do produto, com efeito imediato | R4 |

---

## Volume

| # | Métrica | Previsto no lançamento | Crescimento 10× (em até 2 anos) |
|---|---|---|---|
| RNF-V1 | Contas ativas | 2.000.000 | 20.000.000 |
| RNF-V2 | Transferências por dia | 1.728.000 (média de **20 por segundo**) | 17.280.000 (média de 200 por segundo) |
| RNF-V3 | Transferências por segundo, **no pico** | **200/s** (10× a média, no dia de pagamento, por até 1 hora) | **2.000/s** |
| RNF-V4 | Consultas de saldo e extrato por segundo, no pico | **4.000/s** (20 consultas para cada transferência) | **40.000/s** |
| RNF-V5 | Avisos por segundo, no pico | **400/s** (2 por transferência: quem envia e quem recebe) | **4.000/s** |
| RNF-V6 | Lançamentos novos por dia | 3.456.000 (2 por transferência) | 34.560.000 |
| RNF-V7 | Espaço dos lançamentos por ano (premissa: 300 bytes por lançamento, com índices) | ~380 GB | ~3,8 TB |

<details>
<summary>De onde saem as contas</summary>

* 1.728.000 transferências ÷ 86.400 segundos do dia = 20 por segundo, em média.
* Pico = 10 × 20 = 200 por segundo.
* Consultas no pico = 200 × 20 = 4.000 por segundo.
* Avisos no pico = 200 × 2 = 400 por segundo.
* Lançamentos por ano = 3.456.000 × 365 ≈ 1,26 bilhão; × 300 bytes ≈ 378 GB.

</details>

## Latência

Medida **na entrada do sistema do banco** (sem contar a rede do celular).

| # | Operação | p95 | p99 |
|---|---|---|---|
| RNF-L1 | Solicitar transferência (até a resposta: confirmada ou recusada) | 800 ms | 2 s |
| RNF-L2 | Consultar saldo | 200 ms | 500 ms |
| RNF-L3 | Consultar extrato (30 dias, primeira página com 50 lançamentos) | 500 ms | 1 s |
| RNF-L4 | Consultar a situação de uma solicitação pela chave | 300 ms | 800 ms |
| RNF-L5 | Aviso aceito pelo provedor, contado a partir da confirmação (com o provedor no ar) | 10 s | 30 s |

> **O app desiste depois de 5 segundos** sem resposta e mostra "Não foi
> possível confirmar. Verificando...". Como o p99 da transferência é 2 s,
> isso acontece em menos de 1% dos pedidos, mas **acontece**: em 1.728.000
> transferências por dia, menos de 1% ainda pode ser **até ~17 mil**
> clientes sem resposta.

> **p95 e p99:** "p95 = 800 ms" quer dizer que 95% dos pedidos respondem em
> até 800 ms. Os 5% restantes podem demorar mais, até o limite do p99.

## Disponibilidade

Meta mensal, num mês de 30 dias (43.200 minutos).

| # | Capacidade | Meta | Indisponibilidade máxima no mês |
|---|---|---|---|
| RNF-D1 | Transferir | 99,9% | 43,2 min |
| RNF-D2 | Consultar saldo, extrato e situação | 99,95% | 21,6 min |
| RNF-D3 | Avisar | sem meta própria: depende do provedor (99,5% contratados, RS3) | enquanto o provedor estiver fora, os avisos **atrasam**; nenhum se perde (R11) |

> Repare: **consultar** tem meta **maior** que transferir. A sua
> arquitetura permite consultar o saldo enquanto as transferências estão
> fora do ar?

## Integridade e recuperação

| # | Requisito |
|---|---|
| RNF-I1 | **Nenhuma transferência confirmada pode ser perdida** (RPO = 0 para transferências confirmadas). |
| RNF-I2 | Depois de um incidente grave, transferir volta em até **30 minutos** (RTO = 30 min). |
| RNF-I3 | As invariantes do B5 valem **sempre**: saldo = créditos − débitos em toda conta; a soma dos saldos é igual à soma dos aportes; nenhum saldo negativo. |
| RNF-I4 | Saldo e extrato podem ficar **até 5 segundos atrás** da confirmação. A resposta da transferência já traz o saldo novo da origem (RF3). |
| RNF-I5 | A situação de uma solicitação pela chave pode ser consultada por pelo menos **30 dias**. |

> No B5, o backup lógico medido no Lab 2 **não** atinge RPO = 0. Chegar lá
> é um problema que a arquitetura precisa resolver, em conceito.

## Segurança

| # | Requisito |
|---|---|
| RNF-S1 | Todo tráfego é cifrado (TLS), **inclusive entre componentes internos**. |
| RNF-S2 | O cliente só acessa as próprias contas (R15); a identidade vem do token do Login Sudoers. |
| RNF-S3 | Os avisos não levam CPF, saldo nem número completo de conta (R12). |
| RNF-S4 | **Um único ponto** do sistema altera saldo por transferência. No B5, é a função `banco.transferir()`: o perfil do app lê contas, transferências e lançamentos, mas só altera dados por meio dela (não tem `UPDATE` em `contas`). Os aportes são uma simplificação fora do produto. |

## Operação

| # | Requisito |
|---|---|
| RNF-O1 | Toda solicitação é **rastreável pela chave** em todos os componentes por onde passa (registro e correlação). |
| RNF-O2 | Avisos não entregues ficam **visíveis** para a operação (quantos, há quanto tempo). |

---

## Restrições

O que a equipe **não** pode mudar.

| # | Restrição |
|---|---|
| RS1 | Contas, transferências e lançamentos continuam no **PostgreSQL** modelado no B5. Outros armazenamentos podem ser propostos para outras finalidades (consulta, avisos, registros). |
| RS2 | A autenticação do cliente é do **Login Sudoers**: o app recebe um token de acesso e o envia em cada pedido. O produto não guarda senha. |
| RS3 | O **Provedor de notificações** é externo. Ele tem uma API HTTPS que aceita **até 500 avisos por segundo** pelo contrato, com disponibilidade contratada de **99,5%**. Ele **não elimina repetições**: se o banco mandar o mesmo aviso duas vezes, o cliente recebe duas vezes. |
| RS4 | Abertura, encerramento e dados cadastrais de contas pertencem ao time de **Cadastro**. O produto lê a situação da conta, mas não abre nem encerra contas. O **bloqueio e o desbloqueio** são feitos pelo analista de prevenção a fraudes, numa tela interna do produto (RF9). |
| RS5 | Não há implementação neste bloco: a entrega é a **arquitetura documentada**. Tecnologias citadas (filas, réplicas, cache) são escolhas de projeto que precisam ser justificadas, não instaladas. |

## Premissas que a equipe pode revisar

A ficha começa com estas premissas. A equipe pode **mudá-las**, desde que
escreva a mudança no `requisitos.md` e diga por quê.

| # | Premissa |
|---|---|
| PR1 | O pico de 200 transferências/s acontece no dia de pagamento e dura até 1 hora. |
| PR2 | Cada transferência gera 20 consultas (o cliente confere saldo e extrato antes e depois). |
| PR3 | O extrato consultado no app cobre no máximo os últimos 12 meses. Prazos de **retenção** dos dados não são decisão da equipe: são definidos com Jurídico e Compliance. |
| PR4 | O app gera a chave da solicitação (um UUID) **uma vez por pedido** do cliente e a reaproveita em todo reenvio desse pedido. |
