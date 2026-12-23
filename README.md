# God of War II Font PT-BR

Esta é uma versão da fonte de God of War II com suporte a acentos do português brasileiro.

O objetivo é somente acrescentar os caracteres acentuados que faltam, mantendo o visual da fonte original o mais próximo possível.

Caracteres adicionados:

`á à â ã é ê í ó ô õ ú ç`
`Á À Â Ã É Ê Í Ó Ô Õ Ú Ç`

## Como gerar

1. Coloque uma cópia autorizada de `GODOFWAR.TTF` na pasta do projeto.
2. Instale Python 3 e FontTools:

   ```bash
   python -m pip install fonttools
   ```

3. Execute:

   ```bash
   python src/add_accents.py GODOFWAR.TTF output/GODOFWAR-PTBR.TTF
   ```

O arquivo original não é distribuído neste repositório. Cada pessoa deve fornecer sua própria cópia da fonte.

## Observação

Este projeto é uma modificação comunitária de compatibilidade linguística. God of War é uma marca de seus respectivos titulares. Este projeto não é oficial nem afiliado à Sony ou Santa Monica Studio.
