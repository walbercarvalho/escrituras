# Pistis Sophia, capítulo 1: leitor independente (só propostas)

- Data: 24/12/2026.
- Papel: passo 8 do método (L088). Este arquivo só propõe. Nenhum outro arquivo foi alterado, nada foi para o commit, e nenhuma proposta abaixo foi aplicada. Cada uma precisa ser conferida contra o original antes de entrar.
- Unidade relida: frases 1:1 a 1:51, linha copta e português de `pistis-sophia-001.md`, mais as notas PS1-N01 a PS1-N36, a tabela de trocas, a lista de diferenças e `_trabalho/pistis-sophia-001-analise.md`.

## O que foi aberto de fato

**Arquivos do projeto, lidos como texto**

- `pistis-sophia-001.md`, `_trabalho/pistis-sophia-001-analise.md`, `_trabalho/pistis-sophia-001-dados.json`, `_trabalho/pistis-sophia-001-cabecalho.json`, `_trabalho/pistis-sophia-001-avisos.txt`.
- `_trabalho/fonte/cap-001.txt`, `cap-001.tsv`, `cap-001-ingles-da-fonte.txt`, `strong-busca.txt`, `strong-busca2.txt`.
- Por busca de trechos, não inteiros: `FONTE.md` da fonte digital, `DECISOES.md` (F11, F13, F16, F37, F44, F45, F51, F114 a F116), `GLOSSARIO.md`, `LICOES.md` (L088, L089), `REVISAO-PENDENTE.md`, `PROGRESSO.md`, `DIARIO.md`.

**Conferências por script (resultado gravado em arquivo, sem copta no terminal)**

- Linha copta do `.md` contra `fonte/cap-001.txt`: 51 frases contra 51; as únicas diferenças são as 9 trocas registradas.
- Português e copta do `.md` contra o `dados.json` e contra a análise: iguais.
- Contagem: 26 ⲁⲩⲱ, 8 ⲟⲩⲇⲉ, 4 ⲁⲗⲗⲁ; cada ⲁⲩⲱ tem o seu e (contado por mim, bate com `avisos.txt`).
- Busca do caractere U+2014 no `.md` e na análise: nenhum.
- Busca do ponto por cima (U+0307) na linha copta: 1:22, 1:31 e 1:26 (ver P1).

**Schmidt e MacDermot (Brill), copta lido em imagem**

- PDF 22, 24, 26 e 28 (Schmidt p. 1 a 4), em faixas de cinco linhas a 330 dpi, palavra por palavra, mais o aparato de cada página. Recortes em `_trabalho/img/`, com nome começando em `li-p0`.
- Contagem de linhas lida na imagem: p. 1 tem 16 linhas (1:1 a 1:14); p. 2 tem 23 (1:15 ao começo de 1:31); p. 3 tem 24 (1:31 ao começo de 1:45); p. 4, l. 1 a 11 (1:45 a 1:51).
- Inglês de MacDermot (PDF 23, 25, 27 e 29): só pela camada de texto, e só depois da releitura do português.

**Dicionários**

- Azevedo, em imagem (página impressa / PDF): 3/49, 6/52, 8/54, 16/62, 20/66, 26/72, 31/77, 32/78, 38/84, 50/96, 71/117, 74/120, 81/127, 93/139, 94/140, 95/141, 99/145, 110/156, 116/162, 123/169, 132/178, 141/187, 145/191, 146/192, 147/193, 148/194, 151/197, 154/200, 174/220, 178/224, 183/229. Mais as três folhas de cabeçalhos de página já existentes em `img/` (`dic-azevedo-cab-*.png`).
- Abbott-Smith, em imagem: p. 47 / PDF 61, p. 237 / PDF 251, p. 439 / PDF 453, p. 479 / PDF 493. O PDF 60 foi renderizado para achar o verbete e não traz nada usado aqui.
- Strong: só camada de texto. Rodei de novo `strong_achar.py` para 573, 574, 1176, 2665, 3539, 3936, 4261, 4281, 4439, 5561 e 5562. Os outros números citados nas notas eu conferi apenas contra a saída que o tradutor salvou (`strong-busca.txt`, `strong-busca2.txt`).

## Grupo A: erro de tradução ou de texto copta

Não achei palavra pulada, palavra acrescentada sem aviso que mude o sentido, frases fundidas nem forma verbal errada. Ficam três pontos pequenos.

**P1**

- Frase: 1:26.
- O que está: ⲛ̇ⲧⲉⲛⲉⲩⲥⲫⲁⲓⲣⲁ, com ponto por cima do ⲛ (U+0307), o mesmo sinal que em 1:22 e 1:31 marca letra anulada. A forma vem da fonte digital.
- O que proponho: registrar a diferença na lista "Diferenças entre a fonte digital e Schmidt", ou trocar por ⲛ̅ⲧⲉ depois dos quatro passos da F37. Hoje ela não está registrada em lugar nenhum.
- Motivo e fonte: Schmidt p. 2, l. 17 (PDF 24), ampliada: ⲛ̅ⲧⲉ ⲛⲉⲩⲥⲫⲁⲓⲣⲁ com o traço comum, igual aos outros ⲛ̅ da mesma linha. O aparato da p. 2 não tem nota para esta palavra (as notas são das linhas 8, 12 e 23). Não abri o verbete ⲛ̅ⲧⲉ do Azevedo; o passo 3 da F37 fica por fazer.

**P2**

