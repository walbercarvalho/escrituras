# Catálogo da pasta Escrituras

Levantamento inicial feito em 05/12/2026. A pasta tinha 65 arquivos, perto de 3 GB, naquele levantamento. Abri e conferi 64 deles. O "Leningrad Codex - Photo.pdf" (748 MB) passou do limite de transferência e está identificado só pelo nome e pelo tamanho.

## 1. O que apareceu de importante

No levantamento inicial, não existia tradução em português salva na pasta. Até 06/12/2026 foram produzidos os rascunhos conferidos de 1QS I a XI, em 05-traducao/mar-morto/01-regra-da-comunidade/, somando 283 linhas textuais, mais dois espaços identificados como 7a e 7b em VII. Walber aprovou o estilo de I; as dúvidas filológicas permanecem assinaladas e estão discriminadas em PROGRESSO.md. O rascunho integral foi concluído; revisão filológica futura e aprovação integral pendentes. Os cinco arquivos "The Leningrad Codex - Walber Ed" contêm só o texto hebraico copiado do site tanach.us, em formatações diferentes. O que foi traduzido no ChatGPT ficou nas conversas de lá.

Os prompts antigos (GPT Tradutor v1 a v6) mandavam validar o hebraico no "Klein's Comprehensive Etymological Dictionary of the English Language". Esse é o dicionário de inglês do mesmo autor. O dicionário certo, "A Comprehensive Etymological Dictionary of the Hebrew Language", também está na pasta e passa a ser a referência.

O arquivo "coptict dictionary - English Simplified.pdf" é um dicionário boáirico (Hany Takla). Os textos de Nag Hammadi estão em saídico e licopolitano; o boáirico é outro dialeto e serve só como apoio. O dicionário saídico é o de Joaquim Azevedo.

O "Codex vaticanus nr. 3773 (codex vaticanus B)" é um comentário em alemão sobre um códice pictográfico mexicano pré-colombiano guardado no Vaticano. Não tem relação com o Codex Vaticanus bíblico.

Os prompts v4 a v6 citam um "Codex Sinaiticus - Walber Ed.docx" que não está na pasta.

Só o hebraico do Tanakh e os textos do Mar Morto têm texto digital confiável. O grego (Sinaiticus e Vaticanus) existe apenas como imagem de página, e o copta das edições de Nag Hammadi tem uma camada de OCR ilegível. Ver a seção 5.

## 2. Duplicados identificados no levantamento inicial

Etapa 0 executada em 05/12/2026: os 10 arquivos presentes cuja exclusão estava autorizada foram enviados à Lixeira. As versões v5 e v6 e o Klein _compressed já estavam ausentes. As tabelas abaixo preservam a identificação das redundâncias; os caminhos atuais dos arquivos mantidos estão na seção 7.

Idênticos byte a byte (conferidos por SHA-256):

| Manter | Cópia idêntica |
|---|---|
| 03-dicionarios/Ernest Klein - etymological dictionary of the hebrew language.pdf | a comprehensive etymological dictionary of the hebrew language ernest klein 1987.pdf |
| _arquivo-chatgpt/1 GPT Tradutor v4.txt | 1 GPT Tradutor v5.txt, 1 GPT Tradutor v6.txt |

Mesmo conteúdo em outro arquivo (não são idênticos byte a byte). Walber decidiu excluir os quatro primeiros itens da tabela e manter os três últimos:

| Arquivo | Redundante com | Observação |
|---|---|---|
| A comprehensive etymological dictionary of the hebrew language ernest klein_compressed.pdf | Ernest Klein (original) | mesmas 737 páginas, só recomprimido |
| The Leningrad Codex - Walber Ed 3.docx | Walber Ed 2.docx | corpo do documento idêntico; muda só um arquivo interno de configuração |
| The Leningrad Codex - Walber Ed 2.1.docx | Walber Ed 2.docx | texto idêntico |
| Leningrad Codex - 01 Genesis.pdf até 07 Judges.pdf (769 MB) | 01-fontes/hebraico-tanakh/Tanach.txt.zip | capturas de tela do texto do tanach.us em imagem, sem texto pesquisável |
| 01-fontes/hebraico-tanakh/Leningrad Codex - Hebrew.pdf | 01-fontes/hebraico-tanakh/Tanach.txt.zip | o mesmo texto UXLC em PDF |
| 01-fontes/hebraico-tanakh/Tanach.pdf.zip | 01-fontes/hebraico-tanakh/Tanach.txt.zip | o mesmo texto UXLC, um PDF por livro |
| The Leningrad Codex - Walber Ed.docx, Ed 2, Ed 4 | 01-fontes/hebraico-tanakh/Tanach.txt.zip | cópias do hebraico em Word, sem tradução |

## 3. Catálogo

### 3.1 Fontes primárias em hebraico e aramaico

| Arquivo | O que é | Estado para tradução |
|---|---|---|
| 01-fontes/hebraico-tanakh/Tanach.txt.zip | Unicode/XML Leningrad Codex (UXLC 2.5, build de 31/03/2026), 39 livros em .txt, um versículo por linha, com vogais e acentos. Licença livre para copiar. | Pronto. É o texto-base do Tanakh. |
| 01-fontes/hebraico-tanakh/Leningrad Codex.pdf | Westminster Leningrad Codex 4.5 (2009), 2.856 páginas. A camada de texto usa codificação própria e sai ilegível na extração. | Só leitura humana. |
| 01-fontes/hebraico-tanakh/Leningrad Codex - text.pdf | Fac-símile fotográfico do Códice de Leningrado (manuscrito de 1008/1009), 988 páginas, Internet Archive. | Conferência visual. |
| 01-fontes/hebraico-tanakh/Leningrad Codex - Photo.pdf | Não aberto (748 MB). Pelo nome, o fac-símile em resolução maior. | A conferir. |
| 01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf | García Martínez e Tigchelaar, Brill 1999, 1.386 páginas, os dois volumes. Hebraico e aramaico em texto digital, com inglês na página ao lado. Só manuscritos não bíblicos. | Pronto. Texto-base do Mar Morto. Edição com direitos reservados. |
| 01-fontes/mar-morto/MILIK_Enoch-in-Aramaic-Qumran-Cave-4.pdf | J. T. Milik, The Books of Enoch: Aramaic Fragments of Qumrân Cave 4, Oxford 1976, 487 páginas. | Fragmentos aramaicos de 1 Enoque. OCR fraco no aramaico e no grego. |

### 3.2 Fontes primárias em grego

| Arquivo | O que é | Estado para tradução |
|---|---|---|
| 01-fontes/grego-sinaiticus/Constantinus Tischdendorf (ed.), Bibliorum Codex Sinaiticus. Vol. Primum. Prolegomena, Commentarius, Tabulae(crop).pdf | Prolegômenos, comentário e pranchas, em latim. 181 páginas. | Referência. |
| 01-fontes/grego-sinaiticus/Constantinus Tischdendorf (ed.), Bibliorum Codex Sinaiticus. Vol. Alterum. Veteris Testamenti Pars Prior(crop).pdf | Antigo Testamento grego, primeira parte. 185 páginas. | Só imagem. |
| 01-fontes/grego-sinaiticus/Constantinus Tischdendorf (ed.), Bibliorum Codex Sinaiticus. Vol. Tertium. Veteris Testamenti Pars Posterior(crop).pdf | Antigo Testamento grego, segunda parte. 235 páginas. | Só imagem. |
| 01-fontes/grego-sinaiticus/Constantinus Tischdendorf (ed.), Bibliorum Codex Sinaiticus. Vol. Quartum. Novum Testamentum cum Barnaba et Pastore(crop).pdf | Novo Testamento, Epístola de Barnabé e Pastor de Hermas. 307 páginas. | Só imagem. |
| 01-fontes/grego-vaticanus/Codex Vaticanus.pdf | Edição Vercellone e Cozza (1868, reimpressão de 1982), volume do Novo Testamento, de Mateus a Hebreus 9:14. 285 páginas. | Só imagem. |
| 01-fontes/grego-sinaiticus/Full Collation of the Codex Sinaiticus with New Testament (1864).pdf | Scrivener: lista das diferenças entre o Sinaiticus e o Texto Recebido. 269 páginas. | Apoio para notas de variantes. |
| 01-fontes/grego-outros/Chadwick H. - The Sentences of Sextus.pdf | Edição de 1959 com o texto grego e a versão latina de Rufino. 207 páginas. | Texto grego com OCR a conferir. |

Os quatro volumes do Sinaiticus são a edição tipográfica de Tischendorf (1862), que imita as letras unciais do manuscrito do século IV. Os arquivos vêm da Biblioteca Nacional de España. Agora estão em 01-fontes/grego-sinaiticus/.

### 3.3 Fontes primárias em copta

Todas trazem o texto copta e a tradução inglesa. O inglês sai limpo na extração; o copta sai ilegível e precisa ser lido da imagem da página ou obtido em edição digital.

