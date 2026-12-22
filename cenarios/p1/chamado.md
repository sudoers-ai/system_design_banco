# Cliente debitado duas vezes

**De:** Rafaela, da Controladoria

> A conciliação achou clientes com duas saídas iguais, com segundos de diferença.
> Eles juram que confirmaram uma vez só. Começou depois que a API passou a rodar em
> três instâncias. O caminho do app até o banco está no `chamados/p1.py`.

**Está resolvido quando:**

* dois toques no botão, na mesma tela, fazem **uma** transferência;
* resposta que não chegou e nova tentativa do app: **uma** transferência;
* o mesmo pedido entregue a instâncias diferentes: **uma** transferência e a mesma resposta;
* a mesma chave com outro valor **não** é respondida como confirmada;
* duas transferências que o cliente fez de propósito, iguais em tudo, continuam **duas**.

## Como resolver

1. Releia as regras R9 e R14 no [caso](../../caso/README.md) e a premissa PR4 na
   [ficha](../../caso/ficha_requisitos.md).
2. Corrija as funções `app_confirmar` e `api_atender` (os nomes e os parâmetros ficam).
3. Confira: `make conferir c=p1`