- Frase: 1:16.
- O que está: ⲉⲃⲟⲗ ϫ̅ⲉⲛⲉⲣⲉⲓ̅ⲥ̅, com traço por cima do ϫ (forma da fonte digital).
- O que proponho: registrar na lista de diferenças. É o caso contrário do item "Traços por cima das letras": aqui a fonte digital tem um traço que o impresso não tem.
- Motivo e fonte: Schmidt p. 2, l. 2 (PDF 24), ampliada: ϫⲉ sem traço. Sem lema no aparato.

**P3**

- Frase: 1:32.
- O que está: "nem lhes tinha dito o lugar do salvador gêmeo". O copta é ⲙ̅ⲡⲧⲟⲡⲟⲥ ⲛ̅ⲥⲱⲧⲏⲣ ⲛ̅ϩⲁⲧⲣⲉⲉⲩ, com ⲥⲱⲧⲏⲣ sem artigo.
- O que proponho: "o lugar d[o] salvador gêmeo", ou "o lugar de salvador gêmeo", ou uma linha na PS1-N26 dizendo que o artigo de "do" é da tradução.
- Motivo e fonte: nas outras duas vezes em que o copta não tem artigo e o português precisa de um, a tradução põe colchetes: "segundo [a] ordem" (1:30, PS1-N24) e "[a] plenitude toda" (1:48, PS1-N34). Aqui o artigo entrou sem marca. Schmidt p. 3, l. 3 a 4 (PDF 26): ⲙ̅ⲡⲧⲟⲡⲟⲥ ⲛ̅ⲥⲱⲧⲏⲣ ⲛ̅ϩⲁⲧⲣⲉⲉⲩ, igual à fonte digital.

## Grupo B: afirmação de nota ou de análise a corrigir

**P4**

- Frase: 1:41 (PS1-N29 e análise de 1:41).
- O que está: a nota diz que o sentido simplesmente de ἁπλῶς "não está nos dicionários da pasta com essas palavras e fica por conferir num léxico grego mais amplo".
- O que proponho: corrigir a nota e fechar a pendência. O sentido está em dois dicionários da pasta.
- Motivo e fonte: Abbott-Smith p. 47 / PDF 61, verbete ἁπλῶς: "simply, sincerely, graciously: Ja 1:5"; na mesma página, ἁπλοῦς: "simple, single". Azevedo p. 147 / PDF 193 tem ϩⲁⲡⲗⲟⲩⲥ, adj. (ἁπλοῦς): "simple, frank, sincere" (o Azevedo não tem verbete para ϩⲁⲡⲗⲱⲥ; conferi também p. 146 / PDF 192 e p. 6 / PDF 52). Strong 573 (PDF 54), ἁπλοῦς: "single (figurative clear)". É o caso da L089: o advérbio fecha pela raiz. A frase "as traduções de apoio leem em geral" confere (MacDermot, PDF 27: "in general").

**P5**

- Frase: 1:34 (linha da tabela de trocas e PS1-N27).
- O que está: a tabela diz "Schmidt p. 3, l. 6 (PDF 26) ... e nota do aparato", que "o aparato diz que o manuscrito tinha ⲛ̅ⲁϣ e que o ϩ foi posto por cima" e que "a fonte digital guarda a forma anterior à correção".
- O que proponho: manter a forma de trabalho ϩⲛ̅ⲁϣ, que o texto impresso sustenta, mas reescrever o motivo: a nota do aparato tem o número 7, e a linha 7 é a de 1:35, não a de 1:34. A ligação entre a nota e 1:34 é uma inferência e deve aparecer como tal. A frase "a fonte digital guarda a forma anterior à correção" também é inferência.
- Motivo e fonte: aparato de Schmidt p. 3 (PDF 26), lido ampliado: "7 MS originally ⲛ̅ⲁϣ; ϩ inserted above." Linha 6: ⲉⲩⲥⲏⲣ ⲉⲃⲟⲗ' ϩⲛ̅ ⲁϣ ⲛ̅ⲧⲟⲡⲟⲥ (fim de 1:34). Linha 7: ⲉⲣⲟⲟⲩ ⲡⲉ ϫⲉ ⲉⲣⲉ ⲡϯⲟⲩ ⲛ̅ϣⲏⲛ ⲥⲏⲣ ⲉⲃⲟⲗ ϩⲛ̅ ⲁϣ (1:35). Na fonte digital, 1:35 já tem ϩⲛ̅ⲁϣ e só 1:34 tem ⲛ̅ⲁϣ. Há duas explicações e a imagem não decide entre elas: ou o número da nota de Schmidt está uma linha adiante, ou a nota é mesmo de 1:35 e o ⲛ̅ⲁϣ da fonte digital em 1:34 tem outra origem (Petermann ou a cópia do Marcion Project, não abertos).

**P6**

- Frase: 1:18 (segunda linha de 1:18 na tabela de trocas).
- O que está: forma recebida ⲛ̅]ⲛ̅ⲁϩⲟⲣⲁⲧⲟⲥ, forma de trabalho ⲛ̅ⲁϩⲟⲣⲁⲧⲟⲥ, motivo "Mesma troca da palavra anterior". A linha de cima diz "sem colchetes" e "Não muda o sentido".
- O que proponho: dizer na tabela que a troca não é só tirar colchetes: sai também um ⲛ̅. Sem os colchetes, a forma recebida é ⲙ̅ⲡⲛⲟϭ ⲛ̅ⲛ̅ⲁϩⲟⲣⲁⲧⲟⲥ, que se lê do grande dos invisíveis (ⲛ̅ de ligação mais ⲛ̅ artigo plural), e não do grande invisível. Então esta troca muda o sentido possível, como a de 1:3, e a tabela deve dizer isso.
- Motivo e fonte: Schmidt p. 2, l. 8 (PDF 24), ampliada: ⲙ̅ⲡⲛⲟϭ ⲛ̅ⲁϩⲟⲣⲁⲧⲟⲥ, com um ⲛ̅ só; a mesma expressão em 1:21 (p. 2, l. 12) também tem um ⲛ̅ só. Aparato, nota 8: "ⲡⲛⲟϭ written over erasure, 2 letters following ϭ expunged". O que os colchetes da fonte digital querem dizer eu não consegui conferir (Petermann não aberto). A leitura do plural é minha, pela gramática do artigo; não há gramática copta na pasta.

