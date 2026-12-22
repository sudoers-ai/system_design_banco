# Consultas: o saldo que volta no tempo

**De:** Mariana, da Plataforma de Dados

> No pico, o app mostrou para clientes um saldo de antes da transferência que eles
> acabaram de fazer: a réplica estava muito atrasada. E quando ela cai, a consulta
> cai junto. Preciso de um plano: quantas réplicas e para onde vai cada consulta.
> Está no `chamados/s1.py`.

**Está resolvido quando,** com 4.000 consultas por segundo (o pico da ficha):

* todas são atendidas com as réplicas saudáveis, e também com **uma réplica fora**;
* ninguém recebe mais do que aguenta, nem consulta vai para quem está fora do ar;
* nenhuma resposta vem de uma réplica com mais de 5 segundos de atraso;
* com todas as réplicas atrasadas, o primário responde o que aguenta e o resto é
  recusado (não dá para derrubar quem grava as transferências);
* o plano cabe no orçamento de réplicas.

## Como resolver

1. Releia RNF-V4, RNF-D2 e RNF-I4 na [ficha](../../caso/ficha_requisitos.md).
2. Escolha `REPLICAS` e reescreva `escolher` (as capacidades do alto do arquivo ficam).
3. Confira: `make conferir c=s1`
