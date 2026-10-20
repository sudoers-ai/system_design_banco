# 🃏 Cartões de situações

> ⬅️ [Lab 1](./README.md#14-exceções-e-dúvidas) · cerca de 6 minutos por cartão

Cada cartão conta uma situação **do ponto de vista do negócio**. Para cada
um, coloque no quadro os eventos, as regras, o que o cliente vê e as
dúvidas. A linha **"No B5"** diz o que o banco de dados já faz hoje: é um
fato, não a resposta do B6.

---

## Cartão 1 — Saldo insuficiente

Carla tem R$ 80,00 e tenta transferir R$ 100,00 para Diego.

* O que acontece no negócio? Que evento fica registrado (se algum)?
* O que Carla vê no app? E Diego, fica sabendo de alguma coisa?
* Se Carla receber R$ 50,00 e tocar em "tentar de novo" **com a mesma
  solicitação**, o que deveria acontecer?
* O atendente consegue ver essa tentativa quando Carla ligar?

> **No B5:** a função `transferir()` recusa com a mensagem "saldo
> insuficiente" e **desfaz tudo**, inclusive o registro da solicitação.
> Nada fica gravado.

---

## Cartão 2 — Conta bloqueada

Às 10h00, o analista de prevenção a fraudes bloqueia a conta de Eduardo.
Às 10h01, Fernanda tenta transferir R$ 200,00 **para** Eduardo.

* Quem decide o bloqueio e quem precisa saber dele?
* A transferência de Fernanda deve ser recusada? Com que motivo, sem expor
  que a conta de Eduardo está sob suspeita?
* E uma transferência de Eduardo que **começou** às 09h59:59 e ainda não
  terminou?
* O bloqueio vem do produto ou de fora dele?

> **No B5:** `status` da conta pode ser `ativa`, `bloqueada` ou
> `encerrada`; a função recusa se a origem ou o destino não estiverem
> ativos, lendo a situação **com a conta travada**, na mesma transação.

---

## Cartão 3 — Solicitação repetida

Gabriel toca duas vezes em "Confirmar". O app manda a **mesma
solicitação** (mesma chave) duas vezes, com 300 ms de diferença. Os dois
pedidos chegam ao banco quase juntos.

* Quantas transferências devem existir no fim? Quantos débitos?
* Quantos avisos Gabriel e o destinatário devem receber?
* O que o segundo pedido recebe como resposta?
* E se a segunda solicitação tiver a mesma chave mas **outro valor**?

> **No B5:** a chave da solicitação é `UNIQUE`. O segundo pedido com a
> mesma chave devolve a **mesma** transferência, sem debitar de novo; com a
> mesma chave e outro valor, é recusado.

---

## Cartão 4 — Timeout depois da confirmação

Helena transfere R$ 500,00 para Igor. No banco, a transferência é
**confirmada** em 1,2 s. Mas o sinal do celular de Helena cai no caminho de
volta, e o app fica 5 s sem resposta. O app mostra: "Não foi possível
confirmar. Verificando...".

* O dinheiro saiu ou não? Quem sabe a resposta certa?
* O que o app deve fazer agora? Reenviar? Perguntar? Com que informação?
* Helena, nervosa, abre o app de novo e cria **outra** transferência de
  R$ 500,00 (nova solicitação, nova chave). O que acontece? É o mesmo caso
  do cartão 3?
* Igor deve receber o aviso mesmo que Helena ainda não saiba do resultado?

> **No B5:** a transferência confirmada fica gravada. Reenviar a **mesma**
> chave devolve a mesma transferência (como no cartão 3). Uma chave nova é
> outra solicitação.

---

## Cartão 5 — Falha no aviso

João transfere R$ 75,00 para Karina. A transferência é confirmada. O
Provedor de notificações está fora do ar há 40 minutos e só volta daqui a
1 hora.

* A transferência deveria ter sido recusada por causa disso?
* O que João vê? E Karina, quando fica sabendo?
* Quando o provedor voltar, o que acontece com os avisos atrasados? E se o
  provedor responder "erro" mas tiver entregado mesmo assim, o aviso sai
  duas vezes?
* Quem precisa saber que há avisos parados?

> **No B5:** não existem avisos. O provedor é externo, aceita até 500
> avisos por segundo e **não elimina repetições** (ficha de requisitos,
> restrição RS3).