**P7**

- Frase: 1:31 (PS1-N25 e item 1:31 da lista de diferenças).
- O que está: "Schmidt supre ⟨ⲙ̅ⲡⲩⲗⲏ⟩, das portas".
- O que proponho: a nota dizer que "das portas" é a leitura de MacDermot, e não a única que a forma suprida admite. ⲙ̅ⲡⲩⲗⲏ é ⲛ̅ diante de ⲡ, e pode ser de porta, sem artigo e no singular (cada porta), ou das portas, se um ⲛ̅ só estiver por dois; a escrita regular de das portas seria ⲛ̅ⲙ̅ⲡⲩⲗⲏ. O texto "cada uma [das portas]" pode ficar.
- Motivo e fonte: Schmidt p. 3, l. 2 (PDF 26), ampliada: ⲧⲟⲩⲉⲓ ⟨ⲙ̅ⲡⲩⲗⲏ⟩ ⲙ̅ⲡⲉⲑⲏⲥⲁⲩⲣⲟⲥ; aparato: "2 supply ⲙ̅ⲡⲩⲗⲏ." MacDermot (PDF 27, camada de texto): "over each of the (doors) of the Treasury of Light". Azevedo p. 74 / PDF 120: ⲡⲩⲗⲏ n.f. gate. A leitura das duas possibilidades é minha, sem gramática na pasta; ponto pequeno.

**P8**

- Frase: 1:19 e 1:20 (PS1-N19).
- O que está: a nota diz que, a partir de 1:20, a lista "pode continuar o genitivo ... ou ser objeto de dizer; o português deixa as duas leituras".
- O que proponho: ou a nota dizer que a tradução fez um corte (genitivo até 1:19, objeto de dizer a partir de 1:20), ou a construção ficar igual nas duas frases. Em português, "e dos três ... e dos vinte e quatro" (1:19) seguido de "e todos os seus lugares" sem "de" (1:20) praticamente fecha a leitura do genitivo para 1:20. O copta usa o mesmo ⲙⲛ̅ nos dois trechos e não marca corte nenhum.
- Motivo e fonte: Schmidt p. 2, l. 8 a 10 (PDF 24): ⲙⲛ̅ ⲡϣⲟⲙⲛ̅ⲧ ... ⲙⲛ̅ ⲡϫⲟⲩⲧⲁϥⲧⲉ ... ⲙⲛ̅ ⲛⲉⲩⲧⲟⲡⲟⲥ ... ⲙⲛ̅ ⲛⲉⲩⲁⲓⲱⲛ ⲙⲛ̅ ⲛⲉⲩⲧⲁⲝⲓⲥ, tudo com ⲙⲛ̅. Regra do projeto: ambiguidade do original continua ambígua, sem escolha silenciosa.

**P9**

- Frase: 1:36.
- O que está: "nem os outros sete améns", sem nota. A análise dá ⲕⲉ como "outro".
- O que proponho: nota de ambiguidade. ⲡⲕⲉⲥⲁϣϥ̅ ⲛ̅ϩⲁⲙⲏⲛ pode ser os outros sete améns ou também os sete améns (nem tampouco os sete améns). A diferença pesa: "os outros sete" soma os sete aos três de 1:34.
- Motivo e fonte: Azevedo p. 32 / PDF 78, verbete ⲕⲉ: "(1) Adj. other, different; prefixed to nouns"; "(2) Emphatic use ⲡⲕⲉⲣⲱⲙⲉ the man too/as well"; "(3) Adv. also, even, moreover". O exemplo do sentido 2 tem a mesma forma (artigo mais ⲕⲉ mais nome) que ⲡⲕⲉⲥⲁϣϥ̅. MacDermot (PDF 27) lê "the seven other amens". Em 1:43, ⲕⲉⲧⲟⲡⲟⲥ sem artigo é o sentido 1, e "outro lugar" confere.

**P10**

- Frase: 1:40 (PS1-N28).
- O que está: "em que lugar foram trazidas", no feminino plural. A análise explica que "o plural junta as cinco marcas de 1:39 e a primeira ordenança"; o `.md` não diz nada.
- O que proponho: levar a explicação para a nota PS1-N28. O copta ⲛ̅ⲧⲁⲩⲛ̅ⲧⲟⲩ é plural sem gênero; o feminino do português decide a que o plural se refere, e essa decisão hoje só está na análise.
- Motivo e fonte: Schmidt p. 3, l. 15 a 16 (PDF 26): ⲟⲩⲇⲉ ⲉⲧⲃⲉ ⲡϣⲟⲣⲡ̅ ⲛ̅ⲧⲱϣ ϫⲉ ⲛ̅ⲧⲁⲩⲛ̅ⲧⲟⲩ ϩⲛ̅ ⲁϣ ⲛ̅ⲧⲟⲡⲟⲥ. MacDermot (PDF 27) mantém "they", sem decidir.

**P11**

