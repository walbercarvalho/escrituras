# Plano: 1 Enoque em ge'ez, edição de Dillmann 1851 (F90 a F92)

Página do plano: https://claude.ai/artifact/T6phitPsps8NJUcSUZHe8V (privada). Dados em plano/enoque-geez/dados.js; montagem com `montar_plano.py` do modelo em C:/Users/walbe/.claude/modelos/. Ao fim de cada etapa, atualizar os dados, montar, publicar o mesmo arquivo e atualizar este Markdown.

## Objetivo

Traduzir direto do ge'ez, em rascunho conferido, o 1 Enoque completo, os 108 capítulos da edição de Dillmann (1851), único texto completo do livro, com notas de variante onde mudam o sentido, leitor e balanço.

Pronto quando:

- os 108 capítulos estiverem traduzidos pelo método do AGENTS.md (análise, Leslau com página, conferência palavra por palavra, leitor independente por lote), com o estilo do capítulo 1 aprovado por Walber;
- cada versículo tiver a numeração da margem de Dillmann, cada letra em dúvida estiver conferida na imagem da edição (F37) e as 97 diferenças entre as duas digitações estiverem resolvidas;
- as variantes de Charles 1906, dos fragmentos gregos que ele imprime e dos rolos aramaicos de Qumran estiverem só em nota, quando mudam o sentido;
- glossário, REVISAO-PENDENTE, leitor do livro e estante estiverem gerados a cada lote, e DIARIO, PROGRESSO, LICOES e balanço escritos, com commit por lote.

## Escopo

Dentro: 1 Enoque 1 a 108 no ge'ez de Dillmann 1851 (texto digital de Jerabek e HaCohen, conferido nas imagens da edição, 158 páginas PDF); numeração dos versículos pela margem de Dillmann, com os números de 1 a 7 da LET também conferidos; notas de variante com Charles 1906 (aparato, grego de Panópolis e de Sincelo, latim) e com os fragmentos aramaicos de Qumran, onde o sentido muda, com remissão a 4Q201 nos capítulos 1 a 11; nomes e termos pelo GLOSSARIO.md, com as formas já fixadas em Jubileus e em 4Q201 quando o nome é o mesmo (F11 a F13, F58); leitor (F45) e estante no fim de cada lote.

Fora: o Livro dos Gigantes (F88, substituída pela F89), que volta para a fila; 2 Enoque e 3 Enoque, outras obras sem fonte na pasta; tradução do grego ou do aramaico como texto próprio; edições críticas modernas (Knibb 1978, Nickelsburg), com direitos reservados e fora da pasta; sistema de validação das dúvidas [?] (F28).

Fontes: CATALOGO.md, seção 11.

## Etapas

Estimativas de ordem de grandeza, tiradas de Jubileus em ge'ez (07 a 09/12/2026) e de 4Q201. Etapas 3 e 4 feitas em 10/12/2026. Etapas 5 a 8 feitas em 10 e 11/12/2026; etapa 9 em 12/12/2026; etapa 10 em 13/12/2026; etapa 11 em 14 e 15/12/2026; etapas 12 e 13 em 15/12/2026. Etapa 13b (variantes de Charles 1906, achadas fora das notas no balanço) feita em 15/12/2026. Etapa 14 feita em 15/12/2026: livro aprovado por Walber (F108). Plano concluído.

