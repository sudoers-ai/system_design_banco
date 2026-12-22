# Nenhuma transferência confirmada pode se perder

**De:** Teresa, diretora de Operações

> Se o servidor do banco queimar, ou o prédio inteiro ficar sem luz, quanto
> dinheiro "confirmado" some? Quero a resposta "nenhum", sem o sistema parar toda
> vez que uma cópia cair. Restaurar o backup leva 3 horas, e o combinado é voltar
> em 30 minutos. O plano está no `chamados/s2.py`.

**Está resolvido quando:**

* caindo **uma máquina** qualquer, nenhuma transferência confirmada se perde;
* caindo **uma zona** inteira, também não;
* com um standby fora (qualquer um), as transferências continuam sendo confirmadas;
* morto o primário, o escolhido para assumir tem tudo o que foi confirmado.

## Como resolver

1. Releia RNF-I1, RNF-I2, RNF-D1 na [ficha](../../caso/ficha_requisitos.md).
2. Mude o `PLANO` (nomes diferentes, zonas A, B ou C, até 3 standbys) e a função `promover`.
3. Confira: `make conferir c=s2`
