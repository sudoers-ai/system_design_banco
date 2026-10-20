# Revisão cruzada do Lab 2 — arquitetura e decisões

> Fica em `entregas/<equipe-revisada>/lab2/revisao_cruzada.md`. A equipe
> **revisora** preenche as colunas "Sim / parcial / não" e "Observação"; a
> equipe **revisada** responde na última coluna. 25 minutos: 7 de
> apresentação, 10 de checklist e conversa, 8 para a equipe revisada
> ajustar.
>
> Aceite soluções diferentes da sua. A pergunta não é "faria igual?", e
> sim "as decisões são coerentes com os requisitos?".

**Equipe revisada:** (preencha) · **Equipe revisora:** (preencha)

## Diagramas C4

| # | Pergunta | Sim / parcial / não | Observação da revisora | Resposta da equipe revisada |
|---|---|---|---|---|
| 1 | Cada diagrama tem título, escopo e legenda? | (preencha) | (preencha) | (preencha) |
| 2 | O contexto mostra todas as pessoas e sistemas externos do caso? | (preencha) | (preencha) | (preencha) |
| 3 | Todo container tem nome, tecnologia, responsabilidade e **interface** (o que oferece aos outros)? E os armazenamentos dizem o que guardam? | (preencha) | (preencha) | (preencha) |
| 4 | Toda relação tem verbo, o que passa e protocolo (HTTPS, SQL/TLS...)? | (preencha) | (preencha) | (preencha) |
| 5 | O diagrama de componentes detalha **um** container do diagrama de containers, com os mesmos nomes? | (preencha) | (preencha) | (preencha) |
| 6 | Os níveis são coerentes (nada aparece num nível e some no outro sem explicação)? | (preencha) | (preencha) | (preencha) |

## Domínio × arquitetura

| # | Pergunta | Sim / parcial / não | Observação da revisora | Resposta da equipe revisada |
|---|---|---|---|---|
| 7 | Os contextos do Lab 1 aparecem nos containers? Se mudaram, há explicação? | (preencha) | (preencha) | (preencha) |
| 8 | Os termos dos diagramas são os do glossário? | (preencha) | (preencha) | (preencha) |
| 9 | Cada conjunto de dados tem **um** dono? | (preencha) | (preencha) | (preencha) |

## Comportamento e decisões

| # | Pergunta | Sim / parcial / não | Observação da revisora | Resposta da equipe revisada |
|---|---|---|---|---|
| 10 | As sete perguntas do `perguntas_arquitetura.md` têm resposta apontando para os artefatos? | (preencha) | (preencha) | (preencha) |
| 11 | A sequência principal mostra **onde** débito e crédito são confirmados? | (preencha) | (preencha) | (preencha) |
| 12 | O cenário de falha termina num estado coerente (sem débito duplicado, sem aviso perdido)? | (preencha) | (preencha) | (preencha) |
| 13 | As metas da ficha (latência, disponibilidade, volume) aparecem nas decisões? | (preencha) | (preencha) | (preencha) |
| 14 | Toda alternativa da tabela de trade-offs tem custo e risco, inclusive a escolhida? | (preencha) | (preencha) | (preencha) |
| 15 | Há pelo menos três ADRs, cada um com alternativas, decisão e consequências? | (preencha) | (preencha) | (preencha) |
| 16 | Os ADRs, os diagramas e a tabela de trade-offs dizem a **mesma coisa**? | (preencha) | (preencha) | (preencha) |

**A decisão mais bem justificada:** (preencha)

**A decisão mais frágil e a pergunta que a banca faria sobre ela:** (preencha)
