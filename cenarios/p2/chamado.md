# O app diz «verificando» e o atendimento não sabe responder

**De:** Carla, do Atendimento

> O cliente liga com o app parado em "verificando". Eu consulto e aparece "não
> recebida", mas às vezes o dinheiro já saiu, e às vezes a transferência foi
> recusada por saldo. Preciso confiar nessa consulta. O código está no
> `chamados/p2.py`.

**Está resolvido quando** a consulta pela chave responde a verdade:

* **confirmada** se o dinheiro saiu, mesmo que a instância tenha caído logo depois;
* **recusada**, com o motivo, se o banco recusou, perguntando a qualquer instância;
* **não recebida** se nada aconteceu;
* e nunca conta a um cliente o que é de outro.

## Como resolver

1. Releia as regras R13, R14 e R15 no [caso](../../caso/README.md).
2. Corrija as funções `atender` e `situacao` (os nomes e os parâmetros ficam). A
   transferência continua sendo feita pelo banco: não dá para mudar o que ele faz.
3. Confira: `make conferir c=p2`
