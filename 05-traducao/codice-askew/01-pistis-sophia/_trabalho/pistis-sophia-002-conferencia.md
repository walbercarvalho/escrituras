# Pistis Sophia, capítulo 2: conferência

Data: 24/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (27 frases, 202 palavras e 18 sinais de pontuação) lida contra Schmidt p. 4, l. 12, a p. 5, l. 22 (PDF 28 e 30 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 1 (2:13). Diferenças que não viraram troca: 8 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 13 | 14 (os 1 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 1 | 1 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 6 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ϣⲟⲟⲡ, ϫⲓ, ⲕⲱ, ϣⲱⲡⲉ) estão ditas nas notas e no glossário. Ajuste na releitura: a nota PS2-N18 ganhou o literal um ... do que um (ⲟⲩⲁ ... ⲉⲟⲩⲁ; Azevedo p. 113 / PDF 159).

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 29 e 31, camada de texto).

- Omissão no português: nenhuma.
- Diferenças de leitura mantidas, com nota: 2:8, da sua base (MacDermot: on its path, com a nota lit. basis; inglês da fonte: in his going; PS2-N08); 2:10 e 2:18, a luz que ele é, que ele era (apoios: its accompanying light, the light conjoined with it; which was his, which was on him; PS2-N10); 2:15, veio sobre (apoios: came down upon; PS2-N13); 2:17 e 2:19, tinha luzido, não tinham visto (os apoios têm passado simples; o copta tem ⲛⲉ na frente do perfeito; PS2-N14).
- 2:25: o inglês da fonte deixa ⲧⲙ̅ⲡⲥⲟⲡ em reticências; MacDermot tem many times, como a tradução (PS2-N18).

## 4. Leitor independente (passo 8, L088)

Um agente, sem a conversa, releu as 73 frases do lote contra a fonte e a imagem e escreveu 15 propostas em pistis-sophia-002-006-leitor-independente.md (5 de tradução ou texto, 6 de nota e citação, 4 de coerência). Não achou palavra pulada, ⲁⲩⲱ sem o seu e, troca F37 errada nem página de dicionário errada. Cada proposta foi conferida antes de entrar. As deste capítulo:

| Proposta | Conferência | Resultado |
|---|---|---|
| P9, falta a segunda coluna de ⲇ | Schmidt p. 4, l. 16 a 18, recorte ampliado: marca [ⲇ b] na margem da linha 17, antes de ⲡⲥⲱⲧⲏⲣ | Aceita: cabeçalho e lista de diferenças |
| P10, linha de 2:27 | Schmidt p. 5, l. 20 a 22, recorte: ϩⲛ̅ ⲟⲩ- fecha a linha 21 e ⲛⲟϭ abre a 22 | Aceita |
| P10, ponto de 2:24-25 | Schmidt p. 5, l. 15 a 17, recorte: o ponto fica entre as linhas 16 e 17 | Aceita: a lista diz que a posição é incerta |
| P12, forma do parêntese de Tobe | F11 lida | Aceita em parte: o parêntese fica sem aspas, com o motivo na PS2-N07 |
| P7, registros | | Feito neste lote: GLOSSARIO.md e REVISAO-PENDENTE.md (2:8 entra sem marca no texto) |
| P8, linha de estado | | A linha fica: as propostas foram conferidas |

Estado depois das mudanças (montar.py): 27 frases, 1 trocas, 21 notas, 0 avisos; marcas [?] no texto: 0.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados como forma do Evangelho de Tomé (ϣⲁϫⲉ, ⲣⲱⲙⲉ, ⲕⲁϩ, ϣⲧⲟⲣⲧⲣ̅, ϩⲏⲧ) não foram reabertos; as demais páginas citadas foram abertas em imagem.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Steindorff: abertos em imagem os parágrafos citados nas análises; o limitativo ϣⲁⲛⲧⲉ- e o imperativo negativo ⲙ̅ⲡⲣ̅ foram analisados sem página.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
- A que dias do nosso calendário corresponde o mês de Tobe (PS2-N07).