- Frase: 1:9 (PS1-N11).
- O que está: "(em 1:31, 1:42, 1:44, 1:45 e 1:49 o ⲥ de ϫⲟⲟⲥ) só anuncia a fala e ϫⲉ a abre".
- O que proponho: tirar 1:42 da lista. Em 1:42 não há ϫⲉ nem fala, e a própria PS1-N30 diz que ali o ⲥ é traduzido ("O a de não a tinha dito traduz o objeto ⲥ de ϫⲟⲟⲥ").
- Motivo e fonte: Schmidt p. 3, l. 19 a 20 (PDF 26): ⲛⲉⲙ̅ⲡϥ̅ϫⲟⲟⲥ ⲉⲣⲟⲟⲩ ⲡⲉ ⲕⲁⲧⲁ ⲑⲉ ⲉⲧⲟⲩϣⲟⲟⲡ ⲙ̅ⲙⲟⲥ, sem ϫⲉ. As duas notas se contradizem.

**P12**

- Frase: 1:45 e 1:49 (PS1-N33 e análise).
- O que está: a análise descreve ⲉϣⲁϥϫⲟⲟⲥ como "aoristo (hábito) ϣⲁϥ com ⲉ na frente" e ⲉϣⲁⲣⲉⲓ̅ⲥ̅ ϫⲟⲟⲥ como "aoristo com sujeito nominal"; a nota só fala em "tempo do hábito". O ⲉ não recebe função.
- O que proponho: marcar como dúvida de análise. Esse ⲉ antes do aoristo é ou o circunstancial ou o tempo segundo (o que põe o peso da frase no complemento). Se for tempo segundo, vale o que a PS1-N12 diz de ⲛ̅ⲧⲁⲓ̈ⲉⲓ̅ em 1:10, e a tradução "Mas costumava dizer-lhes" não mostra o peso. Não proponho mudar o texto sem uma gramática.
- Motivo e fonte: `fonte/cap-001.tsv` etiqueta esse ⲉ como CFOC (conversor de foco) nas duas frases; a etiqueta é automática e não é prova. Schmidt tem ⲉϣⲁϥ no fim da p. 3, l. 24 (PDF 26), com ϫⲟⲟⲥ no começo da p. 4, l. 1 (PDF 28), e ⲉϣⲁⲣⲉ na p. 4, l. 5; o aparato da p. 4, nota 5, chama a atenção para esse ⲉ: "ⲉ at the end of line precedes ϣⲁⲣⲉ". Não há gramática copta em `03-dicionarios`; o Azevedo não foi consultado para ϣⲁ (aoristo). A distinção é do meu conhecimento da língua, não de fonte da pasta.

**P13**

- Frase: 1:18, 1:28, 1:37, 1:44 (PS1-N18 e análise).
- O que está: a análise diz "pretérito ⲛⲉ (escrito ⲉⲛⲉ)" e a nota trata ⲉⲛⲉⲙ̅ⲡⲉ e ⲛⲉⲙ̅ⲡϥ̅ como a mesma forma.
- O que proponho: tirar "escrito ⲉⲛⲉ", que afirma uma grafia variante sem fonte, e dizer que há duas formas: ⲛⲉⲙ̅ⲡ- com ⲡⲉ e ⲉⲛⲉⲙ̅ⲡ- (com um ⲉ a mais, provável conversor) sem ⲡⲉ. A tradução "não tinha dito" pode ficar nas duas; a diferença vai em nota como ponto não conferido.
- Motivo e fonte: no capítulo a distribuição é regular. ⲉⲛⲉⲙ̅ⲡⲉ nunca tem ⲡⲉ depois (1:18, 1:28, 1:37, 1:44: Schmidt p. 2, l. 6 e l. 19; p. 3, l. 10 e l. 22). ⲛⲉⲙ̅ⲡϥ̅ sempre tem ⲡⲉ (1:30 a 1:35, 1:38, 1:39, 1:42). O `cap-001.tsv` etiqueta ⲉⲛⲉ como CONJ. Sem gramática copta na pasta para decidir.

**P14**

- Frase: 1:16 (segunda linha de 1:16 na tabela de trocas).
- O que está: ⲙⲛ̅ⲡϯⲟⲩ em "Schmidt p. 2, l. 3".
- O que proponho: "Schmidt p. 2, l. 4".
- Motivo e fonte: PDF 24, ampliado. A linha 3 vai de ⲡⲙⲩⲥⲧⲏⲣⲓⲟⲛ a ⲉⲡϣⲟⲣⲡ̅; ⲙⲛ̅ ⲡϯⲟⲩ ⲛ̅ⲭⲁⲣⲁⲅⲙⲏ está na linha 4. A forma ⲡϯⲟⲩ confere.

**P15**

- Frase: cabeçalho do `.md`, linha "Trecho".
- O que está: a página ⲃ dentro de 1:18, a página ⲅ no fim de 1:34, a segunda coluna de ⲅ dentro de 1:41 e a página ⲇ dentro de 1:48.
- O que proponho: acrescentar as duas marcas que faltam: a segunda coluna de ⲁ depois do ⲡⲉ final de 1:11, e a segunda coluna de ⲃ depois do ⲁⲩⲱ de 1:27.
- Motivo e fonte: Schmidt p. 1, l. 12 (PDF 22): marca "ⲁ b" na margem e asterisco depois de ⲡⲉ. Schmidt p. 2, l. 18 (PDF 24): marca "[ⲃ b]" e asterisco depois de ⲁⲩⲱ. As quatro marcas que o cabeçalho já cita conferem (p. 2, l. 7; p. 3, l. 6; p. 3, l. 17; p. 4, l. 5).

**P16**

