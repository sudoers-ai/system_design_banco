# Requisitos e premissas — Banco Sudoers

> **Entrega do Lab 2** (`entregas/<equipe>/lab2/requisitos.md`). Parte da
> [ficha de requisitos](../caso/ficha_requisitos.md). Troque cada
> `(preencha)`. Requisito bom é **mensurável**: tem número, unidade e onde
> se mede.

**Equipe:** (preencha)

## 1. Requisitos funcionais que a arquitetura precisa atender

Confirme os da ficha (RF1 a RF9) e acrescente os que a equipe descobriu no
Lab 1.

| # | Requisito | Origem (ficha, cartão, dúvida do Lab 1) |
|---|---|---|
| RF1 a RF9 | os da ficha, sem mudança / com as mudanças abaixo | ficha |
| (preencha) | (preencha) | (preencha) |

## 2. Metas de qualidade que mais pesam nas decisões

Escolha **as cinco** metas da ficha que mais influenciam a sua arquitetura.

| # | Atributo | Meta (número + unidade + onde se mede) | Por que pesa na nossa arquitetura |
|---|---|---|---|
| 1 | Latência | RNF-L1: p95 da transferência ≤ 800 ms, na entrada do sistema | *(exemplo)* é a operação com mais passos; cada salto entre componentes consome parte desse tempo |
| 2 | (preencha) | (preencha) | (preencha) |
| 3 | (preencha) | (preencha) | (preencha) |
| 4 | (preencha) | (preencha) | (preencha) |
| 5 | (preencha) | (preencha) | (preencha) |

## 3. Contas da equipe

Números derivados da ficha que a equipe usou para decidir (ex.: avisos por
segundo contra o limite do provedor, tempo de indisponibilidade por mês).

| Pergunta | Conta | Resultado | O que isso decide |
|---|---|---|---|
| (preencha) | (preencha) | (preencha) | (preencha) |
| (preencha) | (preencha) | (preencha) | (preencha) |

## 4. Premissas

O que a equipe **assume** como verdade sem poder provar. Inclua as
premissas da ficha (PR1 a PR4) que a equipe manteve ou mudou.

| # | Premissa | Mantida, mudada ou nova? | Se estiver errada, o que acontece |
|---|---|---|---|
| (preencha) | (preencha) | (preencha) | (preencha) |
| (preencha) | (preencha) | (preencha) | (preencha) |

## 5. Restrições

O que a equipe **não** pode mudar (RS1 a RS5 da ficha e outras que a
equipe identificou).

| # | Restrição | Como ela aparece na arquitetura |
|---|---|---|
| RS1 | dados financeiros no PostgreSQL do B5 | (preencha) |
| RS3 | provedor externo: 500 avisos/s, 99,5%, sem eliminar repetição | (preencha) |
| (preencha) | (preencha) | (preencha) |
