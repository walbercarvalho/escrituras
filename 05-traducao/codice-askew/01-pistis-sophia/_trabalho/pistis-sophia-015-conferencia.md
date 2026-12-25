# Pistis Sophia, capítulo 15: conferência

Data: 25/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (12 frases, 162 palavras e 23 sinais de pontuação) lida contra Schmidt p. 24, l. 19, a p. 26, l. 1 (PDF 68, 70 e 72 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 2 (15:4, 15:9). Diferenças que não viraram troca: 6 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 13 | 18 (os 5 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 0 | 0 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 16 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ϣⲱⲡⲉ ⲙ̅ⲙⲟ=, ⲉⲙⲙⲟⲛ) estão ditas nas notas e no glossário. Ajuste antes do leitor: 15:9 e 16:3, virei-os, e não mudei-os, porque a frase diz para que lado.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 69, 71 e 73, camada de texto).

- Omissão no português: nenhuma.
- Diferenças mantidas, com nota: 15:3 e 15:4, na luz (os dois apoios: against; PS15-N04); 15:9, e consumaram, a letra do manuscrito (MacDermot segue a emenda de Schmidt; PS15-N08).

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (14 propostas em pistis-sophia-012-016-leitor-independente.md; todas aceitas depois de conferidas). As deste capítulo:

| Proposta | Conferência | Resultado |
|---|---|---|
| P1, da força de todos eles em 15:5 | Linha copta: ϩⲛ̅ⲧⲉⲩϭⲟⲙ ⲧⲏⲣⲟⲩ, contra ⲧⲉⲩⲕⲟⲥⲙⲏⲥⲓⲥ ⲧⲏⲣⲥ̅ em 15:2. Busca por script nos capítulos 1 a 16: é o único caso | Aceita: mudou o texto |
| P2, lugar de Ieou em 15:12 | Linha copta: ⲉⲩϫⲱⲕ, 3ª pl., igual a ⲉⲩϭⲱϣⲧ̅ | Aceita: mudou o texto; o sujeito vai antes do verbo |
| P3, na luz (PS15-N04) | Azevedo p. 157 / PDF 203 e p. 160 / PDF 206, em imagem | Aceita: só nota; o texto fica |
| P4, ⲛⲉⲛⲧⲁϥ- ⲡⲉ (PS15-N10) | Steindorff § 319 e 320, p. 150 e 151 / PDF 176 e 177, em imagem | Aceita: só nota |
| P5, a quem se referem os possessivos (PS15-N07) | Linha copta de 15:5 a 15:8 e 16:2 | Aceita: só nota |
| P9, parágrafo de ⲛⲓ- | Steindorff § 95, p. 46 / PDF 72 | Aceita |
| P10, ordem da fração (PS15-N06) | Azevedo p. 118 / PDF 164, em imagem | Aceita: só nota |
| P13, Ieou nos dicionários (PS15-N11) | Azevedo p. 29 / PDF 75, em imagem; LSJ por script, sem resultado | Aceita: a nota nomeia o que foi aberto |
| P14, quem são eles em 15:9 (PS15-N08) | Linha copta | Aceita: só nota |

Estado depois das mudanças (montar.py): 12 frases, 2 trocas, 11 notas, 0 avisos; marcas [?] no texto: 0.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados só por remissão aos capítulos 1 a 11 não foram reabertos neste lote.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Dicionário de Crum e a tradução alemã de Schmidt: não estão na pasta.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
