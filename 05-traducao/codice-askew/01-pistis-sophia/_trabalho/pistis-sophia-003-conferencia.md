# Pistis Sophia, capítulo 3: conferência

Data: 24/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (13 frases, 142 palavras e 16 sinais de pontuação) lida contra Schmidt p. 5, l. 23, a p. 6, l. 24 (PDF 30 e 32 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 1 (3:9). Diferenças que não viraram troca: 6 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 10 | 15 (os 5 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 1 | 1 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 6 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ϣⲟⲟⲡ, ϫⲓ, ⲕⲱ, ϣⲱⲡⲉ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 31 e 33, camada de texto).

- Omissão no português: nenhuma.
- Diferenças de leitura mantidas, com nota: 3:4, até ele subir ao céu (apoios: until he had reached heaven; PS3-N03); 3:8, umas junto das outras (MacDermot: against one another, com a nota Till: together); 3:10, vão enrolar o mundo (apoios na passiva; o copta tem a 3ª pessoa do plural sem sujeito; PS3-N07); 3:13, o som deles (apoios: their voices; PS3-N09).

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (15 propostas em pistis-sophia-002-006-leitor-independente.md; ver a ficha do capítulo 2). As deste capítulo, conferidas antes de entrar:

| Proposta | Conferência | Resultado |
|---|---|---|
| P12, Tobe sem parêntese em 3:7 | F11: escrita original e sentido na primeira ocorrência de cada capítulo | Aceita: 3:7 ganhou o parêntese |
| P14, ϫⲉ depois de pensar | Capítulo 1, 1:51: pensavam que não existe nada | Aceita: e todos pensavam que talvez vão enrolar o mundo; PS3-N07 |

Estado depois das mudanças (montar.py): 13 frases, 1 trocas, 9 notas, 0 avisos; marcas [?] no texto: 0.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados como forma do Evangelho de Tomé (ϣⲁϫⲉ, ⲣⲱⲙⲉ, ⲕⲁϩ, ϣⲧⲟⲣⲧⲣ̅, ϩⲏⲧ) não foram reabertos; as demais páginas citadas foram abertas em imagem.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Steindorff: abertos em imagem os parágrafos citados nas análises; o limitativo ϣⲁⲛⲧⲉ- e o imperativo negativo ⲙ̅ⲡⲣ̅ foram analisados sem página.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
