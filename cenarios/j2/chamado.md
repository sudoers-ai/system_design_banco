# A conta de capacidade não fecha

**De:** Eduardo, da Diretoria Comercial

> Vou apresentar o lançamento na diretoria e os números da planilha de capacidade
> não batem com a ficha de requisitos. Pode revisar o `chamados/j2.py`?

**Está resolvido quando:** cada conta do arquivo dá o número certo, usando a
[ficha de requisitos](../../caso/ficha_requisitos.md). O pico é sobre a média,
cada transferência avisa duas pessoas e grava dois lançamentos, e "10×" é dez vezes.

## Como resolver

1. Rode para ver os números de hoje: `python3 chamados/j2.py`
2. Corrija as contas (não os números da ficha, no alto do arquivo).
3. A última conta: se o pico de 10× durar 1 hora e o provedor aceitar no máximo o
   limite dele, quantos avisos ficam esperando no fim dessa hora?
4. Confira: `make conferir c=j2`
