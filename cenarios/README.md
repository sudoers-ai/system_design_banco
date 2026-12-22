# Chamados do dia a dia

Problemas de quem desenha e cuida do sistema de transferências, no formato de um
pedido que chega para você. Cada chamado cria um arquivo na pasta `chamados/`
(fora do git); você conserta e pede para conferir.

```bash
make cenarios          # a lista: o que está aberto, resolvido e as dicas vistas
make cenario c=j1      # abre o chamado
make dica c=j1         # a próxima dica (são 3)
make conferir c=j1     # resolveu?
make cenario c=0       # desfaz os chamados abertos (os seus arquivos ficam)
```

Só precisa de Python 3 e de um editor; os chamados com diagrama usam o
[draw.io](https://app.diagrams.net). O relógio e os tokens de conhecimento são do
app da Jornada.

## 🟢 Júnior

| | O chamado | Quem pediu |
|---|---|---|
| `j1` | [O diagrama de containers voltou da revisão](j1/chamado.md) | Mariana, da Plataforma de Dados |
| `j2` | [A conta de capacidade não fecha](j2/chamado.md) | Eduardo, da Diretoria Comercial |
| `j3` | [O quadro da reunião saiu todo trocado](j3/chamado.md) | Bruno, do time de Produto |

## 🟡 Pleno

| | O chamado | Quem pediu |
|---|---|---|
| `p1` | [Cliente debitado duas vezes](p1/chamado.md) | Rafaela, da Controladoria |
| `p2` | [O app diz «verificando» e o atendimento não sabe responder](p2/chamado.md) | Carla, do Atendimento |
| `p3` | [Avisos: o provedor caiu](p3/chamado.md) | Diego, da Engenharia de Dados |

## 🔴 Sênior

| | O chamado | Quem pediu |
|---|---|---|
| `s1` | [Consultas: o saldo que volta no tempo](s1/chamado.md) | Mariana, da Plataforma de Dados |
| `s2` | [Nenhuma transferência confirmada pode se perder](s2/chamado.md) | Teresa, diretora de Operações |
| `s3` | [A transferência não pode cair junto com o resto](s3/chamado.md) | Bruno, do time de Produto |

← [Voltar ao início](../README.md)
