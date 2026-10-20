# ❓ Banco de perguntas individuais

> ⬅️ [Banca](./README.md#apresentações-e-perguntas) · use **na arquitetura
> da equipe**: troque "o seu container X" pelo nome que a equipe usou

O instrutor faz pelo menos uma pergunta a cada integrante, misturando os
blocos. As respostas esperadas, para cada alternativa de arquitetura,
ficam no pacote do instrutor (fora deste repositório).

## Domínio

1. Qual é a diferença entre "transferência solicitada" e "transferência efetivada" no glossário de vocês? Onde essa diferença aparece na arquitetura?
2. Por que esta fronteira entre dois contextos e não outra? O que daria errado se eles fossem um só?
3. "Conta" quer dizer a mesma coisa para o Login Sudoers e para o banco? Como a arquitetura lida com isso?
4. Qual contexto é o núcleo do produto? Por que ele, e não o de avisos?
5. Um contexto de vocês corresponde a uma tabela do B5? Se sim, por que não é só uma tabela?
6. Que dúvida do Lab 1 continua em aberto, e quem precisaria decidi-la?

## Requisitos

7. Qual meta da ficha mais influenciou a arquitetura de vocês? Mostre onde.
8. A meta de consultas (99,95%) é maior que a de transferir (99,9%). O que isso exigiu do desenho?
9. O que significa p99 = 2 s para a transferência, e por que o app desiste aos 5 s?
10. Que premissa vocês mudaram ou acrescentaram? O que acontece se ela estiver errada?

## C4

11. Neste diagrama de containers, o que é um container? Ele precisa rodar em Docker?
12. Quem é o dono deste armazenamento? Quem mais lê dele, e como?
13. Por que vocês detalharam este container no diagrama de componentes?
14. Siga uma transferência pelos componentes, da chegada do pedido até a resposta.
15. Que protocolo há nesta seta, e por que ele?

## Decisões

16. Qual alternativa perdeu nesta decisão, e em que cenário ela teria ganhado?
17. Qual o custo da alternativa que vocês escolheram?
18. Que fato faria vocês revisarem este ADR?
19. Explique este ADR para uma pessoa do produto, sem termos técnicos.
20. A tabela de trade-offs e o C4 dizem a mesma coisa sobre a comunicação entre componentes?

## Falhas e integridade

21. Quem pode alterar o saldo na arquitetura de vocês? Como isso é garantido?
22. Em que passo exato débito e crédito são confirmados?
23. O que impede a mesma solicitação de ser processada duas vezes, mesmo chegando ao mesmo tempo em instâncias diferentes?
24. E o aviso: o que impede o cliente de recebê-lo duas vezes? Isso é garantido ou é um risco aceito?
25. Depois de um timeout, como o cliente distingue "confirmada", "recusada" e "não chegou"?
26. O Provedor de notificações caiu por 1 hora. Alguma transferência deixa de ser feita? Algum aviso se perde?
27. Qual invariante do B5 seria mais fácil de quebrar na arquitetura de vocês, e o que a protege?
