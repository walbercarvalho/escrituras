# Pistis Sophia, capítulo 1: conferência

Data: 24/12/2026. Registro dos passos 5, 7 e 8 do método (AGENTS.md). O que foi lido em imagem e o que foi lido por camada de texto está dito em cada item.

## 1. Texto copta contra o impresso (antes da tradução)

- Fonte digital (51 frases, 397 palavras e 32 sinais de pontuação) lida contra Schmidt p. 1 a 4 (PDF 22, 24, 26 e 28 da Brill, em imagem), palavra por palavra, com o aparato de cada página.
- Todas as palavras da fonte estão no impresso, na mesma ordem. Diferenças de letra ou de sinal: 10 viraram troca registrada (F37), depois de ampliar a linha a 400 dpi e olhar o aparato; as demais estão na lista de diferenças da versão de estudo.
- Passo 3 da F37 (procurar a forma recebida no dicionário): não se aplica às trocas de artigo, de preposição e de sinal; para ⲙⲁⲑⲏⲑⲏⲥ (1:18) o verbete do Azevedo não foi aberto, e a troca se apoia no impresso e nas outras oito ocorrências do capítulo.
- Não aberto: Petermann (1851) e a cópia do Marcion Project. Fica sem resposta de onde vêm as diferenças, inclusive os colchetes de 1:18 e o ⲛ̅ⲁϣ de 1:34.

## 2. Releitura do português contra o copta (passo 5)

Conferência mecânica (montar.py), sobre a linha copta já com as trocas:

| O que | Copta | Português |
|---|---|---|
| ⲁⲩⲱ contra e | 26 | 41 (os 15 a mais são de ⲙⲛ̅ entre nomes) |
| ⲟⲩⲇⲉ contra nem | 8 | 8 |
| ⲁⲗⲗⲁ contra mas | 4 | 4 |
| frases sem português ou sem análise | 0 | |
| travessão longo | 0 | |

Conferência frase a frase, por leitura: cada ⲁⲩⲱ com o seu e, inclusive no começo de frase e depois da oração de tempo de 1:1-2; ⲙⲛ̅ entre nomes como e e ⲁⲩⲱ ⲙⲛ̅ como e mais; partículas ⲇⲉ (ora), ⲟⲛ (ainda), ⲣⲱ (mesmo), ϭⲉ (pois), ⲙ̅ⲙⲁⲧⲉ (somente, duas vezes); pronomes ⲛⲁⲩ e ⲉⲣⲟⲟⲩ; ⲧⲏⲣϥ̅ e ⲧⲏⲣⲟⲩ; pessoa, número e tempo de cada verbo; palavras acrescentadas entre colchetes.

## 3. Comparação com as traduções de apoio (passo 7)

Só depois do português pronto. Apoios: a tradução inglesa antiga que vem na fonte digital e a de MacDermot (PDF 23, 25, 27 e 29, camada de texto).

- Omissão no português: nenhuma.
- Erro meu corrigido: 1:37, 1:38 e 1:40 estavam com de que lugar; ϩⲛ̅ sem ⲉⲃⲟⲗ é em, e ficou em que lugar (PS1-N28).
- 1:19 passou a e dos três ... e dos vinte e quatro (continuação do genitivo; PS1-N19).
- Diferenças de leitura mantidas, com nota: lugar no singular em 1:34 e 1:43 (PS1-N27, N31); simplesmente em 1:41 (PS1-N29); a leitura interrogativa de 1:44, com [?] (PS1-N32); ⲧⲏⲣⲟⲩ com os que em 1:49-50 (PS1-N35).

## 4. Leitor independente (passo 8, L088)

Um agente, sem a conversa, releu as 51 frases contra a fonte e a imagem e escreveu 32 propostas em pistis-sophia-001-leitor-independente.md (3 de texto, 21 de nota ou análise, 8 de estilo). Não achou palavra pulada, palavra acrescentada sem aviso, frase fundida nem forma verbal errada. Cada proposta foi conferida antes de entrar.

