# Pistis Sophia, capítulo 25: conferência

Data: 25/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (21 frases, 252 palavras e 53 sinais de pontuação) lida contra Schmidt p. 34, l. 1, a p. 35, l. 24 (PDF 88 e 90 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 1 (25:2). Diferenças que não viraram troca: 7 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 31 | 51 (os 20 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 1 | 1 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 26 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ϩⲓⲛⲉⲩⲉⲣⲏⲩ, ⲕⲱ ⲉⲃⲟⲗ, ⲕⲱⲧⲉ, ⲥⲓⲧⲉ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 89 e 91, camada de texto).

- Omissão no português: nenhuma.
- Diferença mantida: 25:2, vais em busca de toda coisa, pela divisão do impresso; o inglês da fonte digital fala de luz, pela divisão errada.
- Diferença mantida, com nota: 25:18, ele costuma tirar, a letra do manuscrito (os dois apoios têm o plural, como Schmidt; PS25-N10).
- Mudança pelo apoio, só na nota: 25:13, quem tira a força (PS25-N08).

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (15 propostas em pistis-sophia-022-026-leitor-independente.md; todas aceitas depois de conferidas, três com outra redação). As deste capítulo:

| Proposta | Conferência | Resultado |
|---|---|---|
| P4, estavam sem colchetes em 25:6 | 8:6, 10:19 e 11:6: o imperfeito já diz estava | Aceita: mudou o texto |
| P8, costumam lançá-las em 25:21 | Linha copta: o conjuntivo continua o aoristo de 25:20 | Aceita: mudou o texto e a PS25-N12 |
| P9, até onde vai o relato (PS25-N02) | 26:2 e 26:4 relidos | Aceita: só nota |
| P10, σπουδαστής (PS25-N07) | Extrato do LSJ, n96103, relido: quem quer bem, apoiador, partidário | Aceita: só nota |
| P13, luz de todos os arcontes em 25:10 | Linha copta: ⲛ̅ⲧⲟⲟⲧ⸗ repetido; a mesma preposição é só de em 7:6, 7:19, 8:2, 8:3 e 18:21 | Aceita com outra redação: a ordem mudou, e o de já fixado ficou, no lugar de da mão de |

Estado depois das mudanças (montar.py): 21 frases, 1 trocas, 12 notas, 0 avisos; marcas [?] no texto: 1.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados só por remissão aos capítulos 1 a 21 não foram reabertos neste lote.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Dicionário de Crum e a tradução alemã de Schmidt: não estão na pasta.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