| Nº | Etapa | Quem | Previsto | Real | Tokens | Modelo | Estado |
|---|---|---|---|---|---|---|---|
| 0 | Livro escolhido (F88 a F90) | os dois | sem previsão | ~10 min | não medido | Opus 5.5 | feita |
| 1 | Fontes baixadas e comparadas (F91, F92) | Claude | sem previsão | ~40 min (aprox.) | ~200 mil | Opus 5.5 | feita |
| 2 | Plano em etapas | Claude | 20 min | ~20 min (aprox.) | 60–100 mil | Opus 5.5 | feita |
| 3 | Numerar os versículos pela margem de Dillmann e preparar o arquivo de trabalho, um versículo por linha | Claude | 2 h 30 | ~1 h 15, aproximado | 0,6–1 milhão | Sonnet 5.5 (feito) | feita: 1060 versículos em _trabalho/fonte, um por linha; junção igual a HaCohen letra por letra; 28 cortes e 4 cabeçalhos fixados na imagem; nenhuma margem ilegível; Charles com o mesmo total e contagem diferente em 6 e 28 (_trabalho/tabela-versiculos.md) |
| 4 | Conferir na imagem de Dillmann as 97 diferenças entre HaCohen e a LET (em paralelo à 3) | Claude | 45 min | ~1 h 15, aproximado | 150–250 mil | Opus 5.5 (feito) | feita: 85 com a LET, 10 com HaCohen, 1 com nenhuma, 1 dúvida (registro em _trabalho/diferencas) |
| 5 | Capítulo 1: análise, Leslau, tradução, conferência, variantes e 4Q201 em nota | Claude | 1 h | ~55 min, aproximado | 200–350 mil | Opus 5.5 (Fable 5.2 no leitor) | feita: 9 versículos em enoque-01.md, 12 notas, 3 dúvidas [?], 1 troca F37 |
| 6 | Walber ajusta o estilo do capítulo 1 | Walber | 15 min | ~5 min | | | feita: estilo aprovado (F94) |
| 7 | Livro dos Vigilantes, 2 a 36, sete lotes, com leitor independente e leitor do livro por lote | Claude | 5 h | ~5 h, aproximado | não medido | Opus 5.5 (Fable 5.2 no leitor) | feita: 238 versículos em enoque-02.md a enoque-36.md, sete lotes com commit (82cd88f a 0e4fe1c), leitor independente em todos, 45 trocas F37 (X03 a X47), 31 marcas [?] no livro em REVISAO-PENDENTE |
| 8 | Livro das Parábolas, 37 a 71, sete lotes | Claude | 5 h | ~10 h, aproximado (11/12 09:42 a 23:30, menos a pausa do limite de uso) | não medido | Opus 5.5 (Fable 5.2 no leitor) | feita: 295 versículos em enoque-37.md a enoque-71.md, sete lotes com commit (83c94aa a d5721fe), leitor independente em todos, 35 trocas F37 (X48 a X82), 21 marcas [?] em REVISAO-PENDENTE; títulos decididos por Walber em F95 a F98 |
| 9 | Livro astronômico, 72 a 82, três lotes | Claude | 2 h 30 | ~1 h 35, aproximado (12/12 07:00 a 08:35) | não medido | Opus 5.5 (Fable 5.2 no leitor) | feita: 154 versículos em enoque-72.md a enoque-82.md, três lotes com commit (fa6f6ef, 55503b4, 32388ee), leitor independente em todos (112 propostas), 40 trocas F37 (X83 a X122), 7 marcas [?] em REVISAO-PENDENTE, 22 nomes novos |
| 10 | Livro dos Sonhos, 83 a 90, dois lotes | Claude | 2 h 30 | ~2 h 10, aproximado (13/12 00:07 a 02:15) | não medido | Opus 5.5 (Fable 5.2 e Sonnet 5.5 no leitor) | feita: 159 versículos em enoque-83.md a enoque-90.md, dois lotes com commit (a0625fc, 0798a4a), leitor independente em todos (54 propostas), 22 trocas F37 (X123 a X144), 5 marcas [?] em 4 entradas de REVISAO-PENDENTE, decisões F103 a F105 |
| 11 | Epístola de Enoque e final, 91 a 108, quatro lotes | Claude | 3 h | ~3 h, aproximado (14/12 21:00 a 22:15 e 15/12 02:55 a 04:50, menos a pausa do limite de uso) | não medido | Opus 5.5 (Fable 5.2 no leitor) | feita: 205 versículos em enoque-91.md a enoque-108.md, quatro lotes com commit (3d5229b, f9365b1, c5283b3, 213abee), leitor independente em todos (75 propostas, 71 aceitas), 34 trocas F37 (X145 a X178), releitura inteira do 108 pela F37, 8 marcas [?] em REVISAO-PENDENTE; geradores dos leitores corrigidos (capítulos 100 a 104 tinham ficado de fora) |
| 12 | Conferência final: regras de forma (F11, F13, F58) por script e correspondência entre dados, Markdown, estudo e leitor | Claude | 45 min | ~30 min, aproximado (15/12) | não medido | Opus 5.5 (feito) | feita: 58 glosas de nome na primeira ocorrência do livro (F94), Teguhan restaurado em 4 versículos, Matusala, Siol e Abel na tabela do leitor; F58 sem divergência; 1060 versículos iguais em dados, Markdown, estudo e leitor; 68 dúvidas, todas em REVISAO-PENDENTE (relatório em _trabalho/conferencia-final) |
| 13 | Balanço, lições, registros e commit | Claude | 45 min | ~25 min, aproximado (15/12) | não medido | Opus 5.5 (feito) | feita: balanco.md; achado: variantes de Charles 1906 fora das notas |
| 13b | Variantes de Charles 1906 (F106, F107): aparato etíope dos 108 capítulos, grego de 1 a 32 e latim de 106, uma nota por capítulo | Claude | 10 a 15 h | ~7 h, aproximado (15/12, das 11 às 23 h, com duas paradas por limite de uso) | não medido | Opus 5.5 (Fable 5.2 nos leitores; Opus 5.5 nos conferentes) | feita: 107 notas de Charles, 563 propostas (336 aceitas, 220 corrigidas, 7 recusadas); 90:11 corrigido (X179) |
| 14 | Aprovação de Walber | Walber | ~30 min de leitura | não medido (15/12) | | | feita: livro aprovado (F108) |

