# Mapa de contextos — Banco Sudoers

> **Entrega do Lab 1** (`entregas/<equipe>/lab1/mapa_contextos.md`), revisado
> no Lab 2. Troque cada `(preencha)`. O desenho é opcional:
> `mapa_contextos.drawio`, na mesma pasta.
>
> **Não existe mapa certo; existe mapa justificado.** Não crie um contexto
> por tabela do B5, e não pense ainda em quantas aplicações haverá: isso é
> decisão do Lab 2.

**Equipe:** (preencha)

## 1. Os contextos

Copie o bloco abaixo para cada contexto (de 3 a 6 costuma bastar).

### Contexto: (preencha o nome)

| | |
|---|---|
| **Responsabilidade** (uma frase) | (preencha) |
| **Tipo de subdomínio** | núcleo / suporte / genérico: (preencha) e por quê |
| **Termos próprios** (do glossário) | (preencha) |
| **Dados que guarda** (e de quem é a palavra final sobre eles) | (preencha) |
| **Regras que garante** (R1 a R15) | (preencha) |
| **Eventos que publica** | (preencha) |
| **Eventos ou informações que consome** | (preencha) |
| **Quem responde por ele** (papel ou área) | (preencha) |
| **Por que é separado dos vizinhos** | (preencha) |

### Contexto: (preencha o nome)

| | |
|---|---|
| **Responsabilidade** (uma frase) | (preencha) |
| **Tipo de subdomínio** | (preencha) |
| **Termos próprios** | (preencha) |
| **Dados que guarda** | (preencha) |
| **Regras que garante** | (preencha) |
| **Eventos que publica** | (preencha) |
| **Eventos ou informações que consome** | (preencha) |
| **Quem responde por ele** | (preencha) |
| **Por que é separado dos vizinhos** | (preencha) |

### Contexto: (preencha o nome)

| | |
|---|---|
| **Responsabilidade** (uma frase) | (preencha) |
| **Tipo de subdomínio** | (preencha) |
| **Termos próprios** | (preencha) |
| **Dados que guarda** | (preencha) |
| **Regras que garante** | (preencha) |
| **Eventos que publica** | (preencha) |
| **Eventos ou informações que consome** | (preencha) |
| **Quem responde por ele** | (preencha) |
| **Por que é separado dos vizinhos** | (preencha) |

## 2. As relações

Quem depende de quem. **Montante** (*upstream*) é quem fornece o modelo ou
a informação; **jusante** (*downstream*) é quem usa.

| De (jusante) | Para (montante) | O que passa entre eles | Tipo de relação | Por que esse tipo |
|---|---|---|---|---|
| (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
| (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |
| (preencha) | (preencha) | (preencha) | (preencha) | (preencha) |

**Tipos de relação** (os da Aula 1):

| Tipo | Quando usar |
|---|---|
| **Parceria** | os dois times combinam mudanças juntos; sucesso ou fracasso compartilhado |
| **Cliente-fornecedor** | o montante atende às necessidades do jusante, que tem voz no que é entregue |
| **Conformista** | o jusante aceita o modelo do montante como ele é, sem poder mudá-lo |
| **Camada anticorrupção** | o jusante traduz o modelo do montante para o seu, para não ser contaminado por ele |
| **Serviço aberto / linguagem publicada** | o montante oferece uma interface documentada e estável para vários consumidores |
| **Núcleo compartilhado** | os dois dividem uma parte do modelo; mudar exige acordo (use com cuidado) |
| **Caminhos separados** | não há integração: cada um resolve sozinho |

## 3. Fronteiras que a equipe discutiu e não adotou

| Alternativa | Por que não |
|---|---|
| (preencha: ex. "um contexto por tabela do B5") | (preencha) |
| (preencha) | (preencha) |
