# Pistis Sophia, capítulo 6: conferência

Data: 24/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (13 frases, 204 palavras e 23 sinais de pontuação) lida contra Schmidt p. 8, l. 8, a p. 9, l. 22 (PDF 36 e 38 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 2 (6:5, 6:11). Diferenças que não viraram troca: 7 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 10 | 13 (os 3 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 0 | 0 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 6 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ϣⲟⲟⲡ, ϫⲓ, ⲕⲱ, ϣⲱⲡⲉ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 37 e 39, camada de texto).

- Omissão no português: nenhuma.
- Mudanças depois da comparação, conferidas no dicionário: 6:12, esta que pus nele passou a esta que deixei nele (ⲕⲱ é pôr e também deixar; Azevedo p. 36 / PDF 82; os dois apoios têm left behind; PS6-N09); 6:5, ainda passou a por sua vez, para ⲛ̅ⲧⲟϥ não se ler como advérbio de tempo (Azevedo p. 63 / PDF 109; PS6-N04).
- Diferenças de leitura mantidas, com nota: 6:2, com efeito (os dois apoios têm otherwise, senão, com os verbos no presente; o copta tem o perfeito; PS6-N02); 6:11, as ordens, no plural do manuscrito (MacDermot: the rank, com a nota lit. the ranks; PS6-N08).
- Sem efeito na tradução: 6:1, MacDermot tem these words e o copta tem o singular; 6:11, MacDermot tem First Mystery onde o copta tem ⲫⲁⲉ ⲙ̅ⲙⲩⲥⲧⲏⲣⲓⲟⲛ, o último mistério; 6:12, MacDermot tem had been sent onde o copta tem ⲉⲛⲧⲁⲓ̈ⲉⲓ̅, vim; o inglês da fonte divide 6:11 e 6:12 de outro modo.
- 6:5: os apoios leem ϩⲛ̅ como preposição (for what reason; wherefor). Nesta etapa a tradução também lia em que são; a leitura do texto mudou depois, com a proposta P2 do leitor independente (seção 4).

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (15 propostas em pistis-sophia-002-006-leitor-independente.md; ver a ficha do capítulo 2). As deste capítulo, conferidas antes de entrar:

| Proposta | Conferência | Resultado |
|---|---|---|
| P2, ϩⲛ̅ⲟⲩ ⲛ̅ⲧⲟϥ ⲛⲉ em 6:5 | Azevedo p. 150 / PDF 196, em imagem: ϩⲉⲛ-, ϩⲛ̅-, artigo indefinido do plural; p. 113 / PDF 159: ⲟⲩ com artigo indefinido. A p. 191 do Steindorff, citada pelo leitor, não foi reaberta por mim | Aceita, com mudança de texto: o que são, por sua vez; a leitura em que são (apoios; divisão de Schmidt) fica na PS6-N04 e no REVISAO-PENDENTE.md, sem marca |
| P4, relativa presa a vestimenta em 6:11 | Linha copta e Schmidt p. 9, l. 9 a 13, recorte: o sujeito ⲛ̅ϭⲓⲫⲁⲉ ⲙ̅ⲙⲩⲥⲧⲏⲣⲓⲟⲛ vem no fim, seguido de ⲉⲧⲉⲛ̅ⲧⲟϥ ⲡⲉ | Aceita: ainda não me enviou a minha vestimenta o último mistério, que é o vigésimo quarto mistério; PS6-N08 |
| P13, ⲁⲩⲱ ⲟⲛ em 6:2 | Capítulo 1, 1:18: E ainda | Aceita: e ainda ficou perturbado o mundo todo |
| P11, paralelos com Mateus 5:12 e 28:18 e João 16:25 | Não conferidos contra o grego | Não entrou: são indicações da edição de MacDermot (direitos reservados); Walber decidiu deixar de fora (F127) |

Mudança posterior, com o lote 7 a 11: em 6:2, a grande luz que és passou a a grande luz que existe em ti, pela mesma construção de 11:2 (proposta P2 de pistis-sophia-007-011-leitor-independente.md). A outra leitura fica em PS6-N02.

Estado depois das mudanças (montar.py): 13 frases, 2 trocas, 9 notas, 0 avisos; marcas [?] no texto: 0.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados como forma do Evangelho de Tomé (ϣⲁϫⲉ, ⲣⲱⲙⲉ, ⲕⲁϩ, ϣⲧⲟⲣⲧⲣ̅, ϩⲏⲧ) não foram reabertos; as demais páginas citadas foram abertas em imagem.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Steindorff: abertos em imagem os parágrafos citados nas análises; o limitativo ϣⲁⲛⲧⲉ- e o imperativo negativo ⲙ̅ⲡⲣ̅ foram analisados sem página.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
