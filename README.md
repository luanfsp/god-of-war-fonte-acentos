# God of War Fonte com Acentos

Projeto comunitário que adiciona suporte aos caracteres acentuados do português brasileiro à fonte **God Of War**, preservando ao máximo o estilo original.

Este guia explica todo o processo: instalar o Python, baixar os arquivos, gerar a fonte com acentos e instalá-la no Windows, macOS ou Linux.

## 1. Baixar a fonte original

A página da fonte está disponível no DaFont:

**[Baixar God Of War no DaFont](https://www.dafont.com/pt/godofwar.font)**

A página foi verificada em dezembro de 2026 e continua acessível, exibindo a fonte **God Of War** e o arquivo **GODOFWAR.TTF**.

1. Acesse a página do DaFont.
2. Clique em **Baixar**.
3. Extraia o arquivo ZIP baixado.
4. Localize o arquivo `GODOFWAR.TTF`. Se o arquivo tiver outro nome, renomeie-o exatamente para `GODOFWAR.TTF`.

> **Licença:** a página do DaFont não deixa clara uma autorização para redistribuir ou modificar a fonte. Por isso, este repositório não inclui a fonte original nem oferece uma cópia pronta para download. Baixe-a diretamente da página de origem e confira as condições de uso informadas pelo autor.

## 2. Baixar este projeto

Baixe o projeto pelo GitHub:

[**Baixar projeto (ZIP)**](https://github.com/luanfsp/god-of-war-fonte-acentos/archive/refs/heads/main.zip)

1. Extraia o ZIP.
2. Abra a pasta extraída `god-of-war-fonte-acentos-main`.
3. Copie o arquivo `GODOFWAR.TTF` para dentro dessa pasta principal.

A estrutura deverá ficar assim:

```text
god-of-war-fonte-acentos-main/
├── GODOFWAR.TTF
├── src/
│   └── add_accents.py
└── README.md
```

## 3. Instalar o Python

É necessário ter o Python 3 instalado. Se já tiver, confira a instalação com os comandos abaixo.

### Windows

1. Acesse [python.org/downloads/windows](https://www.python.org/downloads/windows/).
2. Baixe a versão estável mais recente do Python 3.
3. Execute o instalador.
4. **Marque a opção "Add python.exe to PATH"** antes de instalar.
5. Clique em **Install Now**.

Abra o PowerShell e verifique:

```powershell
py --version
```

Se o comando `py` não funcionar, tente:

```powershell
python --version
```

### macOS

1. Acesse [python.org/downloads/macos](https://www.python.org/downloads/macos/).
2. Baixe o instalador para macOS.
3. Abra o arquivo baixado e siga as etapas da instalação.

Abra o Terminal e verifique:

```bash
python3 --version
```

### Linux

Em muitas distribuições, o Python já vem instalado. Abra o Terminal e verifique:

```bash
python3 --version
```

Se não estiver instalado, use o comando correspondente à sua distribuição:

**Ubuntu / Debian:**

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

**Fedora:**

```bash
sudo dnf install python3
```

**Arch Linux:**

```bash
sudo pacman -S python python-pip
```

## 4. Instalar o FontTools e gerar a fonte

O FontTools é a biblioteca Python usada pelo projeto para editar a fonte.

Abra o PowerShell ou Terminal **na pasta principal** `god-of-war-fonte-acentos-main`. O arquivo `GODOFWAR.TTF` e a pasta `src` devem estar visíveis nessa pasta.

Para evitar conflitos com pacotes Python do sistema, o tutorial cria um ambiente virtual.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install fonttools
python src\add_accents.py GODOFWAR.TTF GODOFWAR-PTBR.TTF
```

Se o PowerShell bloquear a ativação do ambiente virtual, execute este comando na mesma janela e tente ativar novamente:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install fonttools
python src/add_accents.py GODOFWAR.TTF GODOFWAR-PTBR.TTF
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install fonttools
python src/add_accents.py GODOFWAR.TTF GODOFWAR-PTBR.TTF
```

Se o comando de criação do ambiente virtual falhar no Ubuntu ou Debian, confira se instalou o pacote `python3-venv` na etapa anterior.

### Resultado

Se o processamento terminar sem erros, o arquivo abaixo será criado **diretamente na pasta principal do projeto**:

```text
GODOFWAR-PTBR.TTF
```

## 5. Instalar a fonte gerada

Depois de gerar `GODOFWAR-PTBR.TTF`, instale-a no sistema operacional.

### Windows 10 / 11

1. Abra a pasta do projeto.
2. Clique com o botão direito em `GODOFWAR-PTBR.TTF`.
3. Selecione **Instalar** ou **Instalar para todos os usuários**.
4. Aguarde a instalação.

Também é possível abrir **Configurações > Personalização > Fontes** e arrastar o arquivo para a área indicada.

### macOS

1. Abra o Finder e localize `GODOFWAR-PTBR.TTF`.
2. Clique duas vezes no arquivo.
3. O Catálogo de Fontes (Font Book) será aberto.
4. Clique em **Instalar**.

A fonte ficará disponível para os aplicativos do usuário.

### Linux

Para instalar a fonte somente para o seu usuário, execute na pasta do projeto:

```bash
mkdir -p ~/.local/share/fonts
cp GODOFWAR-PTBR.TTF ~/.local/share/fonts/
fc-cache -f
```

Feche e abra novamente os aplicativos para que reconheçam a fonte.

Em distribuições que não tenham o comando `fc-cache`, instale o pacote de fontes/fontconfig da sua distribuição.

## 6. Conferir se os acentos funcionam

Abra um editor de texto ou programa de edição e selecione a fonte **GODOFWAR-PTBR**. Teste os caracteres abaixo:

```text
á à â ã é ê í ó ô õ ú ç
Á À Â Ã É Ê Í Ó Ô Õ Ú Ç
```

Se o aplicativo já estava aberto durante a instalação, feche-o e abra novamente.

## Caracteres adicionados

**Minúsculas:** `á à â ã é ê í ó ô õ ú ç`

**Maiúsculas:** `Á À Â Ã É Ê Í Ó Ô Õ Ú Ç`

## Solução de problemas

- **Python não é reconhecido:** feche e abra novamente o terminal. No Windows, confira se marcou "Add python.exe to PATH" durante a instalação.
- **Não foi possível localizar `GODOFWAR.TTF`:** confira se o arquivo está na pasta principal do projeto e se o nome está exatamente correto.
- **Não foi possível localizar `src/add_accents.py`:** entre na pasta `god-of-war-fonte-acentos-main` antes de executar o comando.
- **Não foi possível instalar FontTools:** confirme que o ambiente virtual está ativado e tente novamente `python -m pip install fonttools`.
- **A fonte não aparece no aplicativo:** reinicie o aplicativo. No Linux, execute novamente `fc-cache -f`.

## Sobre o projeto

Este projeto modifica localmente uma cópia da fonte para acrescentar os caracteres acentuados ausentes. O arquivo original não é incluído no repositório.

God of War é uma marca de seus respectivos titulares. Este projeto não é oficial nem afiliado à Sony ou Santa Monica Studio.