- Frase: cabeçalho do `.md` e `pistis-sophia-001-cabecalho.json`, "51 frases, 911 palavras".
- O que está: 911 palavras.
- O que proponho: "911 unidades (partes de palavra e sinais de pontuação), em 397 palavras como a fonte as escreve", ou só o número de palavras.
- Motivo e fonte: `fonte/cap-001.tsv` tem 917 linhas de dados; 6 são quebras e 32 são pontuação. 911 é o total sem as quebras, ou seja, conta cada parte de palavra e cada ponto. Os grupos escritos juntos são 397, e a linha copta do `.md` tem as mesmas 397 palavras (contado por script).

**P17**

- Frase: cabeçalho do `.md` e `dados.json`, linha "Estado".
- O que está: "rascunho conferido contra o impresso e relido por leitor independente".
- O que proponho: só manter "relido por leitor independente" depois que estas propostas forem conferidas e respondidas. O estado já dizia isso antes de eu terminar.
- Motivo e fonte: L088 e passo 8 do método.

**P18**

- Frase: PS1-N09 e PS1-N32 (citam REVISAO-PENDENTE.md) e o título "Termos novos enviados ao glossário".
- O que está: as duas notas remetem ao REVISAO-PENDENTE.md, e o título diz que os termos foram enviados.
- O que proponho: antes do commit, pôr de fato as dúvidas no REVISAO-PENDENTE.md e os termos no GLOSSARIO.md. As notas PS1-N17, N21 e N23 também têm [?] e devem entrar na mesma lista; a de PS1-N29 sai se a P4 for aceita.
- Motivo e fonte: busca em `REVISAO-PENDENTE.md` por "pistis", "askew" e ⲭⲱⲣⲏⲙⲁ: nenhuma linha (arquivo com data de 15/12). Busca em `GLOSSARIO.md` por 52 termos do capítulo: só há entradas antigas do Evangelho de Tomé para ϩⲟⲩⲛ (linha 2183) e ϣⲁϫⲉ (linha 2174). F28 e passo 9 do método.

**P19**

- Frase: 1:5 (PS1-N06).
- O que está: "ⲙ̅ⲫⲟⲩⲛ ⲛ̅ (1:12, 1:43, 1:51) é a mesma expressão".
- O que proponho: dizer que em 1:43 a forma é ⲫⲟⲩⲛ, sem o ⲙ̅ na frente. A análise de 1:43 já diz; a nota não.
- Motivo e fonte: Schmidt p. 3, l. 21 (PDF 26), ampliada: ⲟⲩⲛ̅-ⲕⲉⲧⲟⲡⲟⲥ ϣⲟⲟⲡ ⲫⲟⲩⲛ ⲙ̅ⲡⲙⲩⲥⲧⲏⲣⲓⲟⲛ, igual à fonte digital.

**P20**

- Frase: 1:34 (análise).
- O que está: "ϩⲁⲙⲏⲛ (Azevedo p. 3 / PDF 49, no verbete ⲁⲙⲏⲛ: amen)".
- O que proponho: citar a glosa que o verbete tem.
- Motivo e fonte: Azevedo p. 3 / PDF 49, verbete ⲁⲙⲏⲛ (ϩⲁⲙⲏⲛ): "surely, solemn formula in prayer, oath, curse; as adv. indeed, verily". A palavra "amen" não está na glosa.

**P21**

- Frase: 1:19 (PS1-N19) e 1:18 (tabela de trocas).
- O que está: a tabela cita da nota 8 do aparato só a rasura de ⲡⲛⲟϭ e as duas letras anuladas.
- O que proponho: uma linha na PS1-N19 com o resto da mesma nota, que é sobre palavras de 1:19.
- Motivo e fonte: aparato de Schmidt p. 2 (PDF 24), nota 8, lido ampliado: "ⲙⲛ̅ⲧ written over erasure; ⲛ̅ in margin before ⲧⲣⲓⲇⲩⲛⲁⲙⲓⲥ". O ⲙⲛ̅ⲧ é o de ⲡϣⲟⲙⲛ̅ⲧ, e o ⲛ̅ é o de ⲛ̅ⲧⲣⲓⲇⲩⲛⲁⲙⲓⲥ.

**P22**

- Frase: lista "Diferenças entre a fonte digital e Schmidt que não viraram troca".
- O que está: a lista fala de traços e de divisão de palavras e diz, da divisão, que "a fonte digital junta o que o impresso separa".
- O que proponho: acrescentar quatro tipos de diferença que vi e que não estão registrados.
  1. Pontos que o impresso tem e a fonte digital não: depois de ⲧⲏⲣⲟⲩ em 1:14 (p. 1, l. 16); depois de ⲥⲩⲛⲍⲩⲅⲟⲥ em 1:23 (p. 2, l. 14); depois de ⲛⲉⲩⲁⲅⲅⲉⲗⲟⲥ, ⲛⲉⲩⲇⲉⲕⲁⲛⲟⲥ e ⲛⲉⲩⲗⲓⲧⲟⲩⲣⲅⲟⲥ em 1:26 (p. 2, l. 16 a 17); depois de ⲭⲁⲣⲁⲅⲙⲏ em 1:39 (p. 3, l. 15); depois de ⲉⲧⲙ̅ⲙⲁⲩ em 1:45 (p. 4, l. 2).
  2. Ponto baixo (.) na fonte digital onde o impresso tem ponto alto (·): 1:17, 1:25, 1:32, 1:44.
  3. O caso contrário da divisão: a fonte digital separa ⲉⲧϩⲁⲧⲉ ϩⲏ (1:7) e o impresso junta ⲉⲧϩⲁⲧⲉϩⲏ (p. 1, l. 9).
  4. Traço na fonte digital onde o impresso tem apóstrofo: ⲟ̅ e ⲉⲓ̅ por ⲟ' e ⲉⲓ' (por exemplo 1:37, p. 3, l. 11; 1:10, p. 1, l. 11). O impresso tem ainda um apóstrofo depois de ⲉⲃⲟⲗ em 1:34 (p. 3, l. 6) que a fonte digital não tem.
