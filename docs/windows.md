# 🪟 Windows: use o WSL2

No Windows, o curso roda no **Ubuntu dentro do WSL2**. No PowerShell ou no
Prompt de Comando os comandos `make` não funcionam.

## Instalar (uma vez)

1. Abra o **PowerShell como administrador** e rode `wsl --install`.
2. Reinicie o computador.
3. Abra o **Ubuntu** pelo menu Iniciar e crie o usuário e a senha.
4. No terminal do Ubuntu:

```bash
sudo apt update && sudo apt install -y git python3 make
```

## Baixar o repositório

Clone **dentro do Ubuntu** (na pasta `~/jornada`), e não em `/mnt/c`. Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/system_design_banco.git
cd system_design_banco
make verificar
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

## Abrir os diagramas

O [draw.io](https://app.diagrams.net) roda no navegador do Windows. Para ele
enxergar os arquivos do Ubuntu, abra a pasta no Explorador de Arquivos:

```bash
explorer.exe .
```

No draw.io, escolha **Dispositivo > Abrir do dispositivo** e salve no mesmo lugar.

Computador da empresa, sem permissão para instalar: veja
[Ferramentas](./ferramentas.md).

← [Voltar ao início](../README.md)
