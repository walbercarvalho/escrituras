# Pistis Sophia, capítulo 14: conferência

Data: 25/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (8 frases, 205 palavras e 29 sinais de pontuação) lida contra Schmidt p. 23, l. 1, a p. 24, l. 18 (PDF 66 e 68 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 4 (14:3, 14:3, 14:4, 14:4). Diferenças que não viraram troca: 5 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 16 | 35 (os 19 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 1 | 1 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 16 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ϣⲱⲡⲉ ⲙ̅ⲙⲟ=, ⲉⲙⲙⲟⲛ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 67 e 69, camada de texto).

- Omissão no português: nenhuma.
- Diferenças mantidas: 14:3, umas sobre as outras (MacDermot: of themselves, com a leitura literal no pé da página); 14:6, a perturbação e o medo chegaram (o inglês da fonte faz dos seres o sujeito; o copta não).

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (14 propostas em pistis-sophia-012-016-leitor-independente.md; todas aceitas depois de conferidas). As deste capítulo:

| Proposta | Conferência | Resultado |
|---|---|---|
| P7, página de ⲡⲱⲧ na análise de 14:7 | Azevedo p. 75 / PDF 121, em imagem | Aceita: a página citada era a seguinte |
| P11, ⲥⲱⲕ sem objeto (PS14-N01) | Azevedo p. 94 / PDF 140, em imagem: to move swiftly, to go | Aceita: a outra leitura entrou na nota |
| P12, o lugar em 14:6 (PS14-N04) | Linha copta de 14:7: ϩⲙ̅ⲡⲉϥⲧⲟⲡⲟⲥ e ⲛ̅ⲛⲉⲩⲧⲟⲡⲟⲥ ⲧⲏⲣⲟⲩ | Aceita: frase acrescentada |

Estado depois das mudanças (montar.py): 8 frases, 4 trocas, 9 notas, 0 avisos; marcas [?] no texto: 0.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados só por remissão aos capítulos 1 a 11 não foram reabertos neste lote.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Dicionário de Crum e a tradução alemã de Schmidt: não estão na pasta.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
