# 1️⃣ O quadro da transferência

> ⬅️ Anterior: [Começar](../00_comecar/README.md) · [README principal](../../README.md) · Etapa 1 (conta)

| | |
|---|---|
| **Você entrega** | `lab1/event_storming.drawio` (+ exportação) e `lab1/questoes_decisoes.md` |
| **A prova** | `make conferir e=1` |
| **Conta na Jornada?** | **conta** |
| **Tempo** | 2 horas |

## 🎯 Por que esta etapa existe

Antes de escolher tecnologia, entenda o negócio: o que acontece numa transferência, quem provoca,
que regra decide e o que pode dar errado.

## ▶️ Passo a passo

Siga o [Lab 1, seções 1.1 a 1.4](../../labs/1_dominio/README.md#11-o-caso-os-atores-e-os-objetivos), no seu quadro
(`entregas/meu/lab1/event_storming.drawio`):

1. Só eventos (laranja), em ordem, com nomes de negócio. Passe pelas [orientações para nomear](../../labs/1_dominio/nomeando_eventos.md).
2. Depois, comandos, atores, regras (cite o número: R4, R7, R8, R9...), resultados e sistemas externos.
3. Os [cinco cartões de situação](../../labs/1_dominio/cartoes_situacoes.md), abaixo do fluxo principal.
4. Leve pelo menos 3 dúvidas para a seção 1 do `questoes_decisoes.md`, com quem responderia cada uma.
5. Exporte o quadro como `event_storming.png` (ou `.pdf`), na mesma pasta ([como exportar](../../docs/ferramentas.md#exportar)).

Para criar uma nota, duplique uma da legenda (`Ctrl+D`; no Mac, `Cmd+D`), arraste e troque o texto.

## ✍️ Sua vez

Releia o quadro da esquerda para a direita, em voz alta, como uma história. Onde você tropeçar, há um
evento faltando ou um nome ruim. Corrija.

## ✔️ Confira

```bash
make conferir e=1
```

A conferência vê se o que a etapa pede está lá. Ela não diz se a sua decisão é a melhor: há mais de uma resposta certa.

## 📺 Para assistir (opcional)

* [Capítulo 02 - As Rotas do Comércio e os Protocolos da Conexão](https://www.youtube.com/watch?v=GS_rhAobD1E)

---

# ➡️ [Próxima: A linguagem do negócio](../02_glossario/README.md)
