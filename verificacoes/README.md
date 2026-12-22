# 🔎 Verificações

> ⬅️ [README principal](../README.md)

Quem faz sozinho usa também `make conferir e=N` (o passo a passo, em
`verificacoes/trilha.py`) e `make conferir c=j1` (os chamados, em
`verificacoes/motor_cenarios.py`). As duas conferem o que dá para conferir
sem opinião: se a peça pedida está lá, ou se o defeito do chamado sumiu.

Conferências automáticas simples, só com a biblioteca padrão do Python 3
(sem rede, sem Docker, sem instalar nada).

> ⚠️ **Nenhuma destas verificações avalia arquitetura.** Elas conferem se
> os arquivos existem, estão organizados e abrem. Um diagrama que passa
> em todas pode ter fronteiras mal escolhidas e decisões sem justificativa.
> A qualidade do domínio, dos diagramas e das decisões é avaliada pelo
> **instrutor**, com a [rubrica](../banca/rubrica.md).

## Para as equipes

| Comando | O que confere |
|---|---|
| `make conferir nome=<equipe> lab=1` | arquivos do Lab 1, campos `(preencha)` restantes, quadro de Event Storming (`.drawio` editado **ou** exportação do Miro), ADR-001 |
| `make conferir nome=<equipe> lab=2` | arquivos do Lab 2, os três C4 abrem no draw.io e têm exportação ao lado, pelo menos três ADRs com as seções obrigatórias |
| `make conferir nome=<equipe> lab=banca` | tudo acima, mais o roteiro da apresentação |

Sem `make`: `python3 verificacoes/conferir_entrega.py entregas/<equipe> --lab 1`.

Os sinais:

* ✅ ok;
* ⚠️ lembrete: campos `(preencha)`, exportação faltando ou mais antiga que o diagrama, ADR sem alguma seção. **Não reprova**;
* ❌ falta um arquivo obrigatório, um diagrama não abre ou há menos ADRs que o mínimo. O comando termina com erro.

## Para quem mantém o repositório

| Comando | O que confere |
|---|---|
| `make checar` | **links e caminhos**: todo link relativo, toda âncora, todo caminho citado entre crases e todo `make` citado existem. **Templates**: o manifesto (`comum.py`) bate com a pasta `templates/`, todo template é citado por um roteiro e tem campos para preencher. **Diagramas**: todo `.drawio` abre e tem exportação ao lado. **Tempos**: as tabelas de tempo dos roteiros somam o total, batem com o ⏱️ de cada seção e com a distribuição do plano de aula; a banca tem 5 × (12 + 13) min; os cronogramas do instrutor vão de 0 a 180 min sem buracos |
| `make testar-conferencias` | monta, numa pasta temporária, trabalhos feitos para enganar `make conferir` (o texto do modelo como resposta, linhas de tabela fora do formato, laço sem fim, envios acima do contrato) e confere que nenhum passa |
| `python3 verificacoes/autoteste.py` | numa cópia temporária do repositório: roda os blocos `<!-- rodar: shell -->` dos roteiros na ordem (como um aluno), confere que uma equipe recém-criada tem só avisos (⚠️), preenche a equipe de teste e confere que ela passa sem nenhum aviso |

## Arquivos

| Arquivo | Papel |
|---|---|
| `comum.py` | o manifesto dos templates (o que cada um vira na pasta da equipe) e a leitura de `.drawio` (aberto ou comprimido) |
| `conferir_entrega.py` | a conferência da pasta de uma equipe |
| `checar_repositorio.py` | as conferências do repositório |
| `autoteste.py` | o teste de ponta a ponta das duas anteriores e dos roteiros |