| Proposta | Conferência | Resultado |
|---|---|---|
| P1, ponto sobre o ⲛ de ⲛ̅ⲧⲉ em 1:26 | Schmidt p. 2, l. 17, recorte ampliado: traço comum; fonte digital com U+0307 (script) | Aceita: troca registrada |
| P2, traço sobre ϫ em 1:16 | Schmidt p. 2, l. 2, recorte ampliado: ϫⲉ sem traço | Aceita: lista de diferenças |
| P3, artigo sem colchete em 1:32 | Linha copta: ⲛ̅ⲥⲱⲧⲏⲣ sem artigo | Aceita: d[o] salvador gêmeo |
| P4, ἁπλῶς está nos dicionários | Abbott-Smith p. 47 / PDF 61 e Azevedo p. 147 / PDF 193, em imagem | Aceita: nota PS1-N29 refeita; a pendência some |
| P5, nota 7 do aparato não é da linha de 1:34 | Aparato da p. 3 e linhas 6 e 7, em imagem | Aceita: motivo da troca e PS1-N27 refeitos |
| P6, a troca de 1:18 tira um ⲛ̅ | Schmidt p. 2, l. 8, em imagem; fonte digital por script | Aceita: tabela e PS1-N18 refeitas |
| P7, das portas é leitura de MacDermot | Aparato da p. 3 (supply ⲙ̅ⲡⲩⲗⲏ) em imagem; MacDermot por camada de texto | Aceita: PS1-N25 |
| P8, corte entre 1:19 e 1:20 | Schmidt p. 2, l. 8 a 10, em imagem: ⲙⲛ̅ em toda a lista | Aceita: PS1-N19 diz o corte e a outra leitura |
| P9, ⲕⲉ em 1:36 | Azevedo p. 32 / PDF 78, em imagem | Aceita: nota nova PS1-N37 |
| P10, feminino plural em 1:40 | Linha copta | Aceita: PS1-N28 |
| P11, 1:42 na lista de PS1-N11 | Script: 1:42 tem ϫⲟⲟⲥ e não tem ϫⲉ | Aceita |
| P12, o ⲉ de ⲉϣⲁϥ | Aparato da p. 4, nota da linha 5, em imagem | Aceita como dúvida de análise: PS1-N33 e REVISAO-PENDENTE; texto sem mudança |
| P13, ⲉⲛⲉⲙ̅ⲡⲉ e ⲛⲉⲙ̅ⲡϥ̅ | Script: ⲉⲛⲉⲙ̅ⲡ sem ⲡⲉ em 1:18, 1:28, 1:37, 1:44; ⲛⲉⲙ̅ⲡ com ⲡⲉ em 1:30 a 1:32, 1:34, 1:35, 1:38, 1:39, 1:42 | Aceita: PS1-N18 e análise |
| P14, linha 4 e não 3 | Schmidt p. 2, l. 3 e 4, em imagem | Aceita |
| P15, marcas de coluna | Schmidt p. 1, l. 12, e p. 2, l. 18, em imagem; a marca de ⲁ b vem depois do primeiro ⲡⲉ de 1:11, não do último | Aceita, com essa correção |
| P16, 911 não são palavras | Script: 429 grupos escritos, 32 de pontuação, 397 palavras | Aceita: cabeçalho |
| P17, estado | | Aceita: o estado diz que as propostas foram conferidas |
| P18, registros | | Feito neste lote: GLOSSARIO.md e REVISAO-PENDENTE.md |
| P19, ⲫⲟⲩⲛ em 1:43 | Script | Aceita: PS1-N06 |
| P20, glosa de ⲁⲙⲏⲛ | Azevedo p. 3 / PDF 49, em imagem | Aceita: análise e nota nova PS1-N38 |
| P21, resto da nota 8 do aparato | Aparato da p. 2, em imagem | Aceita: PS1-N19 |
| P22, pontos, apóstrofos, divisão | Vistos em imagem: pontos de 1:14 e 1:26, apóstrofos de 1:10 e 1:34. Os demais ficam atribuídos ao leitor | Aceita: lista de diferenças |
| P23, nota da linha 7 | Aparato numerado pela linha | Aceita |
| P24, páginas de ⲙⲛ̅, ⲙ̅ⲙⲁⲧⲉ, ⲣⲱ, ϭⲉ | Azevedo p. 50 / PDF 96, p. 81 / PDF 127, p. 178 / PDF 224, em imagem | Aceita |
| P25, critério do [?] | | Aceita: critério escrito na PS1-N09 |
| P26, améns e decanos sem parênteses | F11 não decide o caso | Nota PS1-N38; ponto levado a Walber no ajuste de estilo |
| P27, ⲉⲧⲃⲉ com duas traduções | Azevedo p. 21 / PDF 67, em imagem | Aceita: PS1-N31 |
| P28, ordenança e ordem | | Aceita: nota nova PS1-N39 |
| P29, de tríplice poder | | Explicado na PS1-N19; texto mantido |
| P30, raízes de χώρημα e δεκανός | Azevedo p. 123 / PDF 169 em imagem; Strong 5561 e 1176 por camada de texto | Aceita: PS1-N09 e PS1-N23; os [?] ficam |
| P31, lista de palavras gregas traduzidas | | Aceita: PS1-N05 e lista de termos (guarda) |
| P32, lhes e a eles; eu saí | | Aceita em 1:44 (eu saí); 1:42 mantido, com a razão na PS1-N30 |

