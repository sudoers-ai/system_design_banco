# 🧰 Ferramentas e preparação da máquina

> ⬅️ [README principal](../README.md)

O B6 não precisa de Docker, banco de dados nem assinatura paga. Você
precisa de:

| Ferramenta | Para quê | Obrigatório? |
|---|---|---|
| **Navegador** | draw.io e quadro colaborativo | sim |
| **draw.io** (web ou aplicativo) | C4, mapa de contextos e, se não houver Miro, o Event Storming | sim |
| **Miro** ou o quadro homologado pela empresa | Event Storming em equipe | não: o draw.io substitui |
| **Git** | baixar o repositório e entregar | sim |
| **Python 3** e **make** | criar a pasta da equipe e conferir a entrega | recomendado (há o comando sem `make`) |
| **Editor de Markdown** (VS Code ou outro) | glossário, requisitos, trade-offs, ADRs | sim (qualquer editor de texto serve) |

> **Fez a preparação do B5?** Então já tem Git, `make` e Python 3 (o
> Ubuntu já vem com ele). Pule para [draw.io](#drawio).

---

## Preparando a máquina

### 🪟 Windows (10 ou 11)

Recomendado: o mesmo **Ubuntu no WSL** do B5. Se ainda não tem, siga o
passo 1 do [guia de Windows do B5](https://github.com/sudoers-ai/database_engineer_banco/blob/main/docs/windows.md#passo-1--instalar-o-wsl2-com-ubuntu)
(o B6 **não** precisa do passo 2, do Docker). Depois, no terminal do
Ubuntu. Digite uma linha de cada vez:

```bash
sudo apt update && sudo apt install -y make git python3
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/system_design_banco.git
cd system_design_banco
make verificar
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

> Sem WSL? Funciona também com o **Git for Windows** (Git Bash) e o
> **Python** do python.org ou da Microsoft Store, sem `make`: veja
> [sem make](#sem-make).

O draw.io e o Miro rodam no navegador do Windows, normalmente. Para abrir
os arquivos do repositório no Windows, rode `explorer.exe .` no terminal
do Ubuntu, dentro da pasta.

### 🐧 Ubuntu (22.04 ou 24.04)

Digite uma linha de cada vez:

```bash
sudo apt update && sudo apt install -y make git python3
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/system_design_banco.git
cd system_design_banco
make verificar
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

### 🍎 macOS (12 ou mais novo)

O Git, o `make` e o Python 3 vêm com as ferramentas de linha de comando da
Apple. No Terminal, uma linha de cada vez:

```bash
xcode-select --install     # se ainda não tiver; abre uma janela de instalação
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/system_design_banco.git
cd system_design_banco
make verificar
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

### O que o `make verificar` mostra

```
Conferindo o ambiente

  ✅ Python 3.10.12
  ✅ git 2.34.1
  ✅ pasta de templates completa
  ✅ entregas/ pronta para receber a pasta da equipe

Tudo certo. Abra o draw.io no navegador: https://app.diagrams.net
```

---

## draw.io

Três formas, todas gratuitas e **sem conta**. Escolha a que a sua máquina
permite:

| Forma | Como | Observação |
|---|---|---|
| **No navegador** | https://app.diagrams.net | nada a instalar; precisa do site liberado na rede |
| **Aplicativo** | https://www.drawio.com (download do *draw.io Desktop*) | num computador da empresa, peça à TI; funciona sem internet |
| **No VS Code** | extensão *Draw.io Integration* (Henning Dieterichs) | abre o `.drawio` dentro do editor |

### Abrir e salvar sem conta

1. Em https://app.diagrams.net, se perguntar onde salvar, escolha
   **Dispositivo** (ou *Device*). Não escolha Google Drive nem OneDrive:
   não é preciso conta nem integração.
2. **Arquivo → Abrir do dispositivo** e escolha, por exemplo,
   `entregas/<equipe>/lab2/c4_contexto.drawio`.
3. Para salvar: **Arquivo → Salvar** (`Ctrl+S`). No navegador, o arquivo é
   baixado de novo: **salve por cima do mesmo arquivo**, na mesma pasta.
   Se o navegador salvar sozinho em **Downloads** (o Firefox costuma
   fazer isso), mova o arquivo para a pasta da equipe. No WSL, por exemplo:
   `mv /mnt/c/Users/<seu-usuário>/Downloads/c4_contexto.png entregas/<equipe>/lab2/`.
   Sem mover, o `make conferir` acusa "sem exportação".

> No Windows com WSL, a pasta do repositório aparece no seletor de arquivos
> em **Linux → Ubuntu → home → seu usuário → jornada → system_design_banco**, ou
> digite `\\wsl$\Ubuntu\home\` na barra de endereço.

> **Edição simultânea.** O draw.io sem conta não edita a várias mãos ao
> mesmo tempo. Na aula, uma pessoa desenha compartilhando a tela e as
> outras preenchem os arquivos Markdown. Se a empresa liberar o OneDrive ou
> o SharePoint no draw.io, a edição simultânea funciona por lá, mas **não é
> necessária**.

### Exportar

Os diagramas são entregues em dois formatos: o **`.drawio`** (editável) e
uma **exportação** para quem só quer ver.

1. **Arquivo → Exportar como → PNG...**
2. Deixe **Zoom 100%** e **Borda 10**; marque **Fundo branco** se houver a opção.
3. Salve com o **mesmo nome** do diagrama, na mesma pasta:
   `c4_contexto.drawio` → `c4_contexto.png`.

SVG e PDF também valem. Exporte **de novo** sempre que mudar o diagrama.

---

## O quadro de Event Storming

### No Miro (ou no quadro homologado)

1. Uma pessoa da equipe cria o quadro e convida as outras com **permissão
   de edição** (o instrutor diz qual espaço usar).
2. Recrie a legenda do [Lab 1](../labs/1_dominio/README.md#11-o-caso-os-atores-e-os-objetivos)
   com notas adesivas das cores: laranja (evento), azul (comando), amarelo
   (ator), lilás (regra), verde (resultado), rosa (sistema externo),
   vermelho (dúvida).
3. Desenhe uma seta grande de "tempo" e três áreas: fluxo principal,
   exceções (os cinco cartões) e dúvidas. O [`event_storming.png`](../templates/diagramas/event_storming.png)
   mostra o leiaute.
4. No fim, **exporte** o quadro (imagem ou PDF) para
   `entregas/<equipe>/lab1/event_storming.png` e ponha o link no
   `README.md` da equipe.

> Nenhum exercício depende de recurso pago do Miro. Se o plano disponível
> limitar o número de quadros, use um quadro por equipe, ou o draw.io.

### No draw.io (alternativa sem Miro)

Abra `entregas/<equipe>/lab1/event_storming.drawio`. A legenda já está lá:
selecione uma nota, `Ctrl+D` (no Mac, `Cmd+D`) para duplicar, arraste para o lugar e
digite. Para desenhar o contorno de um contexto (seção 1.5), use um
retângulo sem preenchimento.

---

## Git

As entregas vão para o repositório de treinamento no Git corporativo,
cada equipe no seu branch. O passo a passo está em
[como entregar](../entregas/README.md#como-entregar-pelo-git).

## Sem make

Todo comando `make` chama um script Python. Sem `make` (Git Bash, ou
Windows sem WSL), rode o equivalente direto (no Windows, `python` em vez
de `python3`):

| Com make | Sem make |
|---|---|
| `make verificar` | `python3 scripts/verificar.py` |
| `make equipe nome=equipe-1` | `python3 scripts/nova_equipe.py equipe-1` |
| `make conferir nome=equipe-1 lab=1` | `python3 verificacoes/conferir_entrega.py entregas/equipe-1 --lab 1` |
| `make subir` | `python3 scripts/nova_equipe.py meu` |
| `make conferir e=1` | `python3 verificacoes/trilha.py conferir 1` |
| `make status` | `python3 verificacoes/trilha.py status` |
| `make cenario c=j1` | `python3 verificacoes/motor_cenarios.py abrir j1` |
| `make dica c=j1` | `python3 verificacoes/motor_cenarios.py dica j1` |
| `make conferir c=j1` | `python3 verificacoes/motor_cenarios.py conferir j1` |
| `make cenarios` | `python3 verificacoes/motor_cenarios.py listar` |
| `make checar` | `python3 verificacoes/checar_repositorio.py` |

## Computador e rede da empresa

| Problema | Saída |
|---|---|
| `app.diagrams.net` bloqueado | peça à TI o draw.io Desktop, ou use a extensão do VS Code |
| Miro bloqueado ou sem licença | o quadro homologado pela empresa, ou o `event_storming.drawio` |
| Sem permissão para instalar nada | o draw.io no navegador e o Git Bash bastam; peça à TI o Python, se faltar |
| O `git clone` falha por proxy | configure o proxy do git: `git config --global http.proxy http://proxy.empresa:porta` (o endereço vem da TI) |

Para a lista completa do que pedir à TI (WSL, proxy, certificado da
empresa), veja o guia de
[computador e rede da empresa do B5](https://github.com/sudoers-ai/database_engineer_banco/blob/main/docs/ambiente_corporativo.md#o-que-pedir-à-ti):
o B6 precisa só da parte de WSL, Git e sites liberados (draw.io e o quadro
colaborativo).