| Arquivo (em 01-fontes/copta-nag-hammadi, salvo indicação) | Conteúdo |
|---|---|
| Nag Hammadi Codex I (The Jung Codex), vol. I (textos) e vol. II (notas) | Oração do Apóstolo Paulo, Apócrifo de Tiago, Evangelho da Verdade, Tratado sobre a Ressurreição, Tratado Tripartite |
| Nag Hammadi Codex II,2-7, vol. I | Evangelho de Tomé, Evangelho de Filipe, Hipóstase dos Arcontes. O Tomé tem também copta digital em 01-fontes/copta-nag-hammadi/coptic-scriptorium-tome/ (F112) |
| Nag Hammadi Codex II,2-7, vol. II | Sobre a Origem do Mundo, Exegese da Alma, Livro de Tomé o Atleta |
| Nag Hammadi Codices III,2 and IV,2 | Evangelho dos Egípcios |
| Nag Hammadi Codices III,3-4 and V,1 | Eugnostos e Sofia de Jesus Cristo |
| Nag Hammadi Codex III,5 | Diálogo do Salvador |
| The Coptic Apocalypse of Peter (NHC VII,3) | Apocalipse de Pedro copta, edição Havelaar |
| Nag Hammadi Codex VIII | Zostriano, Carta de Pedro a Filipe |
| Nag Hammadi Codices IX and X | Melquisedeque, Pensamento de Norea, Testemunho da Verdade, Marsanes |
| Nag Hammadi Codices XI, XII, XIII | Interpretação do Conhecimento, Exposição Valentiniana, Alógenes, Hipsifrone, Sentenças de Sexto (copta), Protenoia Trimórfica |
| 01-fontes/copta-outros/Pistis Sophia.pdf | Códice Askew, texto de Schmidt com tradução de MacDermot, 826 páginas |
| 01-fontes/copta-outros/coptic-scriptorium-pistis-sophia/ | Pistis Sophia, texto copta digital: Coptic SCRIPTORIUM sobre o texto do Projeto Marcion (edição de Petermann, 1851), livros 1 a 4 e pós-escrito, 148 capítulos, 28 arquivos TEI XML, 119.506 palavras, CC-BY 4.0; baixado em 24/12/2026 (F114); origem, conferência de amostra e limites em FONTE.md |
| 01-fontes/copta-outros/The Books of Jeu and the Untitled Text in the Bruce Codex.pdf | Códice Bruce, mesma série, 371 páginas |

Faltam na coleção os volumes dos códices IV, V (restante), VI e VII (restante), além do Apócrifo de João (II,1).

### 3.4 Traduções de apoio (em inglês)

| Arquivo | O que é |
|---|---|
| 02-apoio-ingles/The-Holy-Bible-King-James-Version.pdf | KJV, 742 páginas |
| 02-apoio-ingles/Books Of Enoch - Complete.pdf | 1 Enoque, 2 Enoque e 3 Enoque, compilação de 2010, 119 páginas |
| 02-apoio-ingles/The Complete Book of Enoch, Standard English Version - Jay Winter.pdf | 1 Enoque, tradução de 2015 |
| 02-apoio-ingles/The-book-of-Enoch- notes.pdf | 1 Enoque, tradução de George Schodde a partir do etíope, 1882, com introdução e notas |
| 02-apoio-ingles/Book-of-Jubilees-from-the-Ethiophic-by-Geo-Shodde.pdf | Jubileus, tradução de Schodde a partir do etíope |
| 02-apoio-ingles/Book-of-Jasher.pdf | Sefer haYashar, tradução inglesa de 1840 (edição de Salt Lake City, 1887). Obra medieval, não é o livro perdido citado em Josué e 2 Samuel. |
| 02-apoio-ingles/Babylonian-Talmud.pdf | Tradução de Rodkinson, volumes 1 a 10, edição de 1918. É uma versão abreviada, 3.225 páginas. |

### 3.5 Dicionários

| Arquivo | Língua | Observação |
|---|---|---|
| 03-dicionarios/Ernest Klein - etymological dictionary of the hebrew language.pdf | Hebraico | Referência de consulta para o hebraico, sujeita a erros e limites (F28). Texto pesquisável, com OCR irregular nas letras hebraicas. |
| 03-dicionarios/Dictionary of Qumran Aramaic (Edward C. Cook) (z-library.sk, 1lib.sk, z-lib.sk).pdf | Aramaico de Qumran | Edward M. Cook, Dictionary of Qumran Aramaic, Winona Lake, Eisenbrauns, 2015, direitos reservados. Recebido de Walber em 25/12/2026; 290 páginas PDF, 3.920.259 bytes, SHA-256 56d499c2e2cc8576c53d70bedb119514f953f3b0f672684a73c7bea6b6b82f1f, fora do git. Folha de rosto e dados editoriais conferidos nas páginas PDF 5-6. Página impressa = PDF menos 24 (conferido nas páginas PDF 101 e 201). Camada de texto com hebraico quadrado nos verbetes, útil para localizar; conferir o aramaico na imagem antes de citar. É o léxico próprio do corpus de Qumran (1QapGen, 4Q201 e demais textos aramaicos), complementar ao Jastrow, cujo corpus é targúmico e talmúdico. Nenhum verbete consultado nesta inspeção. |
| 03-dicionarios/Koine Greek Dictionary - Abbott-Smith Lexicon.pdf | Grego do Novo Testamento | Indica os equivalentes hebraicos usados na Septuaginta. |
| 03-dicionarios/1997-1997,_Strong_James,_Greek_Dictionary_of_the_New_Testament,_GR.pdf | Grego do Novo Testamento | Numeração de Strong. Texto limpo. |
| 03-dicionarios/lsj-perseus/ (27 arquivos XML e FONTE.md) | Grego antigo, fora do Novo Testamento | Liddell-Scott-Jones, A Greek-English Lexicon, 9ª edição, Oxford, 1940, texto digital do Perseus Digital Library, CC BY-SA 4.0, baixado em 24/12/2026 (F120). 283.628.944 bytes, fora do git. Busca por ferramentas/lsj_achar.py; citar arquivo e identificador do verbete. |
| 03-dicionarios/steindorff-koptische-grammatik-1904/ (PDF, texto extraído e FONTE.md) | Copta saídico, gramática | Georg Steindorff, Koptische Grammatik, 2ª edição, Berlim, 1904, em alemão; exemplar de Princeton no Archive.org, domínio público, baixado em 24/12/2026 (F123). 376 páginas PDF; página impressa = PDF − 26. Copta legível só na imagem; citar parágrafo e página. Folha de rosto conferida (PDF 9). |
| 03-dicionarios/Coptict Dictionary - Azevedo J. - A Simplified Coptic Dictionary. Sahidic Dialect.pdf | Copta saídico | Referência para Nag Hammadi. OCR ruim; consultar pela imagem. |
| 03-dicionarios/coptict dictionary - English Simplified.pdf | Copta boáirico | Apoio. Texto limpo em transliteração. |


Novos arquivos recebidos de Walber em 05/12/2026, preservados onde ele os colocou, sem renomear. Cinco PDFs abertos para identificação; o DjVu permanece identificado apenas pelo nome. Esta inspeção não é revisão de traduções nem consulta de verbetes.

