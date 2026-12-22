# A transferência não pode cair junto com o resto

**De:** Bruno, de Produto

> No mês passado o provedor de notificações falhou e ninguém conseguiu transferir.
> Depois o primário reiniciou e o app nem saldo mostrava. O combinado é 99,9% para
> transferir e 99,95% para consultar. O mapa do que cada operação usa está no
> `chamados/s3.py`.

**Está resolvido quando:**

* **transferir** fica de pé em pelo menos 99,9% do tempo;
* **consultar** saldo e extrato fica de pé em pelo menos 99,95%;
* o aviso é anotado mesmo com o provedor fora (R11: ele não se perde);
* cada operação continua passando pelo que não pode faltar: o login, a API dela e o
  banco (quem decide a transferência é o primário; a consulta pode ler de uma cópia).

## Como resolver

1. Releia RNF-D1 e RNF-D2 na [ficha](../../caso/ficha_requisitos.md). As consultas
   têm a própria API (`api_consulta`).
2. Reescreva a função `rota`. A tabela de disponibilidade fica como está.
3. Confira: `make conferir c=s3`. A conferência mostra o percentual de cada operação.
