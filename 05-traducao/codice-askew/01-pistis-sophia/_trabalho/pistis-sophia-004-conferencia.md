# Pistis Sophia, capítulo 4: conferência

Data: 24/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (18 frases, 169 palavras e 21 sinais de pontuação) lida contra Schmidt p. 6, l. 24, a p. 8, l. 2 (PDF 32, 34 e 36 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 1 (4:2). Diferenças que não viraram troca: 7 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 13 | 13 |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 1 | 1 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 6 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ϣⲟⲟⲡ, ϫⲓ, ⲕⲱ, ϣⲱⲡⲉ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 33, 35 e 37, camada de texto).

- Omissão no português: nenhuma.
- Corrigido: 4:8 passou a começar com maiúscula (Pois), porque 4:7 fecha com ponto.
- Diferenças de leitura mantidas, com nota: 4:11, igual consigo mesma (apoios: not equal throughout; not alike together; PS4-N04); 4:15, as duas que [estão] na parte de baixo (MacDermot segue a emenda do aparato e traduz the second; o inglês da fonte tem the two; PS4-N06); 4:17, igual a ela somente na sua luz (apoios: quite equal to it in its light; like only itself in its light; PS4-N08).
- 4:16, arremesso [?]: os apoios não fecham a dúvida (MacDermot: ray; inglês da fonte: glory), e nenhum diz de onde tira o sentido (PS4-N07).
- 4:13 e 4:14: MacDermot junta as duas frases (the whole light together was in three forms); a tradução segue a divisão da fonte digital.

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (15 propostas em pistis-sophia-002-006-leitor-independente.md; ver a ficha do capítulo 2). As deste capítulo, conferidas antes de entrar:

| Proposta | Conferência | Resultado |
|---|---|---|
| P1, a quem pertence a emenda do aparato da p. 7, l. 21 | Schmidt p. 7, l. 19 a 23, e o aparato, recortes ampliados: a linha 21 tem o fim de 4:15 e o ⲕⲏ ⲉⲧⲙ̅ⲡⲉⲥⲏⲧ de 4:16; o lema da nota traz o ϩ de 4:15 | Aceita nas notas PS4-N06 e PS4-N07 e na lista de diferenças; texto sem mudança (ordem do manuscrito) |
| P3, ⲙ̅ⲙⲁⲧⲉ e os pronomes de 4:17 | Azevedo p. 50 / PDF 96, em imagem: greatly, only | Aceita: PS4-N08 traz as três leituras e diz qual o texto segue; texto sem mudança; ponto novo no REVISAO-PENDENTE.md |
| P5, relativa no presente em 4:7 | Linha copta: ⲉⲧϥ̅ϣⲟⲟⲡ em 4:7; ⲉⲛⲉϥϣⲟⲟⲡ em 2:19 e 4:9; ⲉⲧⲥ̅ⲟ, que ele é, em 2:10 | Aceita: em que ele existe |
| P6, dicionário da pasta com ⲥⲓⲧⲉ como nome | Dicionário boáirico, PDF 96 e 97, em imagem: Thing thrown, seed (masculino); Azevedo p. 87 / PDF 133, em imagem: ⲥⲟⲧⲉ, flecha, no verbete do verbo | Aceita: PS4-N07 corrigida; o [?] fica (outro dialeto, outro gênero) |
| P7, registros | | Feito neste lote: 4:16 no REVISAO-PENDENTE.md |

Estado depois das mudanças (montar.py): 18 frases, 1 trocas, 9 notas, 0 avisos; marcas [?] no texto: 1.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados como forma do Evangelho de Tomé (ϣⲁϫⲉ, ⲣⲱⲙⲉ, ⲕⲁϩ, ϣⲧⲟⲣⲧⲣ̅, ϩⲏⲧ) não foram reabertos; as demais páginas citadas foram abertas em imagem.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Steindorff: abertos em imagem os parágrafos citados nas análises; o limitativo ϣⲁⲛⲧⲉ- e o imperativo negativo ⲙ̅ⲡⲣ̅ foram analisados sem página.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