| Arquivo recebido | Língua e função | Identificação e estado |
|---|---|---|
| 03-dicionarios/biblical-lexicology-hebrew-and-greek-semantics-exegesis-translation-beihefte-zur-zeitschrift-fur-die-alttestamentliche-wissenschaft-443-3110312069-9783110312065_compress.pdf | Hebraico e grego, estudo de lexicologia | Biblical Lexicology: Hebrew and Greek, organizado por Eberhard Bons, Jan Joosten e Regine Hunziker-Rodewald, De Gruyter, 2015; 404 páginas PDF. Folha de rosto e edição conferidas nas páginas PDF 3-4; sumário nas páginas 5-6. Apoio de método e semântica; não é dicionário de verbetes. |
| 03-dicionarios/Gesenius’ Hebrew Grammar ( etc.) (z-library.sk, 1lib.sk, z-lib.sk).djvu | Gramática hebraica, a confirmar | Arquivo DjVu recebido, 18.106.994 bytes. O nome indica Gesenius’ Hebrew Grammar; título interno, edição e conteúdo ainda não conferidos. Não foi aberto, e não há leitor/conversor DjVu disponível nesta inspeção. |
| 03-dicionarios/Hebrew handbook  analytical study of the Hebrew text of Esther (with extensive references to the grammar) Grammar and basic… (La Sor, William Sanford) (z-library.sk, 1lib.sk, z-lib.sk).pdf | Hebraico, gramática e análise | Hebrew Handbook, William Sanford LaSor; terceira edição indicada no verso, folha de rosto de 1961; 208 páginas PDF. Folha de rosto e verso conferidos nas páginas PDF 7 e 9. Análise de Ester, gramática, vocabulário e paradigmas; OCR inicial muito incompleto, consultar imagens. |
| 03-dicionarios/hebrew reference.pdf | Hebraico, estudo de semântica | Sources for the Investigation of Meaning in the Hebrew Bible, Susan Anne Groom, tese de MPhil, Open University, junho de 2000; 239 páginas PDF. Identidade conferida nas páginas PDF 1-2. Apoio metodológico, não um léxico de verbetes. O nome genérico hebrew reference.pdf foi preservado. |
| 03-dicionarios/The dictionary of classical Hebrew (Clines, David J. A. etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf | Hebraico, léxico DCH | The Dictionary of Classical Hebrew, David J. A. Clines (ed.), volume II, Beth-Waw, Sheffield Academic Press, 1995; 672 páginas PDF. Folha de rosto e dados editoriais conferidos nas páginas PDF 7-8. É um dos volumes solicitados na F27. Há camada de texto na amostra da página PDF 400; conferir o hebraico pela imagem antes de citar um verbete. Nenhum verbete foi consultado nesta inspeção. |
| 03-dicionarios/The Dictionary of Classical Hebrew Yodh-Lamedh (David J. A. Clines) (z-library.sk, 1lib.sk, z-lib.sk).pdf | Hebraico, léxico DCH | The Dictionary of Classical Hebrew, David J. A. Clines (ed.), volume IV, Yodh-Lamedh, Sheffield Academic Press, 1998; 652 páginas PDF. Folha de rosto e sumário conferidos nas páginas PDF 5 e 7; cobre Yodh, Kaph e Lamedh. É adicional ao pedido. Amostras iniciais e página PDF 400 sem texto extraível; consulta pela imagem. Nenhum verbete foi consultado nesta inspeção. |

Do pedido DCH II e VI: ambos foram recebidos e identificados em 05/12/2026. O volume VI chegou depois do primeiro recebimento, junto de um PDF da gramática de Gesenius. O volume IV permanece como referência adicional. As dúvidas de 1QS continuam reservadas para revisão futura (F28); a identificação dos livros não equivale a consulta de verbetes.


Recebimento complementar em 05/12/2026:

| Arquivo recebido | Língua e função | Identificação e estado |
|---|---|---|
| 03-dicionarios/The Dictionary of Classical Hebrew Sameh-Pe (David J. A. Clines) (z-library.sk, 1lib.sk, z-lib.sk).pdf | Hebraico, léxico DCH | The Dictionary of Classical Hebrew, David J. A. Clines (ed.), volume VI, Samekh-Pe; Sheffield Phoenix Press, 2011, originalmente publicado em capa dura em 2007. ISBN do exemplar: 978-1-907534-44-7; 1.003 páginas PDF. Folha de rosto, dados editoriais e sumário conferidos nas páginas PDF 4-6. Cobre Samekh, Ayin e Pe. Texto extraível nas amostras iniciais e PDF 400, com OCR hebraico a conferir na imagem ao consultar. Nenhum verbete consultado nesta inspeção. |
| 03-dicionarios/Gesenius Hebrew Grammar (Heinrich Friedrich Wilhelm Gesenius etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf | Hebraico, gramática | Gesenius' Hebrew Grammar, edição ampliada por E. Kautzsch, segunda edição inglesa revista por A. E. Cowley conforme a 28ª edição alemã de 1909. Segunda edição inglesa de 1910; verso enumera reimpressões até 1956. Oxford, Clarendon Press; 626 páginas PDF. Folha de rosto e verso conferidos nas páginas PDF 5-6; há texto extraível nessas páginas e na amostra PDF 400. O PDF foi aberto; o DjVu anterior continua sem abertura ou comparação de edição. Nenhuma seção gramatical foi consultada para rever 1QS nesta inspeção. |

Uso posterior à identificação bibliográfica, em 05/12/2026 (F29): DCH II, p. 437 / PDF 441, aplicado a דוכי em 1QS III,9; DCH VI, p. 103 / PDF 104, aplicado a סאון em III,2. GKC §117 ii e kk, p. 371-372 / PDF 395-396, consultado para II,5-6. Páginas lidas em imagem, com resultados e limites em 05-traducao/mar-morto/01-regra-da-comunidade/_trabalho/1qs-consultas-novas-fontes.md. DCH IV e livros metodológicos permanecem sem aplicação linguística nesta sessão.

### 3.6 Referência geral

| Arquivo | O que é |
|---|---|
| 04-referencia/Asimovs-Guide-to-the-Bible-The-Old-and-New-Testaments.pdf | Guia histórico de Isaac Asimov, 1.296 páginas |
| 04-referencia/Kleins_Comprehensive_Etymological_Dictionary_of_the_English_Language.pdf | Dicionário etimológico do inglês. Sem uso direto na tradução. |

### 3.7 Material do trabalho anterior no ChatGPT

Todos os arquivos preservados deste grupo estão em _arquivo-chatgpt/. Não contêm tradução portuguesa.

| Arquivo | O que é |
|---|---|
| 1 GPT Tradutor v1.txt a v4.txt | Quatro versões do prompt; v4 é a última. |
| The Leningrad Codex - Walber Ed.docx | Hebraico de Gênesis a Jeremias (13 livros). |
| The Leningrad Codex - Walber Ed 2.docx | Hebraico de Gênesis a Malaquias (25 livros). |
| The Leningrad Codex - Walber Ed 4.docx | Hebraico dos 39 livros, um versículo por linha. |

As versões Ed 2.1 e Ed 3 foram enviadas à Lixeira, conforme F8.

### 3.8 Fora do escopo

| Arquivo | O que é |
|---|---|
| Codex vaticanus nr. 3773 (codex vaticanus B) eine altmexikanische Bilderschrift... | Comentário em alemão sobre códice mexicano pré-colombiano |
| _fora-do-escopo/diario da mulher virtuosa.pdf | Devocional de 30 dias, em português |
| _fora-do-escopo/proposito de 40 dias - mulher de proverbios.pdf | Devocional de 40 dias, em português |

## 4. Fila por antiguidade do manuscrito

Para as opções de textos dentro de cada conjunto, consulte FILA.md.


Walber decidiu ordenar pela idade do manuscrito, do mais antigo para o mais recente. As datas são as aceitas pela maior parte dos estudiosos e são aproximadas. A coluna "Estado" diz se já existe texto original legível por máquina.

| Ordem | Manuscrito | Data do manuscrito | O que contém | Texto-base | Estado |
|---|---|---|---|---|---|
| 1 | Manuscritos do Mar Morto, textos não bíblicos | século III a.C. ao I d.C. | Regra da Comunidade, Rolo da Guerra, Hodayot, Gênesis Apócrifo, Rolo do Templo, fragmentos aramaicos de 1 Enoque, fragmentos hebraicos de Jubileus e centenas de outros | Dead Sea Scrolls Study Edition; Milik para Enoque | Pronto |
| 2 | Manuscritos do Mar Morto, rolos bíblicos | século III a.C. ao I d.C. | por exemplo o Grande Rolo de Isaías (1QIsa-a) | não está na pasta | Buscar edição digital (F14) |
| 3 | Codex Vaticanus | século IV | Novo Testamento grego, de Mateus a Hebreus 9:14 (volume que está na pasta) | 01-fontes/grego-vaticanus/Codex Vaticanus.pdf | Só imagem; buscar edição digital (F14) |
| 4 | Codex Sinaiticus | século IV | Antigo Testamento grego (parcial, com Tobias, Judite, Sabedoria, Sirácida e Macabeus), Novo Testamento completo, Epístola de Barnabé, Pastor de Hermas | Tischendorf vol. 2, 3 e 4 | Só imagem; buscar edição digital (F14) |
| 5 | Códices de Nag Hammadi | século IV | os tratados listados na seção 3.3 | edições Brill; Evangelho de Tomé também em 01-fontes/copta-nag-hammadi/coptic-scriptorium-tome/ | Evangelho de Tomé (II,2): escolhido por Walber (F111), copta digital de Dilley baixado (F112), em tradução por página do códice (F113); páginas 32 a 51, o tratado inteiro, em rascunho conferido, com balanço, aprovado por Walber em 25/12/2026 (F132). Demais tratados: copta só em imagem; nenhuma edição digital livre encontrada em 24/12/2026 (F14) |
| 6 | Códice Askew e Códice Bruce | datação discutida, entre os séculos IV e VI | Pistis Sophia; Livros de Jeú e o Texto sem Título | edições Brill; Pistis Sophia também em 01-fontes/copta-outros/coptic-scriptorium-pistis-sophia/ | Pistis Sophia: copta digital baixado em 24/12/2026 (F114), amostra conferida contra a imagem da Brill; em tradução desde 24/12/2026 (F115): capítulos 1 a 36 de 148 em rascunho (445 frases), estilo aprovado por Walber (F118); lotes de até cinco capítulos a seguir. Códice Bruce: copta só em imagem; buscar edição digital (F14) |
| 7 | Manuscritos gregos das Sentenças de Sexto | séculos X e XIV (Patmiensis 263 e Vaticanus Graecus 742) | Sentenças de Sexto | Chadwick | OCR do grego a conferir |
| 8 | Códice de Leningrado | 1008 ou 1009 d.C. | Tanakh completo, 39 livros | UXLC (Tanach.txt.zip) | Pronto |
| 9 | Obras com fontes ainda a completar | variável | 1 Enoque completo, 2 Enoque, 3 Enoque, Sefer haYashar, Talmud Babilônico; Jubileus em preparação comparada (F33) | Jubileus: Dillmann 1859 em ge'ez e fragmentos hebraicos; demais obras conforme levantamento | Jubileus: prólogo e capítulos 1-50 traduzidos de 07 a 09/12/2026 e revistos de 09 a 10/12/2026 (F49), estado rascunho revisto, [balanço](05-traducao/jubileus/01-edicao-comparada/balanco.md); demais originais a buscar (F15) |

Consequência da ordem escolhida: o trabalho começa pelos textos não bíblicos de Qumran, e o Gênesis do Códice de Leningrado fica perto do fim da fila. Para começar por texto bíblico no manuscrito mais antigo que existe, o caminho é o item 2.

## 5. O que falta para traduzir tudo

Texto grego digital do Antigo e do Novo Testamento. Ler unciais direto da imagem, página por página, é lento e sujeito a erro. Existem transcrições digitais do Sinaiticus e edições gregas em domínio público que resolvem isso.

Texto copta digital de Nag Hammadi, pelo mesmo motivo. Achado em 24/12/2026 só para o Evangelho de Tomé (F112).

Texto em ge'ez de 1 Enoque e um dicionário de ge'ez. Jubileus agora tem a edição etíope de Dillmann, 1859, em imagem, recebida em 07/12/2026; falta uma transcrição confiável e o léxico. As traduções inglesas continuam sendo apoio, nunca a origem do português.

Um léxico grego que cubra a Septuaginta. Jastrow I-II foi recebido em 06/12/2026; ver atualização abaixo. O Abbott-Smith e o Strong cobrem só o vocabulário do Novo Testamento. Atualização de 24/12/2026 (F120): o Liddell-Scott-Jones do Perseus está em 03-dicionarios/lsj-perseus/; é léxico do grego antigo em geral e cita a Septuaginta nos verbetes (sigla LXX, 5.565 vezes no texto), mas não é um léxico próprio da Septuaginta.

Os manuscritos bíblicos do Mar Morto (por exemplo o Grande Rolo de Isaías) não estão na Study Edition, que traz só os textos não bíblicos.

## 6. Estrutura de pastas executada

Walber aprovou esta estrutura e autorizou sua execução em 05/12/2026 (F19). A Etapa 0 foi executada nesta data. O pacote UXLC conserva sua organização original: os 39 livros estão em 01-fontes/hebraico-tanakh/uxlc-txt/TextFiles/, junto de TanachHeader.txt e TanachIndex.txt. Os PDFs, ZIPs e DOCXs ficam fora do histórico git.

```
Escrituras/
  AGENTS.md  CATALOGO.md  DECISOES.md  GLOSSARIO.md  PROGRESSO.md
  01-fontes/
    hebraico-tanakh/      Tanach.txt.zip (extraído em uxlc-txt/), Tanach.pdf.zip, Leningrad Codex - Hebrew.pdf, Leningrad Codex.pdf, Leningrad Codex - text.pdf, Leningrad Codex - Photo.pdf
    mar-morto/            The_Dead_Sea_Scrolls_Study_Edition.pdf, MILIK_Enoch-in-Aramaic-Qumran-Cave-4.pdf
    grego-sinaiticus/     os quatro volumes de Tischendorf, Full Collation (1864)
    grego-vaticanus/      Codex Vaticanus.pdf
    grego-outros/         Chadwick H. - The Sentences of Sextus.pdf
    copta-nag-hammadi/    os dez volumes de Nag Hammadi e o Apocalipse de Pedro
    copta-outros/         Pistis Sophia.pdf, The Books of Jeu...pdf, coptic-scriptorium-pistis-sophia/ (28 arquivos TEI XML e FONTE.md)
  02-apoio-ingles/        KJV, os três Enoque, Jubileus, Jasher, Talmud
  03-dicionarios/         Klein (hebraico), Abbott-Smith, Strong, Azevedo (saídico), Takla (boáirico)
  04-referencia/          Asimov, Klein (inglês)
  05-traducao/            saída do trabalho, uma pasta por livro
  _arquivo-chatgpt/       GPT Tradutor v1 a v4, Walber Ed, Ed 2 e Ed 4 (.docx)
  _fora-do-escopo/        códice mexicano, dois devocionais
```

## 7. Caminhos atuais dos 52 arquivos preservados

Os nomes dos arquivos foram preservados. Esta relação fornece os caminhos exatos, relativos à pasta Escrituras. O registro de movimentos, tamanhos e SHA-256 está em _arquivo-chatgpt/etapa-0-manifesto.json.

### 01-fontes/copta-nag-hammadi

- 01-fontes/copta-nag-hammadi/Nag Hammadi Codex I (The Jung Codex). I. Introductions, Texts, Translations, Indices.pdf
- 01-fontes/copta-nag-hammadi/Nag Hammadi Codex I (The Jung Codex). II. Notes.pdf
- 01-fontes/copta-nag-hammadi/Nag Hammadi Codex II,2-7, together with XIII, 2 Brit. Lib. Or. 4926(1) and P. Oxy. 1, 654, 655. Volume I.pdf
- 01-fontes/copta-nag-hammadi/Nag Hammadi Codex II,2-7, together with XIII, 2 Brit. Lib. Or. 4926(1) and P. Oxy. 1, 654, 655. Volume II.pdf
- 01-fontes/copta-nag-hammadi/Nag Hammadi Codex III,5. The Dialogue of The Savior.pdf
- 01-fontes/copta-nag-hammadi/Nag Hammadi Codex VIII.pdf
- 01-fontes/copta-nag-hammadi/Nag Hammadi Codices III,2 and IV,2.pdf
- 01-fontes/copta-nag-hammadi/Nag Hammadi Codices III,3-4 and V,1 with papyrys Berolinensis 8502,3 and Oxyrhynchus Papyrus 1081.pdf
- 01-fontes/copta-nag-hammadi/Nag Hammadi Codices IX and X.pdf
- 01-fontes/copta-nag-hammadi/Nag Hammadi Codices XI, XII, XIII.pdf
- 01-fontes/copta-nag-hammadi/The Coptic Apocalypse of Peter (Nag-Hammadi-Codex VII,3).pdf

### 01-fontes/copta-outros

- 01-fontes/copta-outros/Pistis Sophia.pdf
- 01-fontes/copta-outros/coptic-scriptorium-pistis-sophia/ (FONTE.md e 28 arquivos pistis.sophia_*.xml)
- 01-fontes/copta-outros/The Books of Jeu and the Untitled Text in the Bruce Codex.pdf

### 01-fontes/grego-outros

- 01-fontes/grego-outros/Chadwick H. - The Sentences of Sextus.pdf

### 01-fontes/grego-sinaiticus

- 01-fontes/grego-sinaiticus/Constantinus Tischdendorf (ed.), Bibliorum Codex Sinaiticus. Vol. Alterum. Veteris Testamenti Pars Prior(crop).pdf
- 01-fontes/grego-sinaiticus/Constantinus Tischdendorf (ed.), Bibliorum Codex Sinaiticus. Vol. Primum. Prolegomena, Commentarius, Tabulae(crop).pdf
- 01-fontes/grego-sinaiticus/Constantinus Tischdendorf (ed.), Bibliorum Codex Sinaiticus. Vol. Quartum. Novum Testamentum cum Barnaba et Pastore(crop).pdf
- 01-fontes/grego-sinaiticus/Constantinus Tischdendorf (ed.), Bibliorum Codex Sinaiticus. Vol. Tertium. Veteris Testamenti Pars Posterior(crop).pdf
- 01-fontes/grego-sinaiticus/Full Collation of the Codex Sinaiticus with New Testament (1864).pdf

### 01-fontes/grego-vaticanus

- 01-fontes/grego-vaticanus/Codex Vaticanus.pdf

### 01-fontes/hebraico-tanakh

- 01-fontes/hebraico-tanakh/Leningrad Codex - Hebrew.pdf
- 01-fontes/hebraico-tanakh/Leningrad Codex - Photo.pdf
- 01-fontes/hebraico-tanakh/Leningrad Codex - text.pdf
- 01-fontes/hebraico-tanakh/Leningrad Codex.pdf
- 01-fontes/hebraico-tanakh/Tanach.pdf.zip
- 01-fontes/hebraico-tanakh/Tanach.txt.zip

### 01-fontes/mar-morto

- 01-fontes/mar-morto/MILIK_Enoch-in-Aramaic-Qumran-Cave-4.pdf
- 01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf

### 02-apoio-ingles

- 02-apoio-ingles/Babylonian-Talmud.pdf
- 02-apoio-ingles/Book-of-Jasher.pdf
- 02-apoio-ingles/Book-of-Jubilees-from-the-Ethiophic-by-Geo-Shodde.pdf
- 02-apoio-ingles/Books Of Enoch - Complete.pdf
- 02-apoio-ingles/The Complete Book of Enoch, Standard English Version - Jay Winter.pdf
- 02-apoio-ingles/The-Holy-Bible-King-James-Version.pdf
- 02-apoio-ingles/The-book-of-Enoch- notes.pdf

### 03-dicionarios

- 03-dicionarios/1997-1997,_Strong_James,_Greek_Dictionary_of_the_New_Testament,_GR.pdf
- 03-dicionarios/Coptict Dictionary - Azevedo J. - A Simplified Coptic Dictionary. Sahidic Dialect.pdf
- 03-dicionarios/Ernest Klein - etymological dictionary of the hebrew language.pdf
- 03-dicionarios/Koine Greek Dictionary - Abbott-Smith Lexicon.pdf
- 03-dicionarios/coptict dictionary - English Simplified.pdf

### 04-referencia

- 04-referencia/Asimovs-Guide-to-the-Bible-The-Old-and-New-Testaments.pdf
- 04-referencia/Kleins_Comprehensive_Etymological_Dictionary_of_the_English_Language.pdf

### _arquivo-chatgpt

- _arquivo-chatgpt/1 GPT Tradutor v1.txt
- _arquivo-chatgpt/1 GPT Tradutor v2.txt
- _arquivo-chatgpt/1 GPT Tradutor v3.txt
- _arquivo-chatgpt/1 GPT Tradutor v4.txt
- _arquivo-chatgpt/The Leningrad Codex - Walber Ed 2.docx
- _arquivo-chatgpt/The Leningrad Codex - Walber Ed 4.docx
- _arquivo-chatgpt/The Leningrad Codex - Walber Ed.docx

### _fora-do-escopo

- _fora-do-escopo/Codex vaticanus nr. 3773 (codex vaticanus B) eine altmexikanische Bilderschrift der Vatikanischen Bibliothek.pdf
- _fora-do-escopo/diario da mulher virtuosa.pdf
- _fora-do-escopo/proposito de 40 dias - mulher de proverbios.pdf


## 8. Registros do trabalho

- DECISOES.md: escolhas e instruções de Walber, com data; propostas pendentes permanecem identificadas.
- GLOSSARIO.md: nomes e termos, significados contextuais, ocorrências e páginas dos dicionários.
- PROGRESSO.md: estado da tradução e da revisão, unidades entregues e pendências.
- DIARIO.md: relato datado das ações, conferências, correções e decisões de cada sessão ou lote.
- LICOES.md: aprendizado reutilizável e orientação para o balanço de cada material.
- FILA.md: fila de manuscritos e opções de textos.
- 05-traducao/[corpus]/[NN-livro]/balanco.md: balanço a criar ao concluir a tradução e revisão de cada material, identificando eventual aprovação pendente de Walber.

- REVISAO-PENDENTE.md: índice das dúvidas marcadas, com passagem, motivo e nota, para revisão posterior por Walber em outro projeto (F28). O sistema de validação ainda não foi criado.

Atualização de leitura, 06/12/2026: HTML local com 1QS I-XI em 05-traducao/mar-morto/01-regra-da-comunidade/1qs-leitura.html. Rascunho integral concluído; revisão das dúvidas e aprovação filológica pendentes. Balanço em 05-traducao/mar-morto/01-regra-da-comunidade/balanco.md. Em 06/12/2026 Walber escolheu a opção D, Gênesis Apócrifo, 1QapGen, e autorizou a continuidade até o fim. Fonte preparada em 05-traducao/mar-morto/02-genesis-apocrifo/; Jastrow I-II recebido; colunas I-II traduzidas e conferidas em rascunho, com HTML parcial e dúvidas abertas.


## 9. Gênesis Apócrifo: preparação em 06/12/2026

Testemunho escolhido: 1QapGen ar, opção D de FILA.md, decisões F31-F32. Entrada principal da Study Edition, p. 28-48 / PDF 53-73, páginas ímpares: onze páginas originais abertas para conferir limites e cabeçalhos. A transcrição apresenta 17 colunas identificadas, I, II, V, VI, VII, X-XVII e XIX-XXII; não há unidades próprias III, IV, VIII, IX e XVIII nesse trecho da edição. A entrada fragmentária separada 1Q20 (1QapGen ar), p. 26 / PDF 51, foi identificada e conservada separadamente no trabalho.

0 linhas traduzidas. Falta dicionário aramaico. Pedido preparado para Marcus Jastrow, A Dictionary of the Targumim, the Talmud Babli and Yerushalmi, and the Midrashic Literature, 1903, volumes I, Aleph-Kaph, e II, Lamed-Taw. Nenhum Jastrow foi localizado em 03-dicionarios na inspeção desta sessão.

Referência institucional: https://tmcdaniel.palmerseminary.edu/Jastrow_1%262.htm . A página confirma os dados e fornece links; os PDFs não foram baixados nem inspecionados localmente. O corpus targúmico/talmúdico/midráshico não deve ser confundido com aramaico de Qumran.

Entregas preparatórias: 05-traducao/mar-morto/02-genesis-apocrifo/preparacao.md e _trabalho/1qapgen-inventario-preparacao.json, com mapa das colunas e estado das dependências. A extração bruta mantém posições e ainda precisa de reconstrução/conferência linha a linha.


### 9.1 Recebimento e uso do Jastrow, 06/12/2026

Walber colocou ambos os volumes em 03-dicionarios/. Confirmados por imagem das folhas de rosto: Marcus Jastrow, A Dictionary of the Targumim, the Talmud Babli and Yerushalmi, and the Midrashic Literature, London: Luzac & Co.; New York: G. P. Putnam’s Sons, 1903. Volume I, 699 páginas PDF; volume II, 1053. Dados e SHA-256 em 05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/jastrow-recebimento.json. Nomes exatos dos arquivos:

- Marcus Jastrow, A Dictionary of the Targumim, the Talmud Babli and Yerushalmi, and the Midrashic Literature, 1903 Vol 1.pdf
- Marcus Jastrow, A Dictionary of the Targumim, the Talmud Babli and Yerushalmi, and the Midrashic Literature, 1903 Vol 2.pdf

Camada extraída serve para localizar; a consulta linguística foi feita nas imagens dos verbetes citados. O corpus do Jastrow não é o mesmo de Qumran. A descrição anterior da falta é histórica, referente à preparação. Estado atual: I-II em rascunho conferido, 39 registros, 36 com palavras; 34 notas, 18 dúvidas abertas. HTML parcial em 05-traducao/mar-morto/02-genesis-apocrifo/1qapgen-leitura.html. Continuar o material escolhido conforme F32.


Atualização de 1QapGen em 06/12/2026, lote V-VII: cinco colunas conferidas em rascunho, I-II,V-VII, 100 registros (87 com palavras), 69 notas e 39 dúvidas abertas. HTML parcial na pasta do material; próxima unidade X. As indicações anteriores de I-II são registros históricos, não o estado final do livro. Jastrow I-II disponível e usado nas consultas documentadas.


Atualização de 1QapGen em 06/12/2026, lote X-XIV: dez colunas conferidas em rascunho, I-II,V-VII,X-XIV. São 165 registros (141 com palavras), 115 notas e 69 marcas de dúvida em 57 registros. Há propostas onomásticas separadas para revisão. HTML parcial atualizado; próxima unidade XV. Revisão futura e aprovação pendentes. As contagens anteriores são históricas.


Atualização de 1QapGen em 06/12/2026, lote XV-XVII: treze colunas conferidas em rascunho, I-II,V-VII,X-XVII; 202 registros (171 com palavras), 140 notas e 84 marcas de dúvida em 66 registros. HTML parcial atualizado; próximas XIX-XXII, depois fragmentos de 1Q20 e balanço. Propostas onomásticas e aprovação pendentes. Contagens anteriores são históricas.


Atualização de 1QapGen em 07/12/2026, lote XIX-XX: quinze colunas conferidas em rascunho, I-II,V-VII,X-XVII,XIX-XX; 259 registros (225 com palavras), 170 notas e 101 marcas de dúvida em 80 registros. HTML parcial atualizado; próximas XXI-XXII e fragmentos separados 1Q20, depois balanço. Há 36 propostas onomásticas. Revisão futura e aprovação pendentes; contagens anteriores são históricas.


Atualização de 1QapGen em 07/12/2026, lote XXI-XXII: as 17 colunas principais da edição estão em rascunho conferido, 327 registros, 293 com palavras, 198 notas e 120 marcas de dúvida. A entrada separada 1Q20 ainda precisa de conferência e eventual tradução como apêndice. Balanço final ainda pendente; aprovação e lacunas lexicais/onomásticas não resolvidas.


Atualização final de 1QapGen em 07/12/2026: cobertura disponível encerrada em rascunho, 17 colunas principais mais apêndice 1Q20 separado, 350 registros (307 com palavras; 43 sem palavras traduzíveis), 207 notas, 128 marcas [?] em 102 registros e 86 propostas onomásticas. HTML: 05-traducao/mar-morto/02-genesis-apocrifo/1qapgen-leitura.html. Balanço na mesma pasta; L035-L041 em LICOES.md. Revisão filológica futura e aprovação integral de Walber pendentes. As indicações anteriores são históricas; nenhum próximo livro foi iniciado.

## 07/12/2026: fontes recebidas para Jubileus

Walber escolheu Jubileus e pediu confronto das versões antigas e recentes (F33). Identificados os 14 PDFs de 01-fontes/jubileus-diversos/ e o Schodde já existente em 02-apoio-ingles; inventário completo em [preparação de Jubileus](05-traducao/jubileus/01-edicao-comparada/preparacao.md), com manifesto de integridade.

Dillmann, Liber Jubilaeorum, 1859 (liberjubilaeorum00dilluoft.pdf, 188 páginas PDF), contém texto em ge'ez, introdução latina e corrigenda. É versão antiga em edição moderna; OCR etíope não confiável. VanderKam recebido no arquivo 1e0e5eb98935c3b2ad5ca1b27e381c27.pdf é a tradução inglesa de 1989, CSCO 511, não o texto crítico etíope CSCO 510. vanderka1.pdf é The Dead Sea Scrolls and the Bible, 2012. O tomo II de Díez Macho contém a tradução espanhola de Corriente/Piñero. Parte dos outros arquivos pertence a assuntos distintos; nada foi movido ou excluído.

Localizadas 14 entradas principais de fragmentos hebraicos na Study Edition, sem alegar censo completo ou correspondência já conferida versículo a versículo. Para o trabalho contínuo falta preparar/conferir uma transcrição etíope confiável e obter um léxico de ge'ez; recomendado Leslau. A ausência de ge'ez de Jubileus indicada no levantamento inicial é histórica: agora existe a edição de Dillmann em imagem. A falta de ge'ez de 1 Enoque continua sem nova verificação nesta sessão. Zero capítulos de Jubileus traduzidos.

## 07/12/2026: referências de Jubileus confirmadas e capítulo 1

- 01-fontes/jubileus-diversos/James C VanderKam The Book of Jubilees A Critical Text.pdf: CSCO510/Scriptores Aethiopici87, Leuven, Peeters, 1989, 318 páginas PDF; folha PDF2 aberta. Texto etíope e aparato; inclui também seção de evidências versionais. O OCR etíope não é confiável.
- 01-fontes/jubileus-diversos/Leslau - Comparative Dictionary of Geʿez (1987).pdf: Wolf Leslau, Harrassowitz, 1987, 867 páginas PDF; folha PDF3 aberta; consultas em imagem documentadas. A posição nesta pasta foi preservada.
- Transcrição Ran HaCohen/TAU autorizada em F35: capítulo 1 salvo em 01-fontes/jubileus-diversos/hacohen-vanderkam-1989/, com TXT etíope e origem. O bruto bilíngue não é republicado no histórico; as fontes recebidas foram preservadas. Quatro leituras de trabalho corrigidas contra imagens, com antes/depois registrado.
- Inventário atual: 16 PDFs na pasta jubileus-diversos, mais o Schodde já existente; 17 PDFs com integridade registrada. Study Edition e transcrição ficam em registros próprios.
- Primeira entrega: 05-traducao/jubileus/01-edicao-comparada/jubileus-01.md e jubileus-leitura.html. Prólogo e 29 versículos, 30 notas, dez dúvidas em dez versículos; treze propostas de nomes/títulos. Estado rascunho, ainda sem aprovação de estilo/filologia. Capítulos 2-50 não traduzidos.
- As pendências antigas de ausência de léxico e texto crítico etíope de Jubileus foram atendidas. O restante do livro ainda exige transcrição/conferência por capítulo. Nenhuma fonte anterior movida, alterada ou excluída.


## Jubileus: continuidade em 07/12/2026

F36 autoriza manter a apresentação e continuar. Prólogo e capítulos 1-3 disponíveis em rascunho no [HTML local](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 97 versículos e prólogo, 98 notas e 26 marcas [?] em 23 versículos. Quatro novas propostas onomásticas, dezessete no livro. Capítulos 4-6 com transcrição recebida, ainda sem português; etapa seguinte do lote 2-6. Capítulos 7-50, revisão futura, aprovação integral e balanço final pendentes. Nada foi movido ou excluído nesta continuidade.


Atualização de Jubileus em 07/12/2026, capítulo 4: [HTML de 1-4](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html), 130 versículos mais prólogo, 131 notas e 41 [?] em 37 versículos; cinquenta propostas de nomes/termos. Capítulos 5-6 com fonte recebida, ainda sem português. Livro em rascunho, sem aprovação filológica final.

Atualização de Jubileus em 08/12/2026, capítulos 7-11 (F38): transcrição conferida contra CSCO510 e traduzida em rascunho. [HTML de 1-11](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 344 versículos mais prólogo, 345 notas e 93 [?] em 79 versículos. Capítulos 12-50 não traduzidos. Livro em rascunho, sem aprovação filológica final.

Atualização de Jubileus em 08/12/2026, capítulos 12-16 (F39): transcrição conferida contra CSCO510 e traduzida em rascunho. [HTML de 1-16](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 493 versículos mais prólogo, 494 notas e 120 [?] em 104 versículos. Capítulos 17-50 não traduzidos. Livro em rascunho, sem aprovação filológica final.

Atualização de Jubileus em 08/12/2026, capítulos 17-21 (F40): transcrição conferida contra CSCO510 e traduzida em rascunho. [HTML de 1-21](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 600 versículos mais prólogo, 601 notas e 141 [?] em 119 versículos. Capítulos 22-50 não traduzidos. Livro em rascunho, sem aprovação filológica final.

Atualização de Jubileus em 08/12/2026, capítulos 22-26 (F41): transcrição conferida contra CSCO510 e traduzida em rascunho. [HTML de 1-26](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 753 versículos mais prólogo, 754 notas e 164 [?] em 139 versículos. Capítulos 27-50 não traduzidos. Livro em rascunho, sem aprovação filológica final.

Atualização de Jubileus em 08/12/2026, capítulos 27-31 (F42): transcrição conferida contra CSCO510 e traduzida em rascunho. [HTML de 1-31](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 888 versículos mais prólogo, 889 notas e 180 [?] em 152 versículos. Capítulos 32-50 não traduzidos. Livro em rascunho, sem aprovação filológica final.

Atualização de Jubileus em 08/12/2026, capítulos 32-36 (F43): transcrição conferida contra CSCO510 e traduzida em rascunho. [HTML de 1-36](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 1017 versículos mais prólogo, 1018 notas e 195 [?] em 166 versículos. [Leitura fluida de 1-36](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura-fluida.html). Capítulos 37-50 não traduzidos. Livro em rascunho, sem aprovação filológica final.

Atualização de Jubileus em 09/12/2026, capítulos 37-41 (F46): transcrição conferida contra CSCO510 e traduzida em rascunho. [HTML de 1-41](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 1125 versículos mais prólogo, 1126 notas e 204 [?] em 175 versículos. [Leitura fluida de 1-41](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura-fluida.html). Capítulos 42-50 não traduzidos. Livro em rascunho, sem aprovação filológica final.

Atualização de Jubileus em 09/12/2026, capítulos 42-46 (F47): transcrição conferida contra CSCO510 e traduzida em rascunho. [HTML de 1-46](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 1240 versículos mais prólogo, 1241 notas e 223 [?] em 191 versículos. [Leitura fluida de 1-46](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura-fluida.html). Capítulos 47-50 não traduzidos. Livro em rascunho, sem aprovação filológica final.

Atualização de Jubileus em 09/12/2026, capítulos 47-50 (F48): transcrição conferida contra CSCO510 e traduzida em rascunho. Livro 1-50 completo em rascunho. [HTML de 1-50](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html): 1307 versículos mais prólogo, 1308 notas e 244 [?] em 208 unidades. [Leitura fluida de 1-50](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura-fluida.html). [Balanço do livro](05-traducao/jubileus/01-edicao-comparada/balanco.md). Sem aprovação filológica final.

Revisão de Jubileus em 09/12/2026 (F49): coerência dos termos nos 50 capítulos e lote 1-5 relido contra o impresso, com 204 trocas em 90 de 163 versículos e 3 retificações de transcrição. Marcas [?] no livro: 241. Lotes 6-50 pendentes. Plano: [PLANO-REVISAO-JUBILEUS.md](PLANO-REVISAO-JUBILEUS.md).

## Gênesis Apócrifo: estado após revisão, 10/12/2026

Revisão das 17 colunas e do apêndice concluída pelo escopo F53-F54. 350 registros, 207 notas; 120 marcas [?] em 95 registros, antes 128 em 102. O rascunho revisto continua sem aprovação filológica ou onomástica de Walber. [Leitura em HTML](05-traducao/mar-morto/02-genesis-apocrifo/1qapgen-leitura-fluida.html), [balanço](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md), [relatório final](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/RELATORIO-FINAL.md). As contagens anteriores são históricas; nenhum novo livro foi iniciado por esta revisão.

## 10. 1 Enoque aramaico: levantamento dos testemunhos, 10/12/2026

Walber escolheu 1 Enoque aramaico (F83) e, depois deste levantamento, o testemunho 4Q201 (F84). Fontes: Study Edition (García Martínez e Tigchelaar), p.398-445 / PDF423-470, as 24 páginas duplas abertas em imagem; Milik, The Books of Enoch, 1976. Na Study Edition, a página par traz o aramaico e a ímpar o inglês; página impressa = PDF menos 25. Em Milik, página impressa = PDF menos 15; prancha N = PDF 455 + N.

Como ler as colunas: "unidades" são as colunas ou fragmentos que a Study Edition traduz; "linhas" somam a numeração da edição, inclusive as linhas perdidas; "letras" contam, por script, as letras do aramaico da Study Edition fora e dentro dos colchetes do editor. A contagem é estimativa: a extração do PDF embaralha a ordem das linhas, mas conserva os colchetes de cada trecho.

| Manuscrito (Milik) | Seções de 1 Enoque | Unidades | Linhas | Letras conservadas / reconstruídas | Data (Milik) | Study Edition | Milik (texto; transcrição diplomática; pranchas) |
|---|---|---|---|---|---|---|---|
| 4Q201 (En a) | Vigilantes: 1:1-6; 2:1-5:6; 6:4-8:1; 8:3-9:3.6-8; 10:3-4; 10:21-11:1 (Milik acrescenta 12:4-6 em vi) | 6 colunas | 150 | 1.168 / 594 (66%) | primeira metade do séc. II a.C. | p.398-405 / PDF423-430 | p.139-163 / PDF154-178; p.340-343 / PDF355-358; pr. I-V / PDF456-460 |
| 4Q202 (En b) | Vigilantes: 5:9-6:4 + 6:7-8:1; 8:2-9:4; 10:8-12; 14:4-6 | 4 colunas | 113 | 558 / 745 (43%) | meados do séc. II a.C. | p.404-409 / PDF429-434 | p.164-178 / PDF179-193; p.344-346; pr. VI-IX |
| 4Q204 (En c) | Vigilantes 1:9-5:1; 6:7; 10:13-19 + 12:3; 13:6-14:16; 18:8-12; 30:1-32:1; 35-36:4. Sonhos 89:31-36. Epístola 104:13-106:2; 106:13-107:2 | 10 (7 colunas, 3 fragmentos) | 281 | 1.704 / 823 (67%) | último terço do séc. I a.C. | p.412-421 / PDF437-446 | p.178-217 / PDF193-232; p.346-353; pr. IX-XV |
| 4Q205 (En d) | Vigilantes 22:13-24:1; 25:7-27:1. Sonhos 89:11-14; 89:29-31; 89:43-44 | 5 | 150 | 314 / 132 (70%) | contemporâneo de En c | p.420-425 / PDF445-450 | p.217-225 / PDF232-240; p.353-355; pr. XVI-XVII |
| 4Q206 (En e) | Vigilantes 22:3-7; 28:3-29:2 + 31:2-32:3; 32:3-6 + 33:3-34:1. Sonhos 88:3-89:6; 89:7-16; 89:27-30 | 6 | 112 | 791 / 238 (77%) | primeira metade do séc. I a.C. | p.424-429 / PDF449-454 | p.225-244 / PDF240-259; p.355-359; pr. XVIII-XXI |
| 4Q207 (En f) | Sonhos 86:1-3 | 1 fragmento | 5 | 58 / 16 | terceiro quarto do séc. II a.C. | p.428-429 / PDF453-454 | p.244-245 / PDF259-260; p.359; pr. XXI |
| 4Q212 (En g) | Epístola 91:18-92:2; 92:5-93:4; 93:9-10 + 91:11-17; 93:11-94:2 (Apocalipse das Semanas) | 4 colunas | 103 | 754 / 262 (74%) | meados do séc. I a.C. | p.442-445 / PDF467-470 | p.245-272 / PDF260-287; p.360-362; pr. XXI-XXIV |
| 4Q208 (Enastr a) | Livro astronômico, calendário sincrônico (sem paralelo no etíope) | 1 fragmento (15) | 6 | 66 / 79 | fim do séc. III ou início do II a.C., o mais antigo de todos | p.430-431 / PDF455-456 | a Study Edition só cita Milik p.273 / PDF288 (introdução do livro astronômico) |
| 4Q209 (Enastr b) | Livro astronômico: calendário sincrônico; cf. 76:13-77:4; 74:1-2 ou 78:9-12 [?]; 79:2-5; 82:9-13 | 10 fragmentos | 90 | 2.574 / 1.359 (65%) | herodiano, início da era cristã | p.430-439 / PDF455-464 | p.278-284 e 288-296 / PDF293-299 e 303-311; pr. XXV-XXVII, XXX |
| 4Q210 (Enastr c) | Livro astronômico: cf. 76:3-10; 78:6-8 | 2 colunas do frag. 1 | 29 | 816 / 461 (64%) | meados do séc. I a.C. | p.438-441 / PDF463-466 | p.284-288 / PDF299-303; pr. XXVIII, XXX |
| 4Q211 (Enastr d) | Livro astronômico, parte final perdida no etíope (Milik: depois de 82:20) | 3 colunas do frag. 1 | 20 | 215 / 92 (70%) | segunda metade do séc. I a.C. | p.440-443 / PDF465-468 | p.296-297 / PDF311-312; pr. XXIX / PDF484 |

Datas: Milik p.5 e p.7 / PDF20 e PDF22, imagens abertas. São as datas paleográficas de 1976; estudos posteriores podem diferir, e nenhum foi consultado nesta sessão.

Imagens abertas de Milik nesta sessão: p.5-8 (PDF20-23); p.139-140 (PDF154-155); p.163 (PDF178); p.164-165 (PDF179-180); aberturas das p.178, 217, 225, 244, 245, 273, 278, 284, 296; apêndice p.340-343 (PDF355-358); pranchas I-V (PDF456-460) e XXIX-XXXII (PDF484-487). As demais páginas de Milik na tabela são as que a Study Edition cita para cada manuscrito, com o PDF calculado pelo deslocamento conferido; ainda não foram abertas.

Observações:

- 4Q203 (EnGiants a, p.408-411 / PDF433-436) é o Livro dos Gigantes, opção H da FILA, não 1 Enoque; Milik o liga à mesma série de rolos.
- Milik traz peças que a Study Edition não traduz: 4Q201 vi com 12:4-6; 4Q204 vii (14:18-20; 15:11); 4Q206 xx-xxi (18:15 [?]; 21:2-4); 4Q212 i (91:10 [?]). Elas só existem em Milik, cujo aramaico tem camada de texto fraca e precisa ser lido na imagem.
- Milik p.340-362 dá a transcrição diplomática das sete cópias, só o que está no couro, sem as reconstruções. É a conferência direta do que é letra conservada e do que é restauração.
- Milik p.367-407 / PDF382-422 tem um glossário aramaico-grego-etíope dos fragmentos, que serve de apoio ao Jastrow para as palavras de Enoque.
- 1 Enoque completo em ge'ez e os fragmentos gregos não estão na pasta (F15). As notas de variante de 4Q201 ficam, por ora, nos paralelos aramaicos 4Q202 e 4Q204.
- Jastrow I-II: presentes em 03-dicionarios, SHA-256 iguais aos do recebimento de 06/12/2026, imagens legíveis (vol. I p.284 / PDF300; vol. II p.688 / PDF5).

Atualização de 1 Enoque aramaico em 10/12/2026 (etapas 6 a 9 do plano): 4Q201 colunas i a vi em rascunho conferido, 78 registros de linha, 64 deles com letras aramaicas impressas, 50 notas, 6 marcas [?] no texto. Notas de variante com 4Q202 e 4Q204. [Versão de estudo](05-traducao/mar-morto/03-enoque-aramaico/4q201-leitura.html) · [leitura corrida](05-traducao/mar-morto/03-enoque-aramaico/4q201-leitura-fluida.html) · [estante](05-traducao/estante.html). [Balanço](05-traducao/mar-morto/03-enoque-aramaico/balanco.md). Rascunho aprovado por Walber (F87); dúvidas e nomes abertos (F28).

## 11. 1 Enoque em ge'ez: fontes recebidas em 10/12/2026

Walber escolheu 1 Enoque em ge'ez (F90) e autorizou o download das fontes (F91). Pasta: 01-fontes/geez-enoque/.

| Arquivo | O que é | Observação |
|---|---|---|
| hacohen-dillmann-1851/henoch-001.html a henoch-108.html | Dillmann 1851, texto digital de M. Jerabek (1995) em Unicode por Ran HaCohen (2011), um capítulo por página | Uso não comercial, com o aviso de Jerabek (AVISO-JERABEK.txt). Um parágrafo por capítulo, sem números de versículo. 88.288 letras ge'ez. |
| hacohen-dillmann-1851/henoch-NNN-geez.txt | Texto ge'ez de cada capítulo, extraído por script | Nada corrigido. Contagens e SHA-256 em origem.json. |
| Dillmann 1851 - Liber Henoch aethiopice.pdf | A edição impressa, em imagem, 158 páginas PDF | Public Domain Mark. Versículos numerados na margem com algarismos etíopes; serve à conferência letra a letra (F37). |
| Charles 1906 - The Ethiopic Version of the Book of Enoch.pdf | Edição crítica de Charles, com os fragmentos grego e latino, 282 páginas PDF | Para variantes entre manuscritos. Sem camada de texto útil. |
| let-jerabek/ | Versão LET de Jerabek (GitHub geezorg/ebooks), 108 arquivos, recebida em 10/12/2026 (F92) | Mesma digitação de Dillmann. Números de versículo só nos capítulos 1 a 7; 97 diferenças de letra com HaCohen, em diferencas-let-hacohen.json. |

Dicionário: Leslau 1987, em 01-fontes/jubileus-diversos/. Apoio inglês: Schodde 1882 e as compilações de 02-apoio-ingles. Os fragmentos aramaicos de Qumran (4Q201 e outros) entram em nota, como paralelos, sem mistura no corpo (AGENTS.md, variantes).
Dicionário acrescentado em 10/12/2026 (F93): 03-dicionarios/Dillmann 1865 - Lexicon linguae aethiopicae.pdf, exemplar da Universidade de Toronto no archive.org (lexiconlinguaeae00dilluoft), 828 páginas PDF, SHA-256 ffed83ce87e7de788787577d2cbbe10b69ec7e58f94d3f77782e137576bd712e. O livro numera colunas, duas por página (PDF 41 = colunas 21 e 22). Ge'ez com explicação em latim; ao lado do Leslau.
Versículos (etapa 3, 10/12/2026): 05-traducao/enoque/01-geez-dillmann/_trabalho/fonte/henoch-NNN.txt, texto de HaCohen com as 87 trocas conferidas na etapa 4 e a numeração da margem de Dillmann, 1060 versículos, um por linha; contagens por capítulo e diferenças com Charles em _trabalho/tabela-versiculos.md.

Atualização de 1 Enoque em ge'ez em 15/12/2026 (etapas 5 a 13 do plano): os 108 capítulos em rascunho conferido, enoque-01.md a enoque-108.md, 1060 versículos, 323 notas, 72 marcas [?]; versão de estudo e leitor gerados; [balanço](05-traducao/enoque/01-geez-dillmann/balanco.md). Etapa 13b em 15/12/2026: variantes de Charles 1906 nas notas, uma por capítulo (430 notas, 71 marcas [?]). Livro aprovado por Walber em 15/12/2026 (F108); as dúvidas [?] seguem para a revisão futura (F28).

## 12. Dicionários e referências: uso, conversão de página e o que falta usar, 15/12/2026

Levantamento de 15/12/2026, a pedido de Walber, a partir dos balanços de cada material, das notas e de uma varredura dos PDFs de 01-fontes, 03-dicionarios e 04-referencia. Caminhos relativos à pasta do projeto. "PDF = p + N" converte a página impressa na página do arquivo. Regras que valem para todos: abrir o verbete na imagem e citar página impressa e PDF; dicionário é referência sujeita a erro (F28); tradução inglesa só depois do primeiro português, para achar omissões, nunca como origem (F15).

### 12.1 Dicionários e gramáticas

| Obra | Arquivo | Língua | Usado em | Página |
|---|---|---|---|---|
| Leslau, Comparative Dictionary of Ge'ez, 1987 | `01-fontes/jubileus-diversos/Leslau - Comparative Dictionary of Geʿez (1987).pdf` | ge'ez | Jubileus (1258 consultas), 1 Enoque (~500 citações) | PDF = p + 52; achar pela camada de texto, citar pela imagem (L108) |
| Dillmann, Lexicon linguae aethiopicae, 1865 (F93) | `03-dicionarios/Dillmann 1865 - Lexicon linguae aethiopicae.pdf` | ge'ez (latim) | 1 Enoque (~100 citações), quando o Leslau não basta | coluna = 2 x PDF - 49 |
| Klein, Comprehensive Etymological Dictionary of the Hebrew Language, 1987 | `03-dicionarios/Ernest Klein - etymological dictionary of the hebrew language.pdf` | hebraico | Regra da Comunidade; palavras hebraicas citadas em 1 Enoque | PDF = p + 16 |
| Clines, Dictionary of Classical Hebrew (DCH) II | `03-dicionarios/The dictionary of classical Hebrew (Clines...).pdf` | hebraico | Regra da Comunidade | PDF = p + 4 |
| Clines, DCH VI (Sameh-Pe) | `03-dicionarios/The Dictionary of Classical Hebrew Sameh-Pe (...).pdf` | hebraico | Regra da Comunidade | PDF = p + 1 |
| Gesenius' Hebrew Grammar (GKC) | `03-dicionarios/Gesenius Hebrew Grammar (...).pdf` | hebraico | Regra da Comunidade (§117) | PDF = p + 24 |
| Jastrow, Dictionary of the Targumim, 1903, vol. I e II | `03-dicionarios/Marcus Jastrow, ... Vol 1.pdf` e `Vol 2.pdf` | aramaico | Gênesis Apócrifo, 1 Enoque aramaico (118 verbetes) | vol. I: PDF = p + 16; vol. II: PDF = p - 683. Corpus posterior a Qumran: não prova sozinho o sentido |

### 12.2 Textos-base e edições

| Obra | Arquivo | Usada em | Página |
|---|---|---|---|
| García Martínez e Tigchelaar, Dead Sea Scrolls Study Edition, 2ª ed., 1999 | `01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf` | 1QS, 1Q20, 4Q201 (texto), 4Q216; inglês só para omissões | 1Q20: PDF = p + 25 |
| Milik, The Books of Enoch: Aramaic Fragments of Qumrân Cave 4, 1976 | `01-fontes/mar-morto/MILIK_Enoch-in-Aramaic-Qumran-Cave-4.pdf` | 4Q201, 4Q202, 4Q204 | PDF = p + 15 |
| VanderKam, Book of Jubilees: A Critical Text (CSCO 510), 1989 | `01-fontes/jubileus-diversos/James C VanderKam The Book of Jubilees A Critical Text.pdf` | Jubileus (texto e aparato); transcrição HaCohen em `hacohen-vanderkam-1989` | PDF = p + 17 |
| VanderKam, tradução e notas (CSCO 511) | `01-fontes/jubileus-diversos/1e0e5eb98935c3b2ad5ca1b27e381c27.pdf` | Jubileus, apoio | |
| Dillmann, Liber Jubilaeorum, 1859 | `01-fontes/jubileus-diversos/liberjubilaeorum00dilluoft.pdf` | Jubileus capítulo 1 | PDF = p + 14 |
| Dillmann, Liber Henoch aethiopice, 1851 | `01-fontes/geez-enoque/Dillmann 1851 - Liber Henoch aethiopice.pdf`; digitação Jerabek/HaCohen em `hacohen-dillmann-1851`, LET em `let-jerabek` | 1 Enoque (texto, margem, Annotationes) | corpo: PDF = p + 20 a 22 (conferir o cabeçalho) |
| Charles, The Ethiopic Version of the Book of Enoch, 1906 | `01-fontes/geez-enoque/Charles 1906 - The Ethiopic Version of the Book of Enoch.pdf` | 1 Enoque: aparato, grego de Gizé, Sincelo e vaticano, latim | PDF = p + 38; sem camada de texto útil |

### 12.3 Apoio inglês já usado (`02-apoio-ingles`)

- Knibb, em `Books Of Enoch - Complete.pdf`: 1 Enoque em ge'ez, aberto só depois do primeiro rascunho de cada lote.

### 12.4 Na pasta e ainda não usados

| Obra | Arquivo | Para quê |
|---|---|---|
| Abbott-Smith, Manual Greek Lexicon | `03-dicionarios/Koine Greek Dictionary - Abbott-Smith Lexicon.pdf` | grego (Vaticanus, Sinaiticus); palavras gregas do copta: já usado no Evangelho de Tomé, 24 e 25/12/2026; PDF = p + 14 |
| Strong, Greek Dictionary of the New Testament | `03-dicionarios/1997-1997,_Strong_James,_Greek_Dictionary...pdf` | grego, apoio |
| Liddell-Scott-Jones, A Greek-English Lexicon, 9ª ed., texto digital do Perseus (F120, acrescentado em 24/12/2026) | `03-dicionarios/lsj-perseus/` | grego fora do Novo Testamento: palavras gregas dentro do copta (Pistis Sophia, Nag Hammadi) e livros gregos |
| Steindorff, Koptische Grammatik, 1904 (F123, acrescentado em 24/12/2026) | `03-dicionarios/steindorff-koptische-grammatik-1904/` | copta saídico, gramática (em alemão): Pistis Sophia e Nag Hammadi; PDF = p + 26 |
| Azevedo, A Simplified Coptic Dictionary (saídico) | `03-dicionarios/Coptict Dictionary - Azevedo J. ...pdf` | copta saídico e licopolitano (Nag Hammadi): já usado no Evangelho de Tomé, 24 e 25/12/2026; PDF = p + 46 |
| Takla, Coptic Dictionary (boáirico) | `03-dicionarios/coptict dictionary - English Simplified.pdf` | copta, só apoio (dialeto diferente do de Nag Hammadi): já usado no Evangelho de Tomé, 24 e 25/12/2026, em três notas |
| DCH IV (Yodh-Lamedh) | `03-dicionarios/The Dictionary of Classical Hebrew Yodh-Lamedh (...).pdf` | hebraico |
| La Sor, Hebrew Handbook; Biblical Lexicology (BZAW 443); Gesenius em djvu | `03-dicionarios/` | hebraico, método |
| Glossário aramaico-grego-etíope de Milik (p. 367-407) | arquivo de Milik | 1 Enoque aramaico e ge'ez |
| Groom, Sources for the investigation of meaning in the Hebrew Bible (tese, Open University, 2000) | `03-dicionarios/hebrew reference.pdf` | hebraico, método de sentido (não é dicionário) |
| Índices das edições Brill de Nag Hammadi (Codex I: volume I, com "Indices" no título; Codex II,2-7: no fim do volume I, PDF 265 em diante; nos demais volumes, conferir) | `01-fontes/copta-nag-hammadi/` | copta: concordância do próprio corpus, junto com o Azevedo |
| Cópia do Jastrow vol. I | `01-fontes/jubileus-diversos/14906.pdf` | igual ao de `03-dicionarios`; usar o de lá |
| Traduções de apoio: KJV, Talmud, Jasher, Schodde (Jubileus), Nag Hammadi Library, Jay Winter, Schodde (Enoque) | `02-apoio-ingles/` | conferência de omissões |
| Klein do inglês; Asimov | `04-referencia/` | não servem para o hebraico |

As fórmulas marcadas foram tiradas dos balanços e das notas de cada livro; antes de citar, conferir no cabeçalho da imagem (L069).
