# God of War Font PT-BR

Projeto comunitário que adiciona suporte aos caracteres acentuados do português brasileiro à fonte **God Of War**, preservando ao máximo o estilo original.

## Baixar a fonte original

A fonte original **GODOFWAR.TTF** está disponível na página do DaFont:

[Baixar God Of War no DaFont](https://www.dafont.com/pt/godofwar.font)

Baixe a fonte pelo DaFont e coloque o arquivo `GODOFWAR.TTF` na pasta principal deste projeto.

> **Licença:** a página do DaFont não apresenta, de forma clara, uma licença que autorize a redistribuição ou a modificação da fonte. Por isso, este repositório não disponibiliza o arquivo original nem a versão modificada pronta para download. Cada pessoa deve obter a fonte diretamente na página de origem e verificar as condições de uso indicadas pelo autor.

## Caracteres adicionados

**Minúsculas:** `á à â ã é ê í ó ô õ ú ç`

**Maiúsculas:** `Á À Â Ã É Ê Í Ó Ô Õ Ú Ç`

## Gerar a versão com acentos

### Requisitos

- Python 3
- FontTools

Instale a dependência:

```bash
python -m pip install fonttools
```

### Windows (PowerShell)

Na pasta principal do projeto, execute:

```powershell
python -m pip install fonttools
python src/add_accents.py GODOFWAR.TTF GODOFWAR-PTBR.TTF
```

### Linux

Na pasta principal do projeto, execute:

```bash
python -m pip install fonttools
python src/add_accents.py GODOFWAR.TTF GODOFWAR-PTBR.TTF
```

Ao finalizar, o arquivo `GODOFWAR-PTBR.TTF` será criado diretamente na pasta principal do projeto.

## Sobre o projeto

Este projeto modifica a fonte localmente para acrescentar os caracteres ausentes. O arquivo original não é incluído no repositório.

God of War é uma marca de seus respectivos titulares. Este projeto não é oficial nem afiliado à Sony ou Santa Monica Studio.