## Ferramentas

- Python 3.14 com PyMuPDF (.etapa0-deps): extração, imagens das páginas, contagens e geração. Ge'ez só por script em UTF-8.
- Dillmann 1851 em imagem e em texto digital (HaCohen e LET), em 01-fontes/geez-enoque: texto-base, numeração e conferência de cada letra.
- Charles 1906 em imagem, em 01-fontes/geez-enoque: variantes dos manuscritos etíopes e fragmentos grego e latino.
- Leslau 1987 (01-fontes/jubileus-diversos): dicionário de ge'ez do projeto, já usado em Jubileus.
- Study Edition e Milik (01-fontes/mar-morto): paralelos aramaicos; só a letra conservada conta (L102).
- Gerador do leitor (ferramentas/leitura-fluida) e o gerador do HTML de estudo de Jubileus como base.
- Subagentes: leitor independente de cada lote, noutro modelo.
- Dillmann, Lexicon linguae aethiopicae (1865), em 03-dicionarios, baixado pela F93: ao lado do Leslau, citado por coluna e página PDF.

## Mudanças

- 15/12/2026, Walber, F108: 1 Enoque em ge'ez aprovado (texto, termos e nomes). Impacto: plano concluído; as dúvidas [?] seguem para a revisão futura (F28).
- 15/12/2026, Walber: agentes um de cada vez, depois de duas paradas por limite de uso com agentes em paralelo na etapa 13b. Impacto: lotes em série; a etapa terminou no mesmo dia.
- 15/12/2026, Walber, F106 e F107: etapa 13b, variantes de Charles 1906 no livro todo, antes da aprovação. Impacto: 10 a 15 h a mais; o balanço será atualizado no fim dela.
- 15/12/2026, Claude, etapa 13: o balanço mostrou que o aparato de Charles 1906 e os fragmentos grego e latino não entraram nas notas, como o plano previa. Impacto: item 3 do pronto quando em aberto; Walber decide se vira etapa própria.
- 15/12/2026, Claude, etapa 11: os geradores dos leitores procuravam só pastas de capítulo de dois dígitos; os capítulos 100 a 104 tinham ficado fora dos leitores no lote 3. Impacto: padrão e ordem corrigidos no lote 4; os leitores têm os 108 capítulos.
- 14/12/2026, Walber: limite de uso no meio do lote 1 da etapa 11. Impacto: pausa de cerca de 4 h 40; o trabalho continuou do ponto em que parou.
- 13/12/2026, Claude, etapa 10: o Fable 5.2 atingiu o limite de uso no meio do leitor independente do lote 2; os capítulos 89 e 90 foram lidos pelo Sonnet 5.5, com o mesmo brief. Impacto: o leitor continuou independente; o diário registra o modelo de cada parte.
- 11/12/2026, Walber, F95 a F98: Filho do Homem para ወልደ ሰብእ, ብእሲ e እጓለ እመሕያው; Filho da Mulher em 62:5; filho do homem em minúsculas em 60:10. Impacto: título fixo no livro; notas de lotes prontos refeitas.
- 10/12/2026, Walber, F89 e F90: troca do Livro dos Gigantes por 1 Enoque antigo e completo, em ge'ez. Impacto: o livro inteiro, 108 capítulos, em vez de fragmentos.
- 10/12/2026, Walber, F92: versão LET baixada para a numeração dos versículos. Impacto: a LET só numera 1 a 7; os capítulos 8 a 108 ficam para a etapa 3.

