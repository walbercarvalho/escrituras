# Pistis Sophia, capítulo 30: conferência

Data: 25/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (10 frases, 306 palavras e 53 sinais de pontuação) lida contra Schmidt p. 43, l. 7, a p. 45, l. 13 (PDF 106, 108 e 110 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 6 (30:3, 30:6, 30:8, 30:9, 30:9, 30:9). Diferenças que não viraram troca: 8 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 17 | 22 (os 5 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 1 | 1 |
| ⲁⲗⲗⲁ contra mas | 3 | 3 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 31 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ⲭⲣⲟⲛⲟⲥ, ⲧⲱϩⲙ̅, ϭⲟⲙ e ⲇⲩⲛⲁⲙⲓⲥ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 107, 109 e 111, camada de texto).

- Omissão no português: nenhuma.
- Diferença mantida: 30:6, os arcontes dos doze éons, como no copta; MacDermot tem décimo terceiro éon.

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (21 propostas em pistis-sophia-027-031-leitor-independente.md; todas aceitas depois de conferidas, três com outra redação). As deste capítulo:

| Proposta | Conferência | Resultado |
|---|---|---|
| P4, o décimo terceiro em 30:6 | Schmidt p. 44, l. 10-11 / PDF 108, ampliada de novo: ⲙ̅ⲧ̅, sem ⲛ | Aceita: linha nova na lista de diferenças |
| P5, abandonou os mistérios deles em 30:4 | 10:24, 11:3 e 12:7 relidos | Aceita: mudou o texto, a análise e a nota |
| P7, ela pensou em 30:8 e 30:9 | Linha copta relida: 3ª pessoa do feminino | Aceita: mudou o texto, a análise e a nota |
| P9, querendo ele em 30:6 | Linha copta relida: 3ª pessoa do masculino singular | Aceita: mudou o texto e a análise |
| P10, dentro do lugar em 30:2 e 30:3 | Linha copta relida: ϩⲙ̅, em | Aceita: mudou o texto, a análise e a nota |
| P12, o caos (PS30-N10) | Extrato do LSJ, n113325, relido: the nether abyss, infinite darkness | Aceita: nota corrigida |
| P15, o ódio dos arcontes (PS30-N05) | Linha copta relida | Aceita: só nota |
| P16, para ela olhar em 30:10 | Linha copta relida: infinitivo causativo | Aceita: mudou o texto e a análise |
| P21, quem tira a luz (PS30-N14) | Linha copta relida: plural sem sujeito | Aceita: só nota |

Estado depois das mudanças (montar.py): 10 frases, 6 trocas, 14 notas, 0 avisos; marcas [?] no texto: 0.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados só por remissão aos capítulos 1 a 26 não foram reabertos neste lote.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Dicionário de Crum e a tradução alemã de Schmidt: não estão na pasta.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
