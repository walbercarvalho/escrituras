# Pistis Sophia, capítulo 31: conferência

Data: 25/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (6 frases, 168 palavras e 28 sinais de pontuação) lida contra Schmidt p. 45, l. 14, a p. 46, l. 22 (PDF 110 e 112 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 2 (31:2, 31:4). Diferenças que não viraram troca: 7 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 11 | 13 (os 2 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 1 | 1 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 31 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ⲭⲣⲟⲛⲟⲥ, ⲧⲱϩⲙ̅, ϭⲟⲙ e ⲇⲩⲛⲁⲙⲓⲥ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 111 e 113, camada de texto).

- Omissão no português: nenhuma.
- 31:3 e 31:4: MacDermot traduz doze éons e diz em nota de rodapé que o manuscrito tem o décimo segundo; o português segue o copta do impresso.

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (21 propostas em pistis-sophia-027-031-leitor-independente.md; todas aceitas depois de conferidas, três com outra redação). As deste capítulo:

| Proposta | Conferência | Resultado |
|---|---|---|
| P2, a grandeza em 31:3 | Schmidt p. 46, l. 6, e aparato / PDF 112, ampliados de novo | Aceita com outra redação: marca [?] no texto, lista e nota completadas; sem troca F37, porque a dúvida continua |
| P6, o artigo ⲡⲓ-, ϯ- em 31:2 e 31:4 | PS1-N09 aberta; os demais aquele do lote conferidos por script contra ⲉⲧⲙ̅ⲙⲁⲩ | Aceita: mudou o texto e a análise |
| P11, tirar da Sophia em 31:6 | 30:9 e 30:10: a mesma construção | Aceita: mudou o texto e a análise; em 31:4 entrou [que estavam] |
| P17, a que viu em 31:2 | 30:4: a mesma forma | Aceita: mudou o texto e a análise |
| P18, o acrescentado em 31:3 | Linha copta relida | Aceita: mudou o texto e a análise |
| P19, a rodearam em 31:4 (PS31-N07) | 31:6 relido | Aceita com outra redação: só nota |

Estado depois das mudanças (montar.py): 6 frases, 2 trocas, 11 notas, 0 avisos; marcas [?] no texto: 1.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados só por remissão aos capítulos 1 a 26 não foram reabertos neste lote.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Dicionário de Crum e a tradução alemã de Schmidt: não estão na pasta.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
