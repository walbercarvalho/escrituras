# Pistis Sophia, capítulo 7: conferência

Data: 24/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (27 frases, 452 palavras e 49 sinais de pontuação) lida contra Schmidt p. 9, l. 22, a p. 13, l. 14 (PDF 38, 40, 42, 44 e 46 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 5 (7:2, 7:3, 7:11, 7:14, 7:19). Diferenças que não viraram troca: 11 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 24 | 25 (os 1 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 2 | 2 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 11 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ϣⲟⲟⲡ, ϫⲓ, ϣⲱⲡⲉ, ⲏⲡ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 39, 41, 43, 45 e 47, camada de texto).

- Omissão no português: nenhuma.
- Diferenças de leitura mantidas, com nota: 7:14, a que receberam primeiro (os dois apoios têm a 1ª pessoa, que é a proposta do aparato de Schmidt; PS7-N10); 7:19, antes de nós (os dois apoios: before me; PS7-N14).
- 7:5: o inglês da fonte prende desde o início a trouxe, como a tradução; MacDermot não traduz desde o início neste ponto (PS7-N06).

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (20 propostas em pistis-sophia-007-011-leitor-independente.md; todas aceitas depois de conferidas). As deste capítulo:

| Proposta | Conferência | Resultado |
|---|---|---|
| P4, que os arcontes trarão em 7:8 | Schmidt p. 11, l. 13 e 14, recorte: só o relativo ⲉⲧⲟⲩⲛⲁⲛ̅ⲧⲟⲩ, sem ⲛⲁⲓ̈ | Aceita: que os arcontes da altura trarão sobre vós |
| P5, artigo em 7:6 e 7:14 | Linha copta: ⲙ̅ⲙⲛ̅ⲧⲥⲛⲟⲟⲩⲥ e ⲛ̅ⲧⲉ ⲓ̅ⲃ̅, sem artigo; F118 | Aceita: d[os] doze salvadores, nas duas |
| P8, lancei-as em 7:7 | Linha copta: ⲉⲧⲕⲁⲗⲁϩⲏ, sem ⲉϩⲟⲩⲛ | Aceita: no ventre da vossa mãe |
| P11, παραλήμπτωρ (PS7-N15) | LSJ, arquivo 17, n78322 e n78319, por script | Aceita: a citação do LSJ estava errada e foi refeita |
| P13, aparato sem registro em 7:8, 7:10 e 7:25 | Aparato das p. 11 e 13, em imagem | Aceita: uma linha na lista de diferenças |
| P14, regra de receber e tomar (PS7-N07) | Linha copta de 8:4 | Aceita: a exceção de 8:4 entrou na nota |
| P15, ϫⲓ ⲉϩⲟⲩⲛ em 7:22 | Azevedo p. 169 / PDF 215, em imagem: to lead to, introduce to | Aceita: a outra leitura entrou na nota, sem mudança de texto |

Correção minha, fora das propostas: a remissão errada no fim de PS7-N03.

Estado depois das mudanças (montar.py): 27 frases, 5 trocas, 19 notas, 0 avisos; marcas [?] no texto: 0.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados como forma do Evangelho de Tomé e os citados só por remissão aos capítulos 1 a 6 não foram reabertos neste lote.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso. Dicionário boáirico: camada de texto.
- Dicionário de Crum e a tradução alemã de Schmidt: não estão na pasta.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