- Motivo e fonte: páginas e linhas acima, PDF 22, 24, 26 e 28, lidas ampliadas. Nenhuma muda palavra; os pontos de 1:14, 1:23 e 1:45 mexem na divisão das frases e interessam à pontuação do português (PS1-N36).

**P23**

- Frase: 1:4 (PS1-N05).
- O que está: "Schmidt anota na p. 1 (nota 7 do aparato)".
- O que proponho: "na nota da linha 7". O aparato numera pela linha, não pela ordem das notas; é a terceira nota da página.
- Motivo e fonte: aparato de Schmidt p. 1 (PDF 22): notas das linhas 1, 5 e 7; a da linha 7 fala do sinal usado para ⲙⲩⲥⲧⲏⲣⲓⲟⲛ.

**P24**

- Frase: 1:16 (PS1-N16), 1:3, 1:41, 1:43 (PS1-N31), 1:46, 1:51.
- O que está: a convenção ⲙⲛ̅ e ⲁⲩⲱ ⲙⲛ̅ e as partículas ⲙ̅ⲙⲁⲧⲉ, ⲣⲱ e ϭⲉ estão sem página de dicionário, na nota e na análise.
- O que proponho: acrescentar as páginas. Abri os quatro verbetes e todos sustentam a tradução.
- Motivo e fonte: Azevedo p. 50 / PDF 96, ⲙⲛ̅: "prep. with, together with ...; conj. and, joining nouns ...; sometimes ⲁⲩⲱ ⲙⲛ̅". Mesma página, ⲙ̅ⲙⲁⲧⲉ: "greatly, only". Azevedo p. 81 / PDF 127, ⲣⲱ: "enclitic particle; emphatic or explicative, often untranslatable: same, again ... indeed ... even". Azevedo p. 178 / PDF 224, ϭⲉ: "conj., then, therefore, for".

## Grupo C: sugestão de estilo ou de consistência

**P25**

- Frase: 1:7, 1:17, 1:21, 1:26 e as demais palavras gregas sem verbete.
- O que está: [?] em espaço (ⲭⲱⲣⲏⲙⲁ), assistentes (ⲡⲁⲣⲁⲥⲧⲁⲧⲏⲥ), emissões (ⲡⲣⲟⲃⲟⲗⲏ) e decanos (ⲇⲉⲕⲁⲛⲟⲥ), "por falta de verbete". Marcas (ⲭⲁⲣⲁⲅⲙⲏ), de tríplice poder (ⲧⲣⲓⲇⲩⲛⲁⲙⲓⲥ), não gerados (ⲁⲅⲉⲛⲛⲏⲧⲟⲥ), autogerados (ⲁⲩⲧⲟⲅⲉⲛⲏⲥ) e esferas (ⲥⲫⲁⲓⲣⲁ) também não têm verbete e não levam [?]. Além disso o [?] só aparece na primeira vez: "assistentes [?]" em 1:17 e "assistentes" em 1:37; "emissões [?]" em 1:21 e "emissões" em 1:29.
- O que proponho: escrever o critério numa nota (por exemplo: [?] quando o sentido vem só da raiz e pode ser outro; sem [?] quando a palavra é transparente) e dizer que a marca vale para todas as ocorrências do capítulo.
- Motivo e fonte: PS1-N09, N16, N17, N19, N21, N22, N23. Confirmei em imagem que faltam os verbetes: Azevedo p. 123 / PDF 169 (sem ⲭⲱⲣⲏⲙⲁ nem ⲭⲁⲣⲁⲅⲙⲏ), p. 71 / PDF 117 (sem ⲡⲁⲣⲁⲥⲧⲁⲧⲏⲥ), p. 74 / PDF 120 (sem ⲡⲣⲟⲃⲟⲗⲏ), p. 16 / PDF 62 (sem ⲇⲉⲕⲁⲛⲟⲥ), p. 93 / PDF 139 e p. 94 / PDF 140 (sem ⲥⲫⲁⲓⲣⲁ).

**P26**

- Frase: 1:34, 1:36 (améns) e 1:26 (decanos).
- O que está: "améns" e "decanos" são a própria palavra original em forma portuguesa. Não têm o sentido entre parênteses na primeira vez, como "éons" e "arcontes" têm, e ϩⲁⲙⲏⲛ não tem nota no `.md`.
- O que proponho: nota para ϩⲁⲙⲏⲛ com o verbete do Azevedo (ver P20) e decisão sobre o parêntese da F11 para os dois termos. Se a decisão não estiver coberta por DECISOES.md, é pergunta para Walber.
- Motivo e fonte: convenção do cabeçalho do `.md` (F11); Azevedo p. 3 / PDF 49.

**P27**

- Frase: 1:13, 1:16, 1:40, 1:43, 1:46, 1:51.
- O que está: "sobre" traduz ⲉⲧⲃⲉ (1:16, 1:40) e também ⲉ- depois de ⲙⲉⲉⲩⲉ (1:13, 1:46). E ⲉⲧⲃⲉ é "sobre" em 1:16 e 1:40 e "por causa de" em 1:43, 1:46 e 1:51.
- O que proponho: uma linha de nota registrando as duas coisas, pela regra de que a mesma palavra original tem a mesma tradução e de que a variação se justifica.
- Motivo e fonte: Schmidt p. 1, l. 15; p. 2, l. 2; p. 3, l. 15 e l. 20; p. 4, l. 2 e l. 9 (PDF 22 a 28). Não abri o verbete ⲉⲧⲃⲉ do Azevedo.

