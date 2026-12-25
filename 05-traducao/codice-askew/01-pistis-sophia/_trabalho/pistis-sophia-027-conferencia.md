# Pistis Sophia, capítulo 27: conferência

Data: 25/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (13 frases, 367 palavras e 63 sinais de pontuação) lida contra Schmidt p. 37, l. 5, a p. 40, l. 3 (PDF 94, 96, 98 e 100 da Brill, em imagem), palavra por palavra, com o aparato de cada página. Recortes de linhas em _trabalho/img/ (faixas a 280 dpi; linhas das diferenças a 400 dpi).
- Todas as palavras da fonte estão no impresso, na mesma ordem. Trocas registradas (F37), depois de ampliar a linha e olhar o aparato: 2 (27:8, 27:8). Diferenças que não viraram troca: 9 linhas na lista da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): dito no motivo de cada troca.
- Não aberto: Petermann (1851) e a cópia do Marcion Project.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 28 | 38 (os 10 a mais são de ⲙⲛ̅ entre nomes ou do conjuntivo, ditos nas análises) |
| ⲟⲩⲇⲉ contra nem | 0 | 0 |
| ⲁⲗⲗⲁ contra mas | 2 | 2 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas (ⲇⲉ, ϭⲉ, ⲅⲁⲣ, ⲟⲛ, ⲙ̅ⲙⲁⲧⲉ, ⲉⲙⲁⲧⲉ, ⲉⲙⲁϣⲟ); pronomes de objeto e dativos; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes. Constância: lista por lema dos capítulos 1 a 31 (L142), tirada por script do arquivo de palavras da fonte; cada palavra repetida tem a mesma tradução, e as variações (ⲭⲣⲟⲛⲟⲥ, ⲧⲱϩⲙ̅, ϭⲟⲙ e ⲇⲩⲛⲁⲙⲓⲥ) estão ditas nas notas e no glossário.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 95, 97, 99 e 101, camada de texto).

- Omissão no português: nenhuma.
- Diferença mantida: 27:6, não sabendo, 3ª pessoa do plural no copta; MacDermot tem a 1ª pessoa do singular.
- Diferença mantida, com nota: 27:6 e 27:7, os que [estão] defronte deles (MacDermot: no aspecto deles; PS27-N08).

## 4. Leitor independente (passo 8, L088)

Leitor independente do lote (21 propostas em pistis-sophia-027-031-leitor-independente.md; todas aceitas depois de conferidas, três com outra redação). As deste capítulo:

| Proposta | Conferência | Resultado |
|---|---|---|
| P1, o verbo de 27:1 e 27:7 (PS27-N01) | Linhas coptas: ⲕⲧⲟ e ⲕⲟⲧ⸗, dois verbetes | Aceita: só nota |
| P13, Eu diminuí em 27:10 | Linha copta relida: perfeito I, 1ª pessoa | Aceita: mudou o texto e a análise |
| P14, purificadas e recolhidas em 27:8 | Linha copta: pronome do plural, sem gênero; o mesmo masculino em 23:11 | Aceita com outra redação: o texto fica, e a PS27-N11 diz que o masculino é neutro |

Estado depois das mudanças (montar.py): 13 frases, 2 trocas, 17 notas, 0 avisos; marcas [?] no texto: 0.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vem cada diferença entre a fonte digital e Schmidt.
- Azevedo: os verbetes citados só por remissão aos capítulos 1 a 26 não foram reabertos neste lote.
- Strong: lido só pela camada de texto do PDF. LSJ: lido pelo texto digital do Perseus, não pela imagem do impresso.
- Dicionário de Crum e a tradução alemã de Schmidt: não estão na pasta.
- Traços por cima das letras, pontos e apóstrofos: não comparados um a um.
