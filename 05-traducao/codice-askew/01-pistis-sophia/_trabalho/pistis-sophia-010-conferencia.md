# Pistis Sophia, capítulo 10: conferência

Data: 24/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (25 frases, 510 palavras e 52 sinais de pontuação) lida contra Schmidt p. 16, l. 12, a p. 20, l. 11 (PDF 52, 54, 56, 58 e 60 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 8 (10:2, 10:3, 10:4, 10:7, 10:8, 10:9, 10:11, 10:15). Diferenças que não viraram troca: 17 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 35 | 45 (os 10 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 0 | 0 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 11 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ϣⲟⲟⲡ, ϫⲓ, ϣⲱⲡⲉ, ⲏⲡ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 53, 55, 57, 59 e 61, camada de texto).

- Omissão no português: nenhuma.
- Mudança depois da comparação, conferida nos dicionários: 10:5 e 10:20, estamos de pé para ti passou a esperamos por ti (dicionário boáirico, PDF 80; PS10-N07); 10:9, que tem outra construção, ficou com estamos de pé.
- Diferenças de leitura mantidas, com nota: 10:2, em cinco [?] [palavras] de escrita (MacDermot não lê o número; o inglês da fonte: in five words; PS10-N02), fora, no mundo (MacDermot: outside the world; PS10-N01 a N04); 10:16, toda a glória do nome que [está] na direita (os apoios suprem de todos os; PS10-N10).
- 10:19 e 10:21: os dois apoios suprem em 10:19 que as esferas e os lugares não a conheceram; o inglês da fonte não traduz 10:21, que está no copta e na tradução.

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (20 propostas em pistis-sophia-007-011-leitor-independente.md; todas aceitas depois de conferidas). As deste capítulo:

| Proposta | Conferência | Resultado |
|---|---|---|
| P6, artigo em 10:12 | Aparato da p. 17, l. 22, em imagem: ϣⲟⲣⲡ̅ sem artigo | Aceita: [A] primeira, de fato |
| P7, objeto em 10:19 | Linha copta: ⲉⲓⲙⲉ sem objeto | Aceita: não [o] tendo sabido ninguém |
| P9, um só em 10:3 | GLOSSARIO.md, ⲟⲩⲁ ⲟⲩⲱⲧ, e F122 | Aceita: nós somos um só, e tu és um só |
| P10, motivo cortado na tabela de trocas de 10:3 | Arquivo pistis-sophia-010.md: o sinal da fonte quebrava a tabela | Aceita: o motivo diz três traços verticais |
| P12, letras em 10:9 e 10:10 | Schmidt p. 17, l. 14 e 18, recorte, e aparato da p. 9, l. 19 | Aceita: duas linhas na lista de diferenças; o sentido não muda |
| P13, imprecisões em 10:15, 10:17 e 10:20 | Aparato da p. 19, em imagem, e linha copta da fonte | Aceita: lista corrigida |
| P17, divisão ϯⲏⲡ ⲥϩⲁⲓ̈ em 10:2 | Azevedo p. 73 / PDF 119 (ϯ-, that) e p. 126 / PDF 172 (ⲏⲡⲉ, number), em imagem | Aceita como hipótese, em nota; cinco [?] fica |
| P18, P19 e P20, notas de 10:7 a 10:24 | Linha copta: perfeito em 10:7, 10:10, 10:14 e 10:19; ⲉⲩϣⲟ[ⲟ]ⲡ em 10:20; ⲉⲣⲁⲧⲛ̅ em 10:24 | Aceitas: frases acrescentadas em PS10-N09, N13 e N14 |

Estado depois das mudanças (montar.py): 25 frases, 8 trocas, 14 notas, 0 avisos; marcas [?] no texto: 2.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados como forma do Evangelho de Tomé e os citados só por remissão aos capítulos 1 a 6 não foram reabertos neste lote.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso. Dicionário boáirico: camada de texto.
- Dicionário de Crum e a tradução alemã de Schmidt: não estão na pasta.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