Depois das mudanças o capítulo foi remontado (montar.py: 51 frases, 10 trocas, 39 notas, 0 avisos) e os leitores gerados de novo.

## 5. O que não foi conferido

- Petermann (1851) e a cópia do Marcion Project.
- Gramática copta: não havia nenhuma na pasta no fechamento do capítulo. Tempo segundo, ⲉ antes do aoristo e ⲉⲛⲉⲙ̅ⲡⲉ foram conferidos depois (seção 7, Steindorff, F123); ⲙ̅ⲡⲩⲗⲏ e ⲛ̅ⲛ̅ⲁϩⲟⲣⲁⲧⲟⲥ continuam sem página.
- Léxico grego fora do Novo Testamento: faltava no fechamento do capítulo; resolvido na seção 6 (LSJ, F120).
- Azevedo: verbetes ⲧⲱⲟⲩⲛ, ⲙⲉⲉⲩⲉ, ⲛⲟϭ, ϫⲟⲉⲓⲥ, ⲥⲃⲱ e o começo de ϣⲱⲡⲉ (p. 140) não abertos; ϩⲟⲩⲛ e ⲧⲏⲣ= são consultas da sessão do Evangelho de Tomé, não reabertas.
- Strong: lido só pela camada de texto do PDF.
- Traços por cima das letras: não comparados um a um.

## 6. Consulta ao LSJ depois da aprovação do estilo (24/12/2026)

Walber autorizou o download do léxico Liddell-Scott-Jones do Perseus (F120). Os 27 arquivos foram baixados para 03-dicionarios/lsj-perseus/ e o tamanho de cada um conferido contra a lista do repositório (283.628.944 bytes). Busca por ferramentas/lsj_achar.py, que ignora acentos; o texto de cada verbete foi lido inteiro no arquivo de saída.

| Palavra | Verbete do LSJ (arquivo, identificador) | O que o verbete dá | Efeito |
|---|---|---|---|
| χώρημα | 25, n115202 | space, room; cavity; receptacle | espaço fica; [?] retirado em 1:7; PS1-N09 |
| παραστάτης | 17, n78808 | one who stands by or near; comrade; assistant, supporter | assistentes fica; [?] retirado em 1:17; PS1-N17 |
| προβολή | 17, n86845 | putting forward; putting forth; projection; thing held before one | o uso do texto não está no verbete; [?] fica em 1:21; PS1-N21 |
| δεκανός | 4, n23854 | decurio; police officer in Egypt; na astrologia, decans | decanos fica; [?] retirado em 1:26; PS1-N23 |
| τριδύναμις | não achado; τριδύναμος em 22, n104901 | of three powers or faculties | de tríplice poder fica; PS1-N19 |
| χαραγμή | 25, n113331; χάραγμα em 25, n113330 | χαραγμή: loaf, num papiro dos séculos V-VI; χάραγμα: any mark engraved, imprinted, or branded | marcas fica, pelo verbete de χάραγμα; ponto novo no REVISAO-PENDENTE.md, sem marca no texto; PS1-N16 |
| ἀγέννητος | 1, n460 | unbegotten, unborn; unoriginated | não gerados fica |
| αὐτογενής | 1, n17634 | self-produced | autogerados fica |
| σφαῖρα | 21, n101560 | ball; globe, sphere; hollow sphere, das esferas dos astros | esferas fica; PS1-N23 |
| ἁπλῶς | 1, n12227 | simply, plainly; absolutely; in a word; generally | simplesmente fica; em geral, das traduções de apoio, é sentido registrado; PS1-N29 |

