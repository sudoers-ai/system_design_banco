# 6️⃣ C4 de containers e os donos dos dados

> ⬅️ Anterior: [C4 de contexto](../05_c4_contexto/README.md) · [README principal](../../README.md) · Etapa 6 (conta)

| | |
|---|---|
| **Você entrega** | `lab2/c4_containers.drawio` (+ exportação) e a tabela de donos em `lab2/perguntas_arquitetura.md` |
| **A prova** | `make conferir e=6` |
| **Conta na Jornada?** | **conta** |
| **Tempo** | 1 hora |

## 🎯 Por que esta etapa existe

Aqui o produto se abre: o que precisa estar rodando, quem conversa com quem e quem é dono de cada dado.

## ▶️ Passo a passo

Siga o [Lab 2, seção 2.3](../../labs/2_arquitetura/README.md#23-c4-de-containers): todo container com tecnologia, responsabilidade
e interface; toda seta com o quê e protocolo. Apague as caixas tracejadas que não usar. Depois preencha
a tabela "Responsabilidade pelos dados" e exporte como `c4_containers.png`.

No C4, **container não é container Docker**: é uma aplicação ou um armazenamento.

## ✍️ Sua vez

Apague um container de cada vez, na cabeça: o que para de funcionar? Se nada parar, ele está sobrando.

## ✔️ Confira

```bash
make conferir e=6
```

A conferência vê se o que a etapa pede está lá. Ela não diz se a sua decisão é a melhor: há mais de uma resposta certa.

## 📺 Para assistir (opcional)

* [DBRE com PostgreSQL | Aula 02 – Banco ou aplicação: quem leva a culpa e o papel do DBRE](https://www.youtube.com/watch?v=1NKde0WwIb8)
* [NoSQL na Prática | Aula 18 – Replicação e sharding: como escalar leitura e escrita (base do MongoDB)](https://www.youtube.com/watch?v=jRneTpNoCb0)

---

# ➡️ [Próxima: C4 de componentes](../07_c4_componentes/README.md)