- 10/12/2026, Walber, F93: Lexicon de Dillmann baixado. Impacto: segundo dicionário de ge'ez nas etapas de tradução.

## Lições

- 15/12/2026, etapa 13b: aparato de outra edição acha erro de transcrição que a leitura do impresso deixou passar (L134, 90:11, X179); leitura de aparato em imagem precisa de conferente que reabra a página (L135, 220 de 563 propostas corrigidas).

- 15/12/2026, etapa 12: regra de apresentação do livro se confere por lote (L131, 55 nomes sem a glosa da F94); nome fora da tabela do leitor passa sem forma portuguesa (L132, Matusala, Siol, Abel; Teguhan virou Vigilantes em 4 versículos); Markdown se remonta quando os dados mudam depois (L133, enoque-41.md).

- 15/12/2026, etapa 11: o leitor do livro se confere pela contagem de capítulos e versículos (L125); "o dicionário não registra" só depois do verbete inteiro em imagem (L126); cada tradução se confere contra o glossário antes do leitor (L127); locução fixa também deriva (L128); HaCohen lê ቡ como ብ, 13 das 34 trocas (L129); identificador de troca se copia do registro (L130).

- 13/12/2026, etapa 10: leitura do aparato usada contra o corpo também se amplia e se compara (L120, X131 retirada e restaurada); no gerúndio, o sufixo marca o sujeito (L121); frase ge'ez de nota se confere contra o próprio capítulo (L122); sufixo antecipado cai mais em nome antes de ለ (L123); leitor com brief próprio troca de modelo sem perder o lote (L124).

- 12/12/2026, etapa 9: variante do aparato que parece igual ao texto se compara letra a letra na mesma página (L116); sufixo plural não faz o nome plural (L117); afirmação gramatical de uma nota se testa contra outro caso do livro (L118); consulta casada por pedaço de raiz cita o verbete errado (L119).

- 11/12/2026, etapa 8: verbo fixado no glossário também deriva entre lotes; conferir os verbos, e não só os nomes, antes do rascunho (L112). O ge'ez citado nas notas se confere contra a fonte por script antes do leitor (L113). Título com várias formas se pergunta cedo, uma forma por vez (L114). Lema do aparato leva a posição que o aparato dá, e numeral se lê a 12x (L115).

- 11/12/2026, etapa 7: letra parecida se decide comparando com outra ocorrência na mesma página; ራ e ሬ não se separam no tipo de Dillmann, e a forma recebida fica (L106). HaCohen parte palavras com ፡ e desloca separadores (X36 a X38, X41, X46, X47; L107). Leslau se acha pelo sentido inglês na camada de texto e se cita pela imagem (L108). O leitor independente acha sobretudo ወ caído, singular lido como plural, sufixo antecipado e lema do aparato (L109). A margem de Dillmann manda na numeração (L110). ሰሜን segue sul [?] (L111).

- 10/12, cap. 1: variante do aparato se lê ampliada. A nota dava a variante ADE de 1:2 como igual ao impresso; a imagem a 6x mostra ኡ (plural). Mudou: cada forma do aparato que parecer igual ao texto é ampliada antes da nota.

- 10/12/2026: duas transcrições que concordam não provam a leitura. Na etapa 4 apareceram erros comuns a HaCohen e LET (40:2: as duas têm ርኢኢኩ; a impressão e o aparato trazem ርኢኩ), que a comparação não acusa. Cada capítulo continua a ser lido contra a imagem de Dillmann antes da tradução.
- 10/12/2026: conferir a fonte antes de contar com ela. A LET parecia trazer a numeração dos versículos, mas só os capítulos 1 a 7 têm números (e a divisão nem sempre é a da margem de Dillmann: na etapa 3, 20 das 41 marcas coincidiram; no capítulo 5 a LET subdivide 6 e 7, não salta de 5 para 8). A comparação também mostrou 97 diferenças de letra entre duas digitações do mesmo Jerabek. A numeração virou a etapa 3 e as diferenças, a etapa 4.
- 10/12/2026: numerar pela imagem com prova por script (L105). Os 1060 cortes saíram de um alinhamento entre as palavras impressas e as de HaCohen, cada um visto em mosaico; 28 cortes e 4 cabeçalhos foram fixados à mão. A lista dos versículos que não terminam em ። ainda achou um corte adiantado (93:13). A contagem de Charles pelo OCR só guiou; a imagem decidiu.
