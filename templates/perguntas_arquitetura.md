# As perguntas que a arquitetura precisa responder — Banco Sudoers

> **Entrega do Lab 2** (`entregas/<equipe>/lab2/perguntas_arquitetura.md`).
> Responda cada pergunta **apontando para os artefatos** (o elemento do C4,
> o passo da sequência, o ADR). Se a resposta não está em nenhum
> artefato, falta alguma coisa nele. Troque cada `(preencha)`.

**Equipe:** (preencha)

| # | Pergunta | Resposta curta | Onde está nos artefatos |
|---|---|---|---|
| 1 | **Quem pode alterar o saldo?** | (preencha) | (preencha: ex. C4 containers, ADR-004) |
| 2 | **Onde débito e crédito são confirmados?** | (preencha) | (preencha) |
| 3 | **Como evitar processamento duplicado?** (pense além da transferência: e o aviso?) | (preencha) | (preencha) |
| 4 | **Como consultar o resultado após um timeout?** (confirmada, recusada ou não chegou) | (preencha) | (preencha) |
| 5 | **O que acontece se a notificação estiver indisponível?** | (preencha) | (preencha) |
| 6 | **O que muda se o volume crescer dez vezes?** (2.000 transferências/s, 40.000 consultas/s, 4.000 avisos/s contra o limite de 500/s do provedor) | (preencha) | (preencha) |
| 7 | **Quem é responsável por cada conjunto de dados?** (tabela abaixo) | (preencha) | (preencha) |

## Responsabilidade pelos dados

| Conjunto de dados | Container / contexto dono (quem escreve) | Quem lê | Como lê (direto, API, réplica, evento) | Observação |
|---|---|---|---|---|
| Contas e situação (ativa, bloqueada, encerrada) | (preencha) | (preencha) | (preencha) | o Cadastro abre e encerra; o analista bloqueia (RS4) |
| Transferências e chaves das solicitações | (preencha) | (preencha) | (preencha) | (preencha) |
| Lançamentos e saldo | (preencha) | (preencha) | (preencha) | (preencha) |
| Recusas (se forem registradas) | (preencha) | (preencha) | (preencha) | (preencha) |
| Avisos pendentes e enviados | (preencha) | (preencha) | (preencha) | (preencha) |
| Dados do cliente (nome, CPF, e-mail) | (preencha) | (preencha) | (preencha) | (preencha) |
| (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
