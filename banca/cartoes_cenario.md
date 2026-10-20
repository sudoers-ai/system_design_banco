# 🃏 Cartões de mudança de cenário

> ⬅️ [Banca](./README.md#apresentações-e-perguntas) · 5 minutos por equipe

O instrutor sorteia **um cartão** e **uma variante** para cada equipe,
depois da apresentação. Uma pessoa sorteada responde primeiro (cerca de 2
minutos); depois a equipe complementa.

A resposta boa **usa a arquitetura da própria equipe**: aponta o container,
o passo da sequência ou o ADR que trata o caso, diz o que muda e o que não
muda, e admite o que ficaria em risco.

---

## Cartão A — Pico de carga

**A1.** Uma campanha de fim de ano faz o pico subir para **2.000
transferências por segundo** (10×) por 1 hora (a duração do pico na premissa PR1), com **40.000 consultas**
de saldo e extrato por segundo.

**A2.** O volume médio não muda, mas uma promoção concentra **todo o
movimento do dia** em 30 minutos: cerca de 960 transferências por segundo
nesse intervalo.

Responda:

* Qual parte da sua arquitetura **satura primeiro**? Como você sabe?
* O que muda nos diagramas (algum container novo, alguma relação nova)?
* Algum ADR precisa ser revisto? Qual condição de revisão foi atingida?
* E os avisos: 2 por transferência contra o limite de 500/s do provedor?

---

## Cartão B — Timeout depois da confirmação

**B1.** A transferência foi confirmada no banco em 4,8 s (lenta, mas confirmada). A resposta ainda levaria meio segundo pela rede.
O app desistiu aos 5 s e mostrou "Verificando...". A cliente fechou o app
e abriu de novo 10 minutos depois.

**B2.** A transferência foi confirmada, mas o componente que responde ao
app caiu **depois** da confirmação e **antes** de responder. Não há
registro da resposta em lugar nenhum.

Responda:

* Onde fica a verdade sobre essa transferência, e quem pode consultá-la?
* O que o app mostra, e de onde tira essa informação (R13)?
* Se o app reenviar, com que chave? O que acontece no banco? E os avisos?
* Mostre o caminho na sua sequência ou no seu C4.

---

## Cartão C — Reenvio da solicitação

**C1.** A mesma solicitação (mesma chave) chega **três vezes em 1
segundo**, em instâncias diferentes do componente que recebe os pedidos.

**C2.** A primeira tentativa foi **recusada** por saldo insuficiente. Uma
hora depois, com saldo, o app reenvia **a mesma chave**.

Responda:

* Quantas transferências, débitos e avisos existem no fim?
* Que parte da sua arquitetura garante isso? E se ela estiver em outro
  container que não o banco?
* O que cada pedido recebe como resposta?
* (C2) A sua arquitetura registra recusas? O reenvio deveria transferir,
  recusar de novo ou responder "já foi recusada"? Onde isso está decidido?

---

## Cartão D — Indisponibilidade de dependência

**D1.** O **Provedor de notificações** fica fora do ar por 3 horas, a
partir do início do pico do dia de pagamento: 1 hora a 200
transferências/s e depois 2 horas no volume médio (20/s).

**D2.** A **réplica** ou o armazenamento que atende saldo e extrato fica
fora (se a sua arquitetura não tem um, pense no **banco de dados
financeiro** ficando lento: consultas levam 3 s).

Responda:

* O que continua funcionando? O que para? O que o cliente vê?
* (D1) Quantos avisos se acumulam? O que acontece quando o provedor
  volta: 500/s de limite, e as transferências novas continuam gerando
  avisos? Algum aviso sai duas vezes?
* (D2) A meta de 99,95% das consultas é maior que a de transferir (99,9%).
  A sua arquitetura permite consultar com o caminho de transferência
  degradado, e vice-versa?
* Quem fica sabendo do problema, e como (RNF-O2)?
