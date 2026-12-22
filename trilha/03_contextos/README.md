# 3️⃣ Os contextos e o primeiro ADR

> ⬅️ Anterior: [A linguagem do negócio](../02_glossario/README.md) · [README principal](../../README.md) · Etapa 3 (conta)

| | |
|---|---|
| **Você entrega** | `lab1/mapa_contextos.md` e `adr/ADR-001-fronteiras-dos-contextos.md` |
| **A prova** | `make conferir e=3` |
| **Conta na Jornada?** | **conta** |
| **Tempo** | 1 hora |

## 🎯 Por que esta etapa existe

Que partes mudam juntas, falam a mesma língua e têm o mesmo dono? É aí que passam as fronteiras.

## ▶️ Passo a passo

1. Siga o [Lab 1, seção 1.5](../../labs/1_dominio/README.md#15-bounded-contexts-e-relações) e preencha o `mapa_contextos.md`:
   de 3 a 6 contextos, com as 9 linhas de cada um; pelo menos um **núcleo**; as relações com o tipo;
   uma fronteira que você pensou e não adotou. Apague os blocos que sobrarem.
2. No `ADR-001`, escreva o contexto, pelo menos 2 alternativas e a decisão (o resto, na etapa 9).

## ✍️ Sua vez

Faça a pergunta difícil a cada fronteira: "o que precisa ser verdade ao mesmo tempo dos dois lados?".
Se a resposta não for "nada", a fronteira está no lugar errado.

## ✔️ Confira

```bash
make conferir e=3
```

A conferência vê se o que a etapa pede está lá. Ela não diz se a sua decisão é a melhor: há mais de uma resposta certa.

---

# ➡️ [Próxima: Requisitos e contas](../04_requisitos/README.md)
