# Avisos: o provedor caiu

**De:** Diego, da Engenharia de Dados

> O provedor de notificações ficou um minuto fora e as transferências pararam
> junto. Quando voltou, faltou aviso. E o Jurídico reclamou do que vai escrito
> neles. O código está no `chamados/p3.py`.

**Está resolvido quando:**

* a transferência é respondida como confirmada com o provedor fora do ar;
* nenhum aviso se perde, nem quando o provedor recusa um envio;
* nenhum aviso chega repetido;
* o envio respeita o contrato de 500 por segundo, e a fila zera em até 10 minutos
  depois que o provedor volta;
* o texto só mostra o valor, o primeiro nome e a inicial da outra pessoa.

## Como resolver

1. Releia as regras R11 e R12 no [caso](../../caso/README.md) e a restrição RS3 na
   [ficha](../../caso/ficha_requisitos.md).
2. Corrija `montar_avisos`, `confirmar_transferencia` e `despachar` (os nomes e
   os parâmetros ficam).
3. Confira: `make conferir c=p3`
