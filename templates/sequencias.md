# Sequências: fluxo principal e falhas — Banco Sudoers

> **Entrega do Lab 2** (`entregas/<equipe>/lab2/sequencias.md`). Troque
> cada `(preencha)`. Use **os mesmos nomes** dos containers do seu C4: se
> o diagrama diz "API de Transferências", a sequência também diz.
>
> Cada passo é uma mensagem entre dois participantes. Diga o protocolo e o
> que pode falhar ali. O diagrama em Mermaid é opcional (o GitHub o
> desenha sozinho); a tabela é obrigatória.

**Equipe:** (preencha)

## 1. Fluxo principal — transferência confirmada

Do toque em "Confirmar" até os dois avisos aceitos pelo provedor.

| Passo | De | Para | Mensagem / ação | Protocolo | Dados principais | O que pode falhar aqui |
|---|---|---|---|---|---|---|
| 1 | App Sudoers | (preencha) | solicitar transferência | HTTPS | token, chave da solicitação, destino, valor | *(exemplo)* a resposta se perde na volta (cartão 4) |
| 2 | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
| 3 | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
| 4 | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
| 5 | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
| 6 | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |

**Onde o débito e o crédito são confirmados (o passo exato):** (preencha)

**Em que passo o cliente recebe a resposta, e o que ainda acontece depois dela:** (preencha)

<details>
<summary>Opcional: o mesmo fluxo em Mermaid</summary>

```mermaid
sequenceDiagram
    actor C as Cliente
    participant App as App Sudoers
    participant X as (preencha)
    C->>App: Confirmar transferência
    App->>X: solicitar transferência (HTTPS, chave da solicitação)
    Note over X: (preencha)
```

</details>

## 2. Cenário de falha — (preencha: timeout depois da confirmação / aviso indisponível / outro)

**Situação inicial:** (preencha)

| Passo | De | Para | Mensagem / ação | O que dá errado | Como o sistema reage |
|---|---|---|---|---|---|
| 1 | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
| 2 | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
| 3 | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
| 4 | (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |

**Estado final:** quantas transferências, quantos débitos, quantos avisos,
o que o cliente vê. (preencha)

**Qual invariante do B5 poderia quebrar aqui, e o que impede?** (preencha)

## 3. Outro cenário de falha (opcional, recomendado)

(preencha, no mesmo formato da seção 2)
