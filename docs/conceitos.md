# 📖 Conceitos do bloco

> ⬅️ [README principal](../README.md)

Os termos de **arquitetura** que o bloco usa, em português claro. Os
termos do **negócio** (cliente, conta, transferência...) ficam no glossário
que a sua equipe constrói no Lab 1.

| Termo | Em português claro | Aula |
|---|---|---|
| **ADR** | *Architecture Decision Record*: registro curto de **uma** decisão de arquitetura, com contexto, alternativas, decisão, consequências e quando revê-la | 5 |
| **Agregado** | Grupo de objetos do domínio que muda junto e protege as próprias regras numa única transação (ex.: o que precisa ser verdade junto numa transferência) | 1 |
| **Assíncrono** | Quem pede não espera a resposta para continuar (ex.: registrar um aviso para enviar depois) | 3 |
| **Atributo de qualidade** | Como o sistema deve se comportar, além do que ele faz: disponibilidade, latência, consistência, segurança, capacidade | 3 |
| **Bounded context** (contexto delimitado) | Fronteira dentro da qual um modelo e uma linguagem valem sem ambiguidade. Não é tabela nem, necessariamente, um serviço | 1 |
| **C4** | Forma de desenhar arquitetura em níveis de zoom: contexto, containers, componentes (e código) | 3, Lab 2 |
| **Cache** | Cópia de um dado perto de quem lê, para responder mais rápido; pode ficar desatualizada | 3 |
| **Camada anticorrupção** | Tradução entre o modelo de outro contexto e o seu, para não ser "contaminado" por ele | 1 |
| **Comando** | No Event Storming, a **intenção** de alguém ("Transferir"), que pode virar evento ou ser recusada | Lab 1 |
| **Componente** | No C4, um agrupamento de código com uma responsabilidade, dentro de um container | Lab 2 |
| **Consistência eventual** | Depois de uma mudança, as cópias do dado ficam iguais **em algum tempo**, não na hora | 3 |
| **Consistência forte** | Toda leitura depois de uma mudança já vê a mudança | 3 |
| **Container** (C4) | Aplicação ou armazenamento que precisa estar rodando: app, API, processo, banco, fila. **Não** é container Docker | Lab 2 |
| **Disponibilidade** | Fração do tempo em que o sistema atende. 99,9% ao mês = até 43,2 minutos fora | 3 |
| **DDD** | *Domain-Driven Design*: projetar o software a partir do domínio do negócio, com a linguagem de quem trabalha nele | 1 |
| **Event Storming** | Oficina em que o time mapeia um processo de negócio como uma linha do tempo de eventos, com notas coloridas | 1, Lab 1 |
| **Evento de domínio** | Algo que **aconteceu** no negócio e importa para alguém, nomeado no passado ("Conta bloqueada") | 1, Lab 1 |
| **Idempotência** | Repetir a mesma operação não muda o resultado além da primeira vez | 3 |
| **Latência** | Tempo entre o pedido e a resposta. Medida em percentis (p95, p99) | 3 |
| **Linguagem ubíqua** | O vocabulário comum de negócio e tecnologia dentro de um contexto, usado igual na conversa, nos diagramas e no código | 1 |
| **Mapa de contextos** | Desenho dos contextos e das relações entre eles (quem fornece, quem usa, de que tipo é a relação) | 1, Lab 1 |
| **Microsserviços** | Organização em várias aplicações pequenas, implantadas separadamente, cada uma com os próprios dados | 3 |
| **Monólito modular** | Uma única aplicação implantada, dividida por dentro em módulos com fronteiras claras | 3 |
| **Montante / jusante** | *Upstream* / *downstream*: quem fornece o modelo ou a informação / quem depende dele | 1 |
| **Outbox** | Padrão em que a mensagem a enviar é gravada **na mesma transação** da mudança, e enviada depois por outro processo | 3 |
| **p95, p99** | Percentis: "p95 = 800 ms" quer dizer que 95% dos pedidos respondem em até 800 ms | 3 |
| **Premissa** | Algo que a equipe assume como verdade sem poder provar | 3, Lab 2 |
| **Réplica de leitura** | Cópia do banco que recebe as mudanças do original e atende consultas; pode ficar alguns segundos atrás | 3 |
| **Restrição** | Algo que a equipe **não** pode mudar (tecnologia obrigatória, sistema existente, contrato) | 3, Lab 2 |
| **RPO / RTO** | Quanto dado se aceita perder / em quanto tempo o serviço volta, depois de um incidente (vistos no B5) | 3 |
| **Subdomínio** | Parte do negócio. **Núcleo**: o que diferencia o produto; **suporte**: necessário, mas não diferencia; **genérico**: igual em qualquer empresa (compre ou reuse) | 1 |
| **Síncrono** | Quem pede espera a resposta para continuar (ex.: uma chamada HTTPS) | 3 |
| **Timeout** | Tempo máximo de espera; depois dele, quem pediu desiste **sem saber** o que aconteceu do outro lado | 3 |
| **Trade-off** | Escolha em que ganhar num atributo custa em outro (ex.: mais disponibilidade com menos consistência) | 3 |