Resultado: três marcas [?] retiradas (1:7, 1:17, 1:26); ficam duas (1:21 emissões, 1:44 De que lugar). Nenhuma palavra da tradução mudou. O capítulo foi remontado e os leitores gerados de novo.

Não conferido: o LSJ foi lido pelo texto digital do Perseus, não pela imagem do impresso; as citações de autores dentro dos verbetes não foram abertas.

## 7. Consulta à gramática de Steindorff depois da aprovação do estilo (24/12/2026)

Walber autorizou o download (F123). PDF em 03-dicionarios/steindorff-koptische-grammatik-1904/; folha de rosto vista em imagem (PDF 9); página impressa = PDF menos 26, conferido em três páginas (46, 143, 150). O texto extraído serviu só para achar as páginas; cada parágrafo citado foi lido na imagem da página, a 130 dpi.

| Ponto | Parágrafo e página | O que a gramática diz | Efeito |
|---|---|---|---|
| ⲉⲛⲉⲙ̅ⲡⲉ, ⲛⲉⲙ̅ⲡϥ̅ ... ⲡⲉ (1:18 e as outras) | § 319 e 320, p. 150 e 151 / PDF 176 e 177 | ⲛⲉ, com a variante ⲉⲛⲉ, na frente de ⲙ̅ⲡⲉ- e outros auxiliares, dá pretérito ou mais-que-perfeito; cita a frase 1:18 da Pistis Sophia com a tradução Jesus não tinha dito aos seus discípulos | não tinha dito confirmado; dúvida ps-1-45 fechada nesta parte; PS1-N18 |
| ⲉϣⲁϥϫⲟⲟⲥ (1:45), ⲉϣⲁⲣⲉ (1:49) | § 302, p. 144 / PDF 170; § 326, p. 153 / PDF 179; § 328, p. 154 / PDF 180 | ϣⲁϥ: ação habitual, no presente e mais raramente no passado; ⲉϣⲁⲣⲉ-: hábito em oração de circunstância, e também em frase independente (exemplo com ⲁⲗⲗⲁ, Mateus 5:15) | costumava dizer mantido; dúvida ps-1-45 fechada; PS1-N33 |
| ⲛ̅ⲧⲁⲓ̈ⲉⲓ̅ (1:10, 1:45), perfeito II | § 298 a 300, p. 143 / PDF 169 | forma ⲛ̅ⲧⲁ-; sentido de perfeito simples, em narração, com o exemplo ⲛ̅ⲧⲁⲓ̈ⲉⲓ, eu vim | diverge de foi ... que; texto mantido (F118); ponto ps-1-10 do REVISAO-PENDENTE.md, fechado por decisão de Walber: foi ... que no livro inteiro (F124); PS1-N12 |
| ⲡⲓ- em ⲡⲓϣⲟⲣⲡ̅ (1:7) | fim do § 95, p. 46 / PDF 72 | ⲡⲓ-, ϯ-, ⲛⲓ- usados muitas vezes como artigo, com sentido enfraquecido | confirma a PS1-N09 |
| ⲉⲧⲙ̅ⲙⲁⲩ | § 96, p. 46 / PDF 72 | aquele, com o nome; ao pé da letra, que [está] lá | confirma aquele |
| ⲁϣ (1:44) | § 97, p. 46 e 47 / PDF 72 e 73 | só interrogativo: quem? o quê? qual? | o [?] de 1:44 fica; PS1-N32 |

Não conferido: os demais parágrafos; o § 469 (perfeito II em perguntas) e os § 505 e seguintes (ⲉ na oração relativa), a que os parágrafos lidos remetem; ⲙ̅ⲡⲩⲗⲏ e ⲛ̅ⲛ̅ⲁϩⲟⲣⲁⲧⲟⲥ.
