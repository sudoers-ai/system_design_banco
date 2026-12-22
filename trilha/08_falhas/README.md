# 8️⃣ O fluxo, as falhas e as sete perguntas

> ⬅️ Anterior: [C4 de componentes](../07_c4_componentes/README.md) · [README principal](../../README.md) · Etapa 8 (conta)

| | |
|---|---|
| **Você entrega** | `lab2/sequencias.md` e `lab2/perguntas_arquitetura.md` |
| **A prova** | `make conferir e=8` |
| **Conta na Jornada?** | **conta** |
| **Tempo** | 1 hora |

## 🎯 Por que esta etapa existe

O desenho só vale se continuar certo quando algo falha.

## ▶️ Passo a passo

1. Siga o [Lab 2, seção 2.5](../../labs/2_arquitetura/README.md#25-fluxo-e-análise-de-falhas): o fluxo principal (pelo menos 6 passos, com os
   nomes dos seus containers) e um cenário de falha, com o estado final e a invariante.
2. Responda as sete perguntas em `perguntas_arquitetura.md`, apontando o artefato que responde cada uma.

## ✍️ Sua vez

Escolha o outro cenário de falha (o que você não fez) e conte para si mesmo o que o cliente vê.

## ✔️ Confira

```bash
make conferir e=8
```

A conferência vê se o que a etapa pede está lá. Ela não diz se a sua decisão é a melhor: há mais de uma resposta certa.

## 📺 Para assistir (opcional)

* [DBRE com PostgreSQL | Aula 23 – Durabilidade, WAL e streaming: ler o log para fazer CDC](https://www.youtube.com/watch?v=lddXcbE1zPs)
* [DBRE com PostgreSQL | Aula 51 – Réplica fora do ar e réplica síncrona: o que acontece com o primário](https://www.youtube.com/watch?v=wvbYRaL7_10)

---

# ➡️ [Próxima: Trade-offs e ADRs](../09_decisoes/README.md)