**P28**

- Frase: 1:3, 1:20 e as demais com ⲧⲱϣ e ⲧⲁⲝⲓⲥ.
- O que está: "ordenança" (ⲧⲱϣ) e "ordem" (ⲧⲁⲝⲓⲥ).
- O que proponho: uma linha de nota avisando que as duas palavras portuguesas parecem da mesma família e que os originais não têm relação entre si (uma é copta, a outra grega). Nenhuma mudança no texto.
- Motivo e fonte: Azevedo p. 110 / PDF 156 (ⲧⲱϣ) e p. 99 / PDF 145 (ⲧⲁⲝⲓⲥ: "order, arrangement, rank, post"); Abbott-Smith p. 439 / PDF 453 (τάξις). MacDermot separa "ordinance" e "rank".

**P29**

- Frase: 1:19.
- O que está: "dos três de tríplice poder".
- O que proponho: avaliar "dos três tríplices poderes" ou explicar em nota. ⲡϣⲟⲙⲛ̅ⲧ ⲛ̅ⲧⲣⲓⲇⲩⲛⲁⲙⲓⲥ tem a mesma forma de ⲡϯⲟⲩ ⲙ̅ⲡⲁⲣⲁⲥⲧⲁⲧⲏⲥ (os cinco assistentes) e ⲡϫⲟⲩⲧⲁϥⲧⲉ ⲛ̅ⲁϩⲟⲣⲁⲧⲟⲥ (os vinte e quatro invisíveis): número mais a coisa contada. "De tríplice poder" faz parecer uma qualidade dos três, e o "de" pode ser lido como genitivo.
- Motivo e fonte: Schmidt p. 2, l. 8 e l. 9 (PDF 24). Sugestão de estilo; a PS1-N19 já dá a formação da palavra.

**P30**

- Frase: 1:7 (PS1-N09) e 1:26 (PS1-N23).
- O que está: as notas param em "sem verbete".
- O que proponho: acrescentar o que a raiz dá, pela L089, sem tirar o [?]. Para ⲭⲱⲣⲏⲙⲁ: Azevedo p. 123 / PDF 169 tem ⲭⲱⲣⲁ: "land, country, region", e Strong 5561 (PDF 530) χώρα: "room, i.e. a space of territory". Para ⲇⲉⲕⲁⲛⲟⲥ: Strong 1176 (PDF 110) δέκα: "ten".
- Motivo e fonte: páginas acima; Strong pela camada de texto.

**P31**

- Frase: 1:4 (PS1-N05) e lista de termos.
- O que está: a nota lista as palavras gregas comuns traduzidas e deixa de fora guarda (ⲫⲩⲗⲁⲝ, 1:31), discípulos (ⲙⲁⲑⲏⲧⲏⲥ), salvador (ⲥⲱⲧⲏⲣ), anjos e arcanjos, encontrar-se (ⲁⲡⲁⲛⲧⲁ, 1:50), proceder (ⲡⲣⲟⲉⲗⲑⲉ, 1:44). "Guarda" também não está na lista de termos novos.
- O que proponho: completar a lista ou dizer que ela é só de exemplos.
- Motivo e fonte: linha copta de 1:2, 1:25, 1:26, 1:30, 1:31, 1:44, 1:50.

**P32**

- Frase: 1:42 e 1:44.
- O que está: ⲉⲣⲟⲟⲩ é "lhes" em 1:30 a 1:39 e "a eles" em 1:42. ⲛ̅ⲧⲁⲓ̈ⲉⲓ̅ ⲉⲃⲟⲗ é "que eu saí" em 1:10 e 1:45 e "saí", sem o pronome, em 1:44.
- O que proponho: igualar se couber, ou deixar como está. Não muda sentido.
- Motivo e fonte: Schmidt p. 3, l. 19 e l. 22 (PDF 26).

## Conferido sem proposta

