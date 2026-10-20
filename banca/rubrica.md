# 📏 Rubrica da banca

> ⬅️ [Banca](./README.md) · pública: as equipes a conhecem desde o Lab 1

Cada critério vai de **0 a 3**. Os critérios 1 a 6 são da **equipe**; o
critério 7 é **individual**, para cada integrante.

> Esta rubrica avalia **coerência e justificativa**, não a escolha de uma
> arquitetura específica. Monólito modular ou vários serviços, fila ou
> chamada direta, réplica ou cache: qualquer escolha pode tirar 3, se for
> coerente com os requisitos e bem defendida.

| # | Critério | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| 1 | **Clareza do domínio e das responsabilidades** | sem quadro ou sem contextos | eventos técnicos ou contextos iguais a tabelas | eventos de negócio, glossário útil, contextos com responsabilidade | e cada fronteira justificada (por que não junto com o vizinho), ambiguidades resolvidas, dúvidas com quem decide |
| 2 | **Requisitos mensuráveis** | sem requisitos | requisitos vagos ("rápido", "disponível") | metas com número e unidade, premissas e restrições escritas | e contas da equipe que **decidem** algo na arquitetura (ex.: avisos/s contra o limite do provedor) |
| 3 | **Coerência dos níveis C4** | faltam diagramas | níveis misturados, setas sem rótulo, elementos sem tipo | três níveis corretos, com responsabilidades, protocolos e donos dos dados | e os mesmos nomes em todos os níveis e no glossário; o componente detalhado é o certo para as perguntas difíceis |
| 4 | **Justificativa das decisões e alternativas** | sem trade-offs nem ADRs | decisões sem alternativas ("escolhemos X") | três decisões com alternativas, benefícios, custos e riscos; três ADRs | e as justificativas citam requisitos e números; condições de revisão realistas; o custo da escolhida está escrito |
| 5 | **Tratamento de falhas e integridade** | falhas ignoradas | falhas citadas sem comportamento definido | fluxo principal e um cenário de falha com estado final coerente; as sete perguntas respondidas | e o comportamento com timeout, reenvio e aviso indisponível é consistente; nenhuma invariante do B5 fica desprotegida |
| 6 | **Consistência entre domínio, diagramas e ADRs** | artefatos se contradizem em pontos centrais | várias contradições (decisão no ADR que não aparece no C4, termos diferentes) | poucas inconsistências menores | tudo conta a mesma história; mudanças da revisão cruzada aparecem nos artefatos |
| 7 | **Defesa individual** *(por pessoa)* | não respondeu | respondeu de forma vaga ou só repetiu o slide | respondeu certo sobre a arquitetura da equipe | e explicou o porquê, ligou aos requisitos e reconheceu limites e alternativas |

## Como somar (sugestão)

* **Nota da equipe:** soma dos critérios 1 a 6 (0 a 18).
* **Nota individual:** nota da equipe + 2 × critério 7 (0 a 24).
* **Sugestão de conclusão:** nenhum critério da equipe com 0 **e** critério
  7 ≥ 2 para a pessoa. O critério oficial de aprovação do bloco é o da
  Impacta; esta é só uma referência para o instrutor.

## O que **não** entra na nota

* a tecnologia escolhida (desde que justificada);
* a beleza dos diagramas (desde que legíveis);
* o resultado do `make conferir`: ele confere arquivos, não arquitetura.
