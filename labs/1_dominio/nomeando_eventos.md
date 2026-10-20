# 🏷️ Como nomear eventos

> ⬅️ [Lab 1](./README.md#12-os-acontecimentos-da-transferência)

Um evento é **algo que aconteceu no negócio** e que importa para alguém.
O nome é a parte mais importante da nota: é ele que vira linguagem ubíqua,
nome de mensagem, título de linha no extrato.

## As seis regras

| # | Regra | Em vez de... | Escreva... |
|---|---|---|---|
| 1 | **Passado**: o evento já aconteceu | `Bloquear conta` (isso é comando) | `Conta bloqueada` |
| 2 | **Palavras do negócio**, não da tecnologia | `Registro inserido na tabela`, `Mensagem publicada no tópico`, `HTTP 200 devolvido` | o fato que o negócio reconhece: `Aporte recebido` |
| 3 | **Específico**: um leitor sabe exatamente o que aconteceu | `Conta processada`, `Status atualizado` | `Conta encerrada`, `Conta desbloqueada` |
| 4 | **Um fato por nota** | `Conta bloqueada e cliente avisado` | duas notas: `Conta bloqueada`, `Titular avisado do bloqueio` |
| 5 | **Algo que alguém quer saber**: se ninguém reage nem consulta, talvez não seja evento | `Tela de confirmação exibida` | (provavelmente não é evento) |
| 6 | **Sem CRUD**: "criado, alterado, excluído" esconde o significado | `Conta alterada` | o que mudou e por quê: `Conta bloqueada por suspeita de fraude` |

## Perguntas para testar um nome

* Um gerente de agência entenderia a nota sem explicação?
* O nome continua verdadeiro se a tecnologia mudar (outro banco de dados, outra fila)?
* Dá para colocar "quando..." na frente? ("Quando a conta foi bloqueada..." funciona; "Quando processar..." não.)
* Duas notas com nomes diferentes são **o mesmo fato**? Se sim, escolham um nome e ponham o outro no glossário como sinônimo a evitar.
* Uma nota com um nome só esconde **dois fatos diferentes**? (Ex.: um evento que vale tanto para "deu certo" quanto para "deu errado".)

## Palavras que pedem atenção

| Palavra | Por que desconfiar |
|---|---|
| processada, tratada, efetuada | dizem que algo foi feito, mas não **o quê** nem **com que resultado** |
| atualizado, alterado, modificado | é CRUD; qual fato de negócio está por trás? |
| enviado (sem complemento) | enviado **para quem**? e chegou? |
| erro, falha, exceção | falha técnica ou fato de negócio? Saldo insuficiente não é um "erro": é o motivo de uma recusa (R7). O evento é `Transferência recusada por saldo insuficiente` |
| sistema, API, banco, tabela, fila | tecnologia; deixe para o Lab 2 |

## Exemplos de outro fluxo (o bloqueio de conta)

```
🟧 Suspeita de fraude registrada   →   🟧 Conta bloqueada   →   🟧 Titular avisado do bloqueio   →   🟧 Conta desbloqueada
```

Nenhum deles fala de tabela, tela ou mensagem, e todos fariam sentido para
quem trabalha no banco.
