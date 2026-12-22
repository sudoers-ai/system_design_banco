# O diagrama de containers voltou da revisão

**De:** Mariana, da Plataforma de Dados

> A revisão de arquitetura devolveu o meu C4 de containers: "com este desenho, ninguém
> consegue implantar nem proteger o sistema". Pode completar o que falta no
> `chamados/j1.drawio`? As caixas e as setas estão certas, falta o que se escreve nelas.

**Está resolvido quando:**

* todo container diz a tecnologia, como em `[Container: app móvel]`;
* toda seta diz o quê e o protocolo, como em `Solicita transferência [HTTPS/JSON]`;
* todo o tráfego é cifrado (requisito RNF-S1 da ficha);
* o banco de dados diz quem é o dono dele: quem decide a transferência.

## Como resolver

1. Abra o `chamados/j1.drawio` no draw.io e salve por cima quando terminar.
2. Compare com o [guia rápido de C4](../../labs/2_arquitetura/guia_c4.md) e com a
   [ficha de requisitos](../../caso/ficha_requisitos.md).
3. Não apague nem renomeie caixas e setas: complete o texto delas.
4. Confira: `make conferir c=j1`