- As 9 formas de trabalho da tabela de trocas: todas estão no impresso (PDF 22, 24, 26, 28, ampliado). Fora a linha de P14 e o motivo de P5 e P6, páginas e linhas da tabela conferem.
- Lista de diferenças, itens 1:5, 1:22, 1:30, 1:31 e 1:48: conferem com o texto e com o aparato (p. 1, nota da linha 5; p. 2, notas das linhas 12 e 23; p. 3, notas das linhas 1 e 2; p. 4, nota da linha 5).
- Fora P1, P2 e P22, não achei letra diferente entre a linha copta e o impresso nas quatro páginas.
- Cada ⲁⲩⲱ tem o seu e (26); ⲙⲛ̅ entre nomes é e, ⲁⲩⲱ ⲙⲛ̅ é e mais, em todas as ocorrências; ⲟⲩⲇⲉ é nem (8); ⲁⲗⲗⲁ é mas (4).
- Partículas e pronomes: ⲇⲉ (ora), ⲟⲛ (ainda), ⲣⲱ (mesmo), ϭⲉ (pois), ⲙ̅ⲙⲁⲧⲉ (somente, duas vezes), ⲛⲁⲩ e ⲉⲣⲟⲟⲩ, ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ, ⲛⲓⲙ: nenhum caiu.
- Formas verbais: perfeito, perfeito negativo, imperfeito com ⲡⲉ, circunstancial (falando, ensinando-lhes, dizendo), tempo segundo de 1:10 e 1:45, qualitativo ⲥⲏⲣ e ϣⲟⲟⲡ: pessoa, número e tempo conferem.
- Mesma palavra, mesma tradução: ϣⲟⲟⲡ (existir), ⲉⲓⲙⲉ (saber), ⲛⲟⲓ̈ (compreender), ⲙⲉⲉⲩⲉ (pensar), ⲥⲱⲣ ⲉⲃⲟⲗ (extensão, estender), ⲕⲱⲧⲉ ⲉ (rodear), ϩⲟⲩⲛ (interior), ⲉⲓ ⲉⲃⲟⲗ (sair), ⲧⲟⲡⲟⲥ (lugar), ⲧⲁⲝⲓⲥ (ordem), ⲛ̅ⲑⲉ (na maneira em que) contra ⲕⲁⲧⲁ ⲑⲉ (segundo a maneira em que). ⲟⲩⲛ̅ sozinho é há (1:12) e com ϣⲟⲟⲡ é existe (1:43, 1:51): coerente.
- Número: ϣⲁⲛⲧⲟⲡⲟⲥ plural (1:3, 1:4), ⲁϣ ⲛ̅ⲧⲟⲡⲟⲥ e ⲕⲉⲧⲟⲡⲟⲥ sem marca de número, no singular com nota (PS1-N27, N31).
- Verbetes pedidos, abertos em imagem, e o que as notas dizem deles confere: ⲧⲱϣ (p. 110), ϫⲱⲕ (p. 174), ⲥⲱⲣ (p. 95), ⲕⲱⲧⲉ (p. 38), ϩⲁⲧⲣⲉ, plural ϩⲁⲧⲣⲉⲉⲩ (p. 148), ⲁⲗⲟⲩ (p. 3), ⲉⲓⲛⲉ e ⲉⲓⲙⲉ (p. 26), ϩⲓⲣⲛ̅ (p. 154), ϩⲁⲉ e ϩⲁⲧⲉϩⲏ (p. 145 e p. 151), ⲁϣ e ⲁⲩⲱ ⲟⲛ (p. 8), ⲁⲡⲉ (p. 6), ⲧⲁⲝⲓⲥ (p. 99).
- Outros verbetes abertos e conferidos: ⲇⲉ (p. 16), ⲉⲡⲉⲥⲏⲧ (p. 20), ⲕⲁⲧⲁ (p. 31), ⲡⲩⲗⲏ (p. 74), ⲥⲱⲧⲏⲣ (p. 95), ⲟⲩⲟⲉⲓⲛ (p. 116), ⲭⲱⲣⲓⲥ (p. 123), ϣⲏⲛ (p. 132), ϣⲟⲣⲡ e o fim de ϣⲱⲡⲉ (p. 141), ϭⲣⲟⲟⲙⲡⲉ (p. 183). Abbott-Smith: καταπέτασμα (p. 237), τάξις (p. 439), χάραγμα (p. 479).
- Strong: os números e as glosas citados nas notas batem com a saída salva pelo tradutor; os onze que rodei de novo batem com o PDF.
- PS1-N32: a leitura interrogativa de ⲁϣ em 1:44 é a mesma de 1:34 a 1:40 e segue o Azevedo (p. 8 / PDF 54); o [?] está no lugar certo, e a descrição das traduções de apoio confere (MacDermot, PDF 27 e nota: "such and such places"; "Till: such and such a place").
- Afirmações sobre as traduções de apoio em PS1-N27, N28, N29, N31, N35: conferem com MacDermot (camada de texto) e com o inglês da fonte.
- Comparação final com MacDermot e com o inglês antigo da fonte, frase por frase: nenhuma omissão e nenhum erro grosseiro no português.
- PS1-N35: o único "até" para ϩⲉⲱⲥ ϣⲁϩⲟⲩⲛ ⲉ está explicado na nota; não proponho mudança.
- ϩⲟⲩⲛ como interior e Iesous: iguais ao que o GLOSSARIO.md registra do Evangelho de Tomé (linhas 2183 e 2165).
- Versão 6.2.0 do corpus: confere com o `FONTE.md`.

## Não conferido

- Petermann (1851) e a cópia do Marcion Project: não abertos. Fica sem resposta de onde vêm as diferenças entre a fonte digital e Schmidt, inclusive os colchetes de 1:18 (P6), o ⲛ̅ⲁϣ de 1:34 (P5) e o ponto de 1:26 (P1).
- Gramática copta: não há nenhuma em `03-dicionarios`. As leituras gramaticais de P6, P7, P9, P12 e P13 são minhas e ficam sem página.
- Strong: não reabri o PDF para os números que não estão na lista do começo deste arquivo.
- MacDermot: só a camada de texto do inglês; não conferi a imagem das páginas pares.
- Azevedo: não abri p. 102 / PDF 148 (ⲧⲏⲣ=), p. 163 / PDF 209 (ϩⲟⲩⲛ; a análise diz que a consulta é de outra sessão), p. 140 / PDF 186 (começo de ϣⲱⲡⲉ), nem os verbetes ⲛ̅ⲧⲉ, ⲉⲧⲃⲉ, ϣⲁ (aoristo), ⲙⲉⲉⲩⲉ, ⲧⲱⲟⲩⲛ, ⲛⲟϭ, ϫⲟⲉⲓⲥ, ⲥⲃⲱ.
- Lemas e etiquetas do `cap-001.tsv`: olhados só nas palavras de P12 e P13. De passagem vi dois erros da etiquetagem automática (ϩⲁⲧⲣⲉⲉⲩ dividido em três partes; ⲥⲏⲣ com o lema ⲥⲱⲧⲏⲣ), que não afetam a tradução.
- Traços por cima das letras: não comparei um por um; só registrei os casos de P1, P2 e P22.
- `ferramentas/leitura-fluida/` e o leitor do livro: não abertos.
