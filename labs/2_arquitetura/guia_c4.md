# 🗺️ Guia rápido de C4

> ⬅️ [Lab 2](./README.md) · para consultar durante as seções 2.2 a 2.4

O **C4** (de Simon Brown, [c4model.com](https://c4model.com)) descreve uma
arquitetura em níveis de zoom, como um mapa: primeiro o país, depois a
cidade, depois o bairro. Cada nível responde a uma pergunta diferente e
serve a um público diferente.

## Os três níveis que usamos

| Nível | Pergunta | Mostra | **Não** mostra | Público |
|---|---|---|---|---|
| **1. Contexto** | Quem usa o sistema e com quem ele conversa? | o sistema como **uma caixa**, as pessoas e os sistemas externos | tecnologia, apps, bancos, filas | todo mundo, inclusive o negócio |
| **2. Containers** | Que aplicações e armazenamentos compõem o sistema, e como conversam? | apps, APIs, processos, bancos, filas; protocolos; donos dos dados | classes, código, servidores | time técnico, operação, segurança |
| **3. Componentes** | Como **um** container se organiza por dentro? | os blocos de responsabilidade de um container e como se chamam | classes e métodos (isso seria o nível 4, código, que não usamos) | quem desenvolve aquele container |

## Container não é container Docker

No C4, **container** é qualquer coisa que **precisa estar rodando** para o
sistema funcionar e que guarda dados ou executa código:

| É container no C4 | Exemplos neste caso |
|---|---|
| aplicação no celular ou no navegador | o App Sudoers |
| aplicação no servidor (API, serviço web) | uma API que recebe as transferências |
| processo em segundo plano | quem envia os avisos pendentes |
| banco de dados | o PostgreSQL do B5 |
| fila ou tópico de mensagens | se a equipe decidir usar |
| repositório de arquivos | (se houver) |

O nome é coincidência histórica. Um container do C4 pode rodar num
container Docker, numa máquina virtual, num serviço gerenciado de nuvem ou
no celular do cliente: **isso não muda o diagrama**. Neste bloco, ninguém
precisa de Docker.

## O que cada elemento precisa ter

| Elemento | Obrigatório | Exemplo |
|---|---|---|
| Pessoa | nome, `[Pessoa]`, o que faz | **Cliente** [Pessoa] — titular de conta; transfere e consulta |
| Sistema | nome, tipo, o que faz | **Login Sudoers** [Sistema de software externo] — autentica o cliente |
| Container | nome, `[Container: tecnologia]`, responsabilidade, **interface** (o que oferece aos outros) | **API de transferências** [Container: API REST] — decide a transferência; interface: `POST /transferencias`, `GET /solicitacoes/{chave}` |
| Armazenamento | nome, `[Container: tecnologia]`, o que guarda, **quem é o dono** | **Banco de dados financeiro** [Container: PostgreSQL 17] — contas, transferências e lançamentos |
| Componente | nome, `[Componente: tecnologia]`, responsabilidade | **Controlador de transferências** [Componente: controlador HTTP] — recebe o pedido e responde |
| Relação (seta) | verbo + o quê + `[protocolo]`, na direção de quem pede | "Solicita transferência [HTTPS/JSON]" |

## Interfaces

A **interface** de um container é o que ele oferece aos outros: é por ela
que as setas entram. Diga, no próprio container ou numa nota ao lado:

| Tipo de interface | Exemplo |
|---|---|
| operações de uma API | "solicitar transferência", "consultar situação pela chave", "consultar extrato" |
| mensagens ou eventos publicados | "Transferência efetivada", com o que vai dentro (chave, contas, valor) |
| funções ou visões de um banco | `banco.transferir(...)`, `vw_atendimento_transferencias` (B5) |
| tela, para pessoas | o app, o portal do atendimento |

Se duas setas chegam ao mesmo container pedindo coisas diferentes, são duas
operações da interface dele.

## Protocolos que costumam aparecer

| Protocolo | Quando |
|---|---|
| HTTPS/JSON | app ↔ servidor, servidor ↔ servidor, servidor ↔ provedor externo |
| SQL sobre TLS | aplicação ↔ PostgreSQL (o B5 usou `sslmode=verify-full`) |
| mensagens (fila, tópico) | comunicação assíncrona; diga o que vai na mensagem |
| leitura de réplica | quando a consulta lê uma cópia do banco, e não o original |

## Erros comuns

| Erro | Correção |
|---|---|
| Seta sem rótulo | Toda seta diz o quê e como: "Envia aviso [HTTPS]" |
| Caixa sem tipo ou tecnologia | `[Container: API REST]`, `[Container: PostgreSQL 17]` |
| Níveis misturados (fila no diagrama de contexto, classe no de componentes) | Cada nível tem o seu zoom |
| Nomes diferentes para a mesma coisa em diagramas diferentes | Use os nomes do glossário, iguais em todos os níveis |
| Banco de dados "de todo mundo" | Todo armazenamento tem **um** dono; os outros pedem a ele |
| Diagrama sem título, legenda ou escopo | O template já traz os três: não apague |
| Infraestrutura no lugar de responsabilidade ("servidor 1", "cluster") | Isso é diagrama de implantação, não de containers |

## Para ir além (opcional)

* O site oficial, com exemplos: https://c4model.com
* O C4 também tem diagramas complementares (implantação, dinâmico). Neste
  bloco, a **descrição de sequência** (`sequencias.md`) faz o papel do
  diagrama dinâmico.
* Ferramentas que desenham C4 a partir de texto (como o Structurizr) são
  alternativas; o draw.io é a ferramenta da turma porque abre sem conta e
  sem instalação.
