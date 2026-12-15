# Pokémon Yellow Majjor Alex PT-BR

Tradução brasileira de Pokémon Yellow feita para o Majjor Alex:

- História, menus e textos em português brasileiro
- Nomes dos golpes em inglês original
- Tela inicial com **MAJJOR ALEX**

Este repositório não contém a ROM. Ele contém apenas o patch.

## Como aplicar

Base necessária: `Pokemon - Yellow Version (UE) [C][!].gbc`
MD5 da base: `d9290db87b1f0a23b89f99ee4469e34b`

O patch está em base64 para caber no envio pelo GitHub. Para gerar o `.ips`:

```bash
python3 gerar_patch.py
```

Depois aplique `pokemon-yellow-majjor-alex-ptbr.ips` na sua ROM com um
aplicador IPS, ou use o script incluso:

```bash
python3 aplicar_patch.py "Pokemon - Yellow Version (UE) [C][!].gbc"
```

Isso gera `Pokemon Yellow Majjor Alex PT-BR.gbc`.

## RetroAchievements

A ROM traduzida tem hash diferente e não conta conquistas. Mantenha a ROM
original em inglês para RetroAchievements. As duas podem usar o mesmo save,
copiando o arquivo de save e trocando o nome para o da outra ROM.

## Créditos

Tradução base CBT, com golpes restaurados para inglês e tela inicial
personalizada Majjor Alex.
