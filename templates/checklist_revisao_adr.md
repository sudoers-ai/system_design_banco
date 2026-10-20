# Critérios de revisão dos ADRs

> Entregue na **Aula 5**: a equipe usa estes critérios para revisar o
> conjunto de ADRs começado nos labs, antes da banca (na consolidação dos
> primeiros 20 minutos da Aula 6, ou antes, se quiser). Não é preciso
> entregar este arquivo: ele é a lista que o instrutor usa na banca.

## Para cada ADR

| # | Critério | Como verificar |
|---|---|---|
| 1 | **Uma decisão por ADR** | o título é uma frase no imperativo que cabe numa linha |
| 2 | **Estado claro** | proposto, aceito, substituído (por qual) ou descontinuado |
| 3 | **Contexto com números** | cita requisitos (R, RF, RNF, RS) e pelo menos um número da ficha |
| 4 | **Alternativas de verdade** | pelo menos duas, e a perdedora não é um espantalho |
| 5 | **Custo da escolhida** | a alternativa escolhida também tem custos e riscos escritos |
| 6 | **Justificativa ligada aos requisitos** | dá para dizer qual meta piora se a decisão for desfeita |
| 7 | **Consequências** | o que fica melhor, o que fica pior e o que precisa de cuidado |
| 8 | **Condição de revisão** | um fato ou número que faria a equipe rever a decisão |
| 9 | **Resumo para o negócio** | uma pessoa do produto entende sem saber o que é fila ou réplica |
| 10 | **Rastreável** | aponta para os diagramas e a tabela de trade-offs, e eles apontam de volta |

## Para o conjunto

| # | Critério |
|---|---|
| 11 | Há pelo menos **três** ADRs aceitos, cobrindo organização da solução, comunicação e armazenamento/integridade |
| 12 | Nenhum ADR contradiz um diagrama, a tabela de trade-offs ou outro ADR (se um ADR substituiu outro, o antigo diz "substituído por") |
| 13 | As perguntas do `perguntas_arquitetura.md` são respondidas por algum ADR ou diagrama |
| 14 | O conjunto conta a história da arquitetura para quem chega depois: lido em ordem, faz sentido |
