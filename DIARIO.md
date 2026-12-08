# Diário do projeto Escrituras

Este diário registra ações, verificações, correções e pendências. DECISOES.md guarda as decisões de Walber; PROGRESSO.md resume o estado; GLOSSARIO.md fixa nomes e termos; LICOES.md reúne o aprendizado que pode servir a outras traduções. As notas de cada capítulo, coluna ou fragmento guardam a análise linguística e as referências detalhadas.

## 05/12/2026: organização inicial, Etapa 0

- Foram lidos AGENTS.md, CATALOGO.md, DECISOES.md e GLOSSARIO.md. PROGRESSO.md ainda não existia.
- O plano de exclusões e movimentos foi apresentado a Walber. Ele autorizou a execução com a resposta A, registrada na F19.
- Antes dos movimentos, foram registrados caminhos, tamanhos e SHA-256 de 62 arquivos de material. Os quatro arquivos indicados para preservação foram encontrados; a cópia idêntica do Klein foi comparada com o exemplar mantido.
- Os 10 arquivos presentes cuja exclusão era prevista na F8 foram enviados à Lixeira. Os prompts v5 e v6 e o Klein _compressed já estavam ausentes e foram pulados.
- Os outros 52 arquivos foram movidos conforme o mapa aprovado, conservando seus nomes. A conferência posterior confirmou os 52 SHA-256 originais.
- Tanach.txt.zip foi extraído em 01-fontes/hebraico-tanakh/uxlc-txt/, mantendo a estrutura interna. Os 45 arquivos extraídos foram comparados byte a byte com o ZIP: 39 livros, 2 TXT auxiliares e 4 arquivos de licença/apresentação.
- O repositório git foi iniciado. PDF, ZIP e DOCX ficam fora do histórico; seus caminhos e identificadores de integridade constam do manifesto.
- Durante a preparação do histórico, foi detectada conversão de quebras de linha nas fontes. Os arquivos de trabalho continuavam intactos. A regra .gitattributes foi aplicada e as fontes foram registradas novamente; a comparação final confirmou os 45 arquivos do ZIP também dentro do commit.
- Foi encontrada uma linha vazia excedente no fim do catálogo. Ela foi removida.
- O Python disponível estava sem PyMuPDF. A instalação inicial encontrou uma restrição de rede; após autorização de acesso, a ferramenta foi instalada localmente em .etapa0-deps/. Essa pasta fica fora do histórico.
- CATALOGO.md foi atualizado, PROGRESSO.md foi criado e FILA.md reuniu a fila e opções iniciais de textos.
- O índice de manuscritos da Study Edition foi consultado nas páginas impressas 1311 a 1324, correspondentes às páginas 1336 a 1349 do PDF. A página inicial do índice também foi conferida em imagem. Isso identificou opções de leitura; não constitui revisão completa das transcrições de todos esses textos.
- Registro da Etapa 0 no histórico: de8fec2. Manifesto: _arquivo-chatgpt/etapa-0-manifesto.json.

## 05/12/2026: escolha de 1QS e proposta de HTML

- Walber escolheu a opção A, Regra da Comunidade, testemunho 1QS. A escolha foi registrada na F20.
- A unidade inicial será a coluna I, submetida a Walber para ajuste de estilo antes da continuação.
- Fonte: 01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf. O início da coluna I foi localizado e conferido na imagem da página impressa 70, página 95 do PDF. O inglês de apoio está na página seguinte.
- A extração de amostra do PDF mostrou numeração e trechos distribuídos em uma ordem que exige recomposição e conferência contra a imagem. Ainda não foi preparado um original completo, uma linha do rolo por registro.
- Ainda não houve tradução entregue, análise completa da coluna, consulta dos verbetes do Klein para essa coluna ou comparação final com o inglês de apoio.
- Walber pediu considerar HTML para leitura e conferência. Foi proposto HTML local complementar ao Markdown, com original acima da tradução, fonte identificada, data, estado e notas acessíveis por links.
- Continua pendente a organização da apresentação: A, índice geral e uma página por coluna/capítulo; ou B, uma página por livro. A recomendação apresentada foi A. A resposta A anterior escolheu o livro e não aprovou essa organização do HTML.

## 05/12/2026: documentação permanente e ponytail

- Walber determinou documentar o trabalho e registrar, ao fim da tradução de cada material, as lições úteis para traduções futuras. A instrução foi registrada na F21.
- Foram criados este diário e LICOES.md. AGENTS.md passou a exigir sua manutenção e o balanço final por material.
- A habilidade ponytail já foi encontrada e lida em C:/Users/walbe/.codex/skills/ponytail/SKILL.md. Ela está disponível neste ambiente; não foi necessária uma instalação ou cópia adicional dentro do projeto.
- Seu uso nas tarefas técnicas foi registrado, mantendo todas as exigências linguísticas de AGENTS.md.
- As lições registradas até agora decorrem da organização e da preparação. Não há material traduzido e concluído do qual se possa relatar um balanço linguístico.

## Como continuar o diário

Acrescentar uma entrada datada a cada sessão ou lote. Informar o material e a unidade trabalhada, ações efetivamente realizadas, arquivos alterados, referências consultadas, verificações e resultados, correções e pendências. Citar a decisão de Walber quando houver. Não registrar como executado algo apenas proposto ou planejado. As justificativas devem ser verificáveis nas fontes e nos arquivos do trabalho; não é necessário transcrever cada operação de ferramenta nem raciocínios internos.

## 05/12/2026: acompanhamento do andamento

- Walber pediu uma barra de status e perguntou quanto falta. A instrução de acompanhamento foi registrada na F23.
- Conferência: a pasta 05-traducao ainda estava sem entregas. A coluna I estava com 0/26 linhas traduzidas; localizar e visualizar a fonte não equivale a traduzir.
- Foi informada a limitação da ferramenta disponível: resumo de execução e atualizações no chat, sem controle de uma barra percentual fixa. Não foi criado painel externo ou automação.
- Será usado acompanhamento por etapas e contagens reais. A preparação linguística de 1QS foi retomada, independentemente da escolha de organização do HTML.

- A extração bruta da página 95 foi salva em 05-traducao/mar-morto/01-regra-da-comunidade/_trabalho/1qs-pagina-95-extracao-bruta.txt, com PREPARACAO.md identificando seu alcance e suas limitações. O quadro atual foi acrescentado a PROGRESSO.md. O Klein foi aberto para pesquisa preliminar; nenhum verbete foi ainda validado ou citado como consulta concluída para a coluna. A tradução continua em 0/26 linhas.

## 05/12/2026: tradução e conferência de 1QS I

- Walber mandou seguir em frente (F24) e ofereceu baixar livros ou dicionários que forem necessários (F25).
- A página 70 da edição, PDF 95, foi relida em imagem. As 26 linhas de I foram separadas das duas primeiras linhas de II, que estavam na mesma página.
- A transcrição de trabalho teve seus limites conferidos na imagem. Seu inventário de palavras foi comparado ao da extração; a checagem detectou dois ו que tinham sido acrescentados ao copiar levitas. A forma והלויים foi restaurada exatamente em I,19 e I,22. Depois, os inventários de palavras coincidiram.
- A análise de palavras, raízes, formas e funções das 26 linhas foi registrada antes de inserir o português.
- Foram abertos e consultados em imagem 33 verbetes ou grupos de verbetes do Klein hebraico, com as páginas impressas e do PDF registradas. Ver _trabalho/1qs-coluna-I-consultas.md.
- O rascunho direto do hebraico foi salvo antes da comparação, em _trabalho/1qs-coluna-I-rascunho-inicial.md.
- Depois, a fonte e a tradução foram relidas linha por linha, e o apoio inglês da p. 71, PDF 96, foi consultado para comparação. Essa página também foi vista em imagem.
- Foram mantidos, com justificativa, juízo, vingança, a imagem do crisol de provações, o plural salvações e a repetição de verdade. O apoio não foi usado para completar as lacunas nem para substituir a grafia do testemunho escolhido.
- Foram examinados os trechos paralelos em 4Q255 1 e 4Q256 II, nas páginas impressas 510 e 512, PDF 535 e 537. A diferença entre גבורתום em 1QS I,21 e גבורותיו em 4Q256 II,5 foi anotada; as leituras não foram misturadas.
- A revisão corrigiu o uso dos colchetes nas palavras parcialmente restauradas de I,25-26 e a expressão do infinitivo em I,15. O registro de conferência explica cada ajuste.
- A entrega 1qs-coluna-I.md reúne as 26 linhas, original acima do português, 15 notas e 7 entradas do material enviadas ao glossário. As entradas novas estão indicadas como propostas em uso no primeiro rascunho.
- Cinco pontos continuam marcados com [?]: I,1; I,9; I,21; I,23; I,26. O registro de revisão não declara essas dúvidas resolvidas.
- Estado ao entregar: rascunho conferido, aguardando avaliação de estilo de Walber. Não houve início da coluna II nem criação de HTML. A parada após a primeira unidade cumpre a instrução do projeto.

- Verificações finais: numeração I,1-26, correspondência entre dados e entrega, inventário de palavras do original, cinco marcadores de dúvida, 15 notas, 33 consultas e sete entradas no glossário conferidos. Fonte PDF e Klein conservaram seus SHA-256 do manifesto da Etapa 0. O resultado foi registrado em _trabalho/1qs-coluna-I-verificacao.json.


## 05/12/2026: aprovação do estilo e lote 1QS II-III

- Walber respondeu A à avaliação da primeira unidade: manter o estilo e continuar. Registrado na F26. A resposta não é aprovação do HTML nem resolução das cinco dúvidas de I.
- Executado lote de duas colunas, II e III, do mesmo testemunho 1QS. São 52 linhas novas; I-III somam 78 linhas. O restante do material não foi traduzido.
- Originais extraídos das páginas impressas 70, 72, 74 e 76, PDF 95, 97, 99 e 101. Os algarismos internos do texto indicam as linhas do rolo; a quebra da página impressa não serve para dividi-las.
- Registradas análises das 52 linhas antes do português. As imagens dos verbetes do Klein foram abertas para os 31 grupos distintos anotados no lote, com página impressa e PDF. Consultas sem resultado confirmatório foram identificadas como limite.
- Rascunhos independentes preservados antes da comparação com o inglês das páginas PDF 96, 98, 100 e 102. As extrações integrais desse apoio permanecem como consulta local, fora do histórico versionado; a entrega não reproduz sua tradução.
- Releitura contra o hebraico e comparação realizadas. Em III,2, tumulto recebeu [?], pois o apoio traz lodo e o Klein não confirmou esse valor para a grafia do manuscrito. Em III,9, limpeza do primeiro rascunho foi revista para quebrantamento [?], sem apresentar o sentido qumrânico como comprovado. Em III,16-17, a pontuação foi revista para a oração Em sua mão [estão] os juízos.
- Consultados localmente os originais paralelos de 4Q255 2, 4Q256 II-III e 4Q257 II-III, PDF 535, 537, 541 e 543. Variantes relevantes anotadas, sem misturá-las ao corpo de 1QS; não houve colação integral de todos os fragmentos.
- Ruach foi consultada e sua página completada no glossário; ruchot foi proposta para os plurais רוחות e רוחי. Mantidas as formas anteriores.
- Entregas com 16 notas em II e 21 em III. Dúvidas marcadas em quatro linhas de II e seis de III; III,3 contém mais de uma questão. Isto não é contagem de todas as interpretações alternativas.
- Verificadas as contagens, a numeração, o pareamento original/português e o inventário de letras hebraicas. Fonte e Klein mantêm o SHA-256 do manifesto da Etapa 0. Essas verificações não provam a correção filológica.
- Corrigido em FILA.md um caminho do Vaticanus com prefixo duplicado; o caminho simples foi conferido e o PDF existe. Nenhum arquivo de fonte foi modificado.
- PROGRESSO.md, CATALOGO.md, FILA.md, GLOSSARIO.md e LICOES.md atualizados. A documentação anterior do diário permanece como registro do estado de cada etapa.
- HTML continua pendente de organização. Coluna IV não iniciada. Não foi necessária instalação de ferramenta ou habilidade.

- Checagem final após os primeiros registros: acrescentadas sete consultas lexicais, totalizando 31 grupos no lote. Em III,13.19, origens foi revisto para gerações, por consulta de תולדה / תולדות no Klein p. 694 / PDF 710; explicação acrescentada na N21 de III. As contagens finais são 16 notas em II, 21 em III, 37 no lote.

- Referência adicional identificada em registros da SBL e Google Books: The Dictionary of Classical Hebrew, David J. A. Clines (ed.), edição integral DCH, volumes II (Beth-Waw) e VI (Samekh-Pe), para investigar דוכי e סאון. A SBL descreve a cobertura de manuscritos do Mar Morto. Trata-se de identificação de obra para pedir a Walber, não de consulta aos verbetes; nenhum volume foi baixado. URLs de identificação em PROGRESSO.md.


## 05/12/2026: referências revisáveis e dúvidas para outro projeto

- Walber respondeu A ao pedido dos volumes II e VI do DCH e disse que vai baixá-los. Registrado em F27; não houve recebimento, download ou consulta desses volumes nesta atualização.
- Walber orientou que o Klein pode conter erros e que as dúvidas sejam apenas marcadas agora, para revisão futura em outro projeto de tradução e revisão. Registrado em F28, sem atribuir infalibilidade a outro dicionário.
- Criado REVISAO-PENDENTE.md, índice com 16 ocorrências de [?] em 15 linhas das colunas I-III, remetendo às notas existentes. III,3 tem dois marcadores. As alternativas adicionais continuam nas notas.
- Preservados os três arquivos de tradução e os dados linguísticos. Nenhuma leitura foi reavaliada nem dúvida resolvida nesta etapa; não houve tradução de nova coluna.
- AGENTS.md, CATALOGO.md, GLOSSARIO.md e PROGRESSO.md atualizados para manter essa orientação nas próximas sessões. LICOES.md recebeu a distinção entre evidência lexical e validação.
- O sistema de validação foi reservado para trabalho futuro. Nesta etapa foi criado apenas um índice de pendências.


## 05/12/2026: livros acrescentados à pasta de dicionários

- Walber informou que colocou novos livros em 03-dicionarios. Identificados seis arquivos novos em relação ao catálogo: cinco PDFs e um DjVu.
- Abertas as páginas iniciais dos cinco PDFs. Confirmados DCH II (Beth-Waw, 1995, PDF 672 páginas) e DCH IV (Yodh-Lamedh, 1998, PDF 652 páginas), nas folhas de rosto. O VI solicitado não foi localizado na pasta.
- Identificados Biblical Lexicology: Hebrew and Greek (Bons, Joosten e Hunziker-Rodewald, 2015), Hebrew Handbook (LaSor, terceira edição indicada no verso, folha de rosto de 1961) e Sources for the Investigation of Meaning in the Hebrew Bible (Groom, tese de 2000, arquivo hebrew reference.pdf).
- DCH II tem texto extraível na amostra PDF 400; sua grafia hebraica deverá ser conferida na imagem durante a consulta. DCH IV não apresentou texto extraível nas amostras iniciais e PDF 400. O OCR de LaSor é insuficiente nas páginas iniciais. Não se extrapolou esse exame para garantir a integridade de todas as páginas.
- O arquivo de Gesenius é DjVu pelo cabeçalho; a edição e o conteúdo não foram abertos. Nenhum leitor/conversor DjVu foi encontrado nesta inspeção. Isso não impede a catalogação dos PDFs nem exige uma consulta ao Gesenius agora.
- Os seis arquivos foram preservados nos nomes e locais enviados por Walber. Seus SHA-256 foram conferidos novamente após a inspeção, conforme relação abaixo.
- Acrescentada exclusão de *.djvu ao histórico, como já ocorre com os livros PDF. Nenhum livro foi incluído no histórico.
- Atualizados CATALOGO.md, PROGRESSO.md, REVISAO-PENDENTE.md e a informação factual de F27; LICOES.md recebeu a confirmação de volumes pela página interna.
- Não foram consultados verbetes dos novos livros, alteradas as traduções ou resolvidas as 16 marcações de dúvida. A revisão futura segue a F28.

| Arquivo recebido | SHA-256 na inspeção |
|---|---|
| 03-dicionarios/biblical-lexicology-hebrew-and-greek-semantics-exegesis-translation-beihefte-zur-zeitschrift-fur-die-alttestamentliche-wissenschaft-443-3110312069-9783110312065_compress.pdf | 5e44430c72ad91455d1e7918c93170151238b739ffaf3c3f880b75c4d897bef7 |
| 03-dicionarios/Gesenius’ Hebrew Grammar ( etc.) (z-library.sk, 1lib.sk, z-lib.sk).djvu | 595a8ff3df62622a82aa8d6b70c334a143669a8e365567946f0e78b2cd99772b |
| 03-dicionarios/Hebrew handbook  analytical study of the Hebrew text of Esther (with extensive references to the grammar) Grammar and basic… (La Sor, William Sanford) (z-library.sk, 1lib.sk, z-lib.sk).pdf | a078e7d20493c936a7a5e0313f8e1de6e8e202ff264152e4db1f281d45289fbf |
| 03-dicionarios/hebrew reference.pdf | df31e5a8f951bb3362d8ec33e080e8aae235e2c6215fbe5ca2aa8c223ac46769 |
| 03-dicionarios/The dictionary of classical Hebrew (Clines, David J. A. etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf | ea1513160c8d6f79934ad4fb8c522b7328ef6a25b5470e212a312473d7b1f0bd |
| 03-dicionarios/The Dictionary of Classical Hebrew Yodh-Lamedh (David J. A. Clines) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 2873c5448bc723aa9fd6b42266b56cbdc11247abb4586ae4040c510d5def587a |


## 05/12/2026: recebimento complementar do DCH VI e de Gesenius em PDF

- Walber informou que colocou o volume procurado na pasta. A inspeção encontrou dois PDFs novos.
- DCH VI, Samekh-Pe: 1.003 páginas PDF; edição Sheffield Phoenix Press de 2011, ISBN 978-1-907534-44-7. A página de dados informa a publicação original em capa dura em 2007. Volume, cobertura e edição conferidos nas imagens das páginas PDF 4-6.
- Gesenius' Hebrew Grammar: 626 páginas PDF; segunda edição inglesa, revista por A. E. Cowley conforme a 28ª edição alemã de Kautzsch (1909). A página de dados registra segunda edição inglesa de 1910 e reimpressões até 1956. Imagens das páginas PDF 5-6 lidas. Não foi presumida equivalência com o arquivo DjVu, que continua sem abertura.
- A amostra da página PDF 400 contém texto extraível em ambos; a inspeção amostral não comprova a qualidade de todos os verbetes ou parágrafos, e o hebraico deverá ser conferido na imagem ao consultar.
- Arquivos preservados com nomes e caminhos enviados por Walber, sem renomeação, movimento ou edição. SHA-256 conferidos depois da inspeção, na relação abaixo.
- CATALOGO.md, PROGRESSO.md e REVISAO-PENDENTE.md atualizados para registrar que os volumes II e VI solicitados estão recebidos. Atualização factual acrescida à F27. A lição L014 teve sua cronologia esclarecida.
- Não houve consulta de verbetes para rever 1QS, tradução de nova coluna ou resolução de dúvidas. Permanecem os 16 marcadores em 15 linhas; o sistema de validação continua reservado ao projeto futuro.

| Arquivo recebido | SHA-256 |
|---|---|
| 03-dicionarios/Gesenius Hebrew Grammar (Heinrich Friedrich Wilhelm Gesenius etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 28a42ed1f001c66d14fc95d0c888c2f424a168e3d34c01748efad366440fde69 |
| 03-dicionarios/The Dictionary of Classical Hebrew Sameh-Pe (David J. A. Clines) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 407495021b295b5c6cc44fe32fed32087e5f84761e64f36006aca0403f6f8177 |

## 05/12/2026: aplicação efetiva do DCH II, VI e de Gesenius

Pedido: Walber determinou usar agora as fontes que havia obtido; registrado como F29, mantendo F28.

Ações e evidências:
- Leitura visual de DCH II p. 437 / PDF 441, דכי II, e DCH VI p. 103 / PDF 104, סאון. Ambos citam expressamente as linhas de 1QS em questão. A primeira página de verbetes do VI não mostra número; foi localizada entre as páginas numeradas 102 e 104. A numeração impressa do II foi lida na imagem, sem supor deslocamento fixo a partir das páginas iniciais.
- GKC §117 ii e kk, p. 371-372 / PDF 395-396, lido para testar a possibilidade de segundo acusativo com נתן em II,5-6.
- Original de III,2 e III,9 reaberto na imagem da Study Edition p. 74 / PDF 99. Comparação localizada retomada com o apoio p. 75 / PDF 100. Não se fez nova colação de testemunhos nem revisão integral de todas as colunas nesta sessão.
- Duas correções de proposta: em III,2, tumulto [?] passou a propósito [?]; em III,9, quebrantamento [?] passou a pureza [?]. A aproximação anterior com שאון e a derivação de quebrantar tinham apoio insuficiente; isso está explicitado nas notas. Não se atribuiu a entrada vizinha de sujeira do DCH VI a 1QS.
- II N4 ampliada: falta de ל não impede um predicativo do objeto. A construção bíblica documentada não resolve sozinha a frase qumrânica, que continua com [?].
- Original, numeração e rascunhos iniciais preservados. Reanálises em apêndices datados e nos dados atuais; notas III N2/N10 e II N4 atualizadas nas entregas. As três fontes novas mantiveram os SHA-256 registrados no recebimento.
- Relatório completo: 05-traducao/mar-morto/01-regra-da-comunidade/_trabalho/1qs-consultas-novas-fontes.md. Atualizados CATALOGO, DECISOES, GLOSSARIO, PROGRESSO, REVISAO-PENDENTE, LICOES e registros de trabalho pertinentes.
- Escopo: duas linhas portuguesas alteradas, três notas ampliadas; nenhuma linha nova traduzida. Mantidos 78 linhas, 16 marcadores em 15 linhas e os 16 identificadores de revisão futura.
- Pendências: validação contextual posterior por Walber, demais dúvidas do índice, continuação de 1QS. DCH IV e livros metodológicos não foram usados para decisões lexicais nesta sessão. Não foi criado sistema de validação nem balanço final do tratado.
- Conferência final executada: numeração de 1 a 26 em cada coluna; texto e notas coincidentes entre entregas e dados; originais e rascunhos iniciais idênticos ao registro anterior; somente III,2 e III,9 alteradas no português; 78 linhas, 16 marcadores em 15 linhas e 16 identificadores preservados. Verificações de integridade não demonstram correção filológica definitiva.

## 05/12/2026: continuação de 1QS, lote IV-V

Autorização: Walber pediu seguir em frente e reiterou continue durante o trabalho. F30 registra a continuação do mesmo livro e testemunho; lote de duas colunas escolhido pelo agente, conforme o limite do projeto.

- Leituras iniciais: catálogo, decisões, glossário e progresso, seguidas das entradas recentes do diário e lições. Mantidos estilo de F26, consulta efetiva de F29 e dúvidas para revisão futura de F28.
- Texto-base: Study Edition, segunda edição, 1999. IV,1-26 nas p. 76 e 78 / PDF 101 e 103; V,1-26 nas p. 78, 80 e 82 / PDF 103, 105 e 107.
- Extraídas por posição as 52 linhas do rolo. As imagens foram lidas e recortes ampliados corrigiram a atribuição de letras acima da linha, sem emendar consoantes da fonte. Arquivos originais por linha e análise de cada linha salvos antes do português.
- Consultas: 38 grupos distintos do Klein, com páginas e limites nos dois arquivos de consultas. DCH VI p. 564 / PDF 565, ערמה em IV,6.11; p. 125 / PDF 126, סוד em IV,6. DCH II p. 198 / PDF 202, Aharon na construção filhos de, com citação de V,21. DCH IV e Gesenius não foram usados para novas conclusões deste lote.
- Produzido e preservado o rascunho independente; relidas as 52 linhas contra as imagens antes da comparação inglesa. Apoio: p. 77, 79, 81 e 83 / PDF 102, 104, 106 e 108, recortado às unidades trabalhadas; a continuação VI,1 foi vista apenas para conferir a frase final de V.
- Correções na releitura: pontuação de IV,1; divisão entre lacuna e suplemento em IV,26; relação de ב com os bens em V,20; retirada de um examinador individual não estabelecido em V,23-24. Depois da comparação, corrigida a ligação El de vinganças em IV,12 e acrescentada a dúvida de מבני איש, estrutura ou dentre os filhos, em IV,20. Os rascunhos anteriores ficaram preservados.
- Colação localizada nas imagens de 4Q257 V, p. 518 / PDF 543; 4Q256 IX, p. 512 e 514 / PDF 537 e 539; 4Q258 I-II, p. 518 e 520 / PDF 543 e 545; 4Q261 fragmento 1, p. 540 / PDF 565. Diferenças de abertura, autoridade, local de avaliação e repetição de instrução nas notas. Não é colação integral de todos os fragmentos.
- Entregas: 1qs-coluna-IV.md e 1qs-coluna-V.md na pasta da Regra da Comunidade. Registros _trabalho/: original, análise inicial, consultas, rascunho inicial, dados atuais, conferência e verificação de cada coluna.
- Notas: IV, 22; V, 19. Glossário: Tsadoq, Aharon e Elyon propostos; shamayim e אדם receberam páginas efetivamente consultadas; variações de ערמה, תכון e פקד justificadas.
- Revisão futura: 17 ocorrências novas de [?] em 16 linhas, com dois itens independentes em IV,20. Mantidos os 16 itens anteriores. Total de 1QS: 130 linhas, I-V, com 33 marcadores em 31 linhas, em rascunho com aprovação filológica pendente.
- Lições L016-L019 registram os limites de extração, variação contextual, consulta de nomes e uso de paralelos. O material completo ainda não terminou, portanto não foi escrito balanço final.
- Pendências: coluna VI em diante, revisão futura dos itens assinalados e organização do HTML. Nenhuma decisão de formato foi inferida da autorização para continuar a tradução.
- Verificação final executada: 26 linhas por coluna, análise e português presentes em todas as 52 linhas novas, texto/notas coincidentes com os dados e originais por linha; inventário de 3.416 letras do lote igual ao PDF; 130 linhas no total, 33 marcadores em 31 linhas e 33 identificadores únicos de revisão. Os quatro PDFs usados mantiveram os SHA-256 anteriores. Arquivos de apoio inglês permanecem fora do histórico. Essas verificações não constituem aprovação filológica.

## 05-06/12/2026: continuação de 1QS, colunas VI e VII

- Autorização: Walber disse siga, mantendo F30, o estilo F26 e a revisão futura F28. O lote foi iniciado em 05/12 e encerrado em 06/12/2026. Nenhuma nova escolha de livro, testemunho ou organização de HTML foi inferida.
- Leituras de retomada: CATALOGO.md, DECISOES.md, GLOSSARIO.md, PROGRESSO.md, entradas recentes de DIARIO.md e LICOES.md. A habilidade ponytail continuou disponível, sem instalação adicional.
- Fonte: hebraico local da Study Edition, segunda edição de 1999, VI p. 82,84 / PDF 107,109; VII p. 86,88 / PDF 111,113. As quatro páginas foram abertas em imagem, com recortes ampliados para as inserções.
- Numeração conferida: VI tem 27 linhas; VII tem 25 linhas textuais, além dos espaços 7a e 7b. São 52 linhas textuais e dois registros sem palavras, não 54 linhas de tradução.
- Extração: a seleção de baselines inicialmente deslocou letras e uma palavra supralinear. Em VI foram recolocadas, entre outras, letras de והבינהו, מולאת, טוהרה e ויהי. Em VII, יתרמה foi transferido de 5 para 6, depois de ברעהו; a hipótese inicial de condição sem verbo foi retirada. O waw de חודשים em VII,8 foi reposto dentro do cancelamento após a contagem detectar a falta e a imagem localizar a letra. O início de VIII foi excluído do recorte de VII.
- Método: 52 análises de linhas textuais e duas descrições de espaços foram registradas antes das propostas portuguesas. Os arquivos -analise.md conservam as hipóteses iniciais e as correções posteriores identificadas. Os -rascunho-inicial.md foram salvos antes da abertura do apoio inglês deste lote.
- Consultas: 28 grupos lexicais do Klein hebraico lidos nas imagens e documentados em -consultas.md. Entre os verbetes decisivos: בקר p. 81 / PDF 97; תירוש p. 701 / PDF 717; טהרה p. 240 / PDF 256; משקה p. 394 / PDF 410; ענש p. 477-478 / PDF 493-494; יסוד p. 260 / PDF 276; מרה p. 383 / PDF 399; ישע p. 266 / PDF 282; אנוש p. 39 / PDF 55; פוח p. 496 / PDF 512. Resultados negativos, buscas insuficientes e reutilização de consultas anteriores foram distinguidos. Não houve nova consulta do DCH ou da GKC neste lote.
- Correção lexical: a hipótese esvoaçando para פוח foi abandonada após abrir o verbete de pessoa com roupas esfarrapadas. O referente passou a ele. A marca [?] conserva o limite da aplicação ao contexto de 1QS; a consulta não foi declarada validação.
- Fidelidade: a repetição de VI,5-6 foi conservada apesar da exclusão proposta pelos editores. As correções do próprio copista em VII,8 e 20 foram tratadas separadamente: sessenta dias, um ano e bebida representam o estado corrigido. Cancelamentos não se tornaram lacunas portuguesas.
- Apoio: comparação posterior com o inglês da mesma edição, PDF 108,110,112,114, limitado às unidades trabalhadas. As páginas têm continuidades de V e VIII, mas VIII não foi traduzida. O português foi relido contra o hebraico após a comparação. Originais, propostas e notas estão nos arquivos de cada coluna.
- Correções de tradução documentadas: precedência de fala em VI,10-12; lote no lugar de sorte para manter o glossário; retirada da duplicação de um no final de VI; retirada de inteiro acrescentado em VII,3 e 5; revisão de באמרות como rebelando-se [?] com alternativa palavras; dativo ou negação em לוא de VI,27; montante [?] para ברושו, retirando hipótese de kaf omitido.
- Diferenças do apoio mantidas e justificadas: pureza [?] em vez de preencher alimento puro; investigação comunitária [?]; pessoa/vida em VII,3 sem inserir sentença de morte; gritar [?] ou insultar; engano [?] ou negligência; gravemente enfermo para אנוש em VII,12; gesto da mão em VII,15 ainda incerto.
- Colação localizada nas imagens: 4Q256 XI, p. 514 / PDF 539; 4Q258 II-III, p. 520,522 / PDF 545,547; 4Q259 I-II, p. 528,530 / PDF 553,555; 4Q261 fragmentos 3,5,6, p. 540 / PDF 565; 4Q263, p. 542,544 / PDF 567,569. Não é colação integral nem adoção de todos os paralelos como mesmo texto.
- Variantes de sentido anotadas: dormir recebe 30 dias em 1QS VII,10, seis me[ses] em 4Q259 I,6-7 e 60 dias em 4Q261 fragmento 5,2-3. Exposição da nudez recebe 30 dias em 1QS VII,14 e 60 dias em 4Q259 I,12-13. As partes restauradas do paralelo foram identificadas; nenhuma pena foi transportada ao corpo de 1QS.
- Entregas: 1qs-coluna-VI.md e 1qs-coluna-VII.md. Registros por unidade em _trabalho/: original, análise, consultas, rascunho inicial, dados, conferência, verificação e índice de revisão com original e português completos.
- Notas: VI,20; VII,23. Dúvidas novas: 24 marcadores em 21 linhas; VI,26, VII,3 e VII,6 têm dois cada uma. Total de I-VII: 182 linhas textuais, dois espaços registrados, 57 marcadores em 52 linhas. As 33 ocorrências anteriores continuam abertas.
- Glossário: proposta mevaqqer; registros de muitos, dinheiro, mosto, bebida, penalizar, posição, pureza, fundamento e contextos de אנוש e פוח. Não houve nova forma aprovada por Walber nesta continuação.
- Sumários corrigidos: FILA.md e PROGRESSO.md indicam I-VII. A abertura de CATALOGO.md, ainda em I-III, foi atualizada. DECISOES.md registra a continuação na F30 sem transformá-la em aprovação filológica.
- Verificação: numeração, texto e notas das entregas comparados aos dados; original TXT comparado aos dados; cada pendência nova conserva original e proposta completos. Inventário: VI 1.797 letras, VII 1.380, total 3.177, igual ao recorte do PDF. A igualdade não prova posição nem sentido; as inserções foram lidas nas imagens.
- Integridade: fonte, Klein e os dois volumes DCH registrados na verificação anterior conservaram seus quatro SHA-256. Foram abertos apenas para leitura. O DCH não foi consultado linguisticamente neste lote; o hash apenas documenta preservação.
- Aprendizado: L020-L024 registram numeração variável, camadas de correção, limite do inventário, localização do verbete e diferenças entre penas.
- Pendências: coluna VIII em diante; revisão futura das interpretações; organização do HTML. 1QS ainda não foi concluído, portanto balanco.md final não foi escrito. O sistema de validação continua para outro projeto.

## 06/12/2026: 1QS VIII-IX e entrega do HTML de leitura

- Autorização: Walber disse pode seguir; continuidade registrada na F30 de DECISOES.md. Lote de duas unidades do mesmo testemunho, dentro do limite de cinco. Não houve escolha de outro texto nem aprovação filológica implícita.
- Retomada: lidos AGENTS.md, CATALOGO.md, DECISOES.md, GLOSSARIO.md, PROGRESSO.md, entradas recentes do diário e lições pertinentes. A habilidade ponytail já estava disponível; não foi instalada novamente. A solução técnica do HTML usa apenas a biblioteca padrão do Python.
- Fonte: transcrição hebraica local de 1QS na Study Edition, segunda edição, 1999. VIII: p. 88,90 / PDF 113,115, 27 linhas. IX: p. 90,92 / PDF 115,117, 26 linhas. Total novo: 53 linhas. As imagens e as ampliações foram abertas para conferir números, inserções, cancelamentos e a representação do nome divino.
- Método: originais e análises de todas as linhas salvos antes do português. Cada análise registra palavras, raízes e formas relevantes, função e dificuldades. Rascunhos independentes preservados em -rascunho-inicial.md antes da nova consulta ao inglês deste lote. Houve releitura contra o hebraico antes e depois do apoio.
- Consultas novas: 40 grupos lexicais distintos, sendo 39 do Klein e um grupo do DCH VI, efetivamente lidos nas imagens. Cada unidade tem -consultas.md com páginas impressas e do PDF, resultados, limites e buscas negativas. Consultas anteriores reutilizadas foram identificadas como anteriores, sem alegar nova abertura.
- DCH VI aplicado: סוד I-II, p. 125-128 / PDF 126-129. O verbete inclui 1QS VIII,5 na discussão de conselho e de fundamento. Proposta fundamento [?] registrada como exceção contextual no glossário, sem trocar a grafia por יסוד nem reescrever ocorrências anteriores.
- Klein decisivo: רצה/רצון p. 626-627 / PDF 642-643; עשה p. 488 / PDF 504; מצרף p. 377 / PDF 393 e צרף p. 557 / PDF 573; משיח e משכיל p. 391 / PDF 407; תרומה p. 717 / PDF 733; למד p. 302 / PDF 318 e מדד p. 318 / PDF 334; שאל p. 634 / PDF 650; חוש p. 211 / PDF 227. As dúvidas permanecem quando o verbete não resolve o contexto ou a forma.
- Nomes e formas: YHWH em VIII,14 segue F10 para o sinal substitutivo de quatro marcas; a transcrição imprime **** e não as quatro letras nessa linha. Elohim recebe sua primeira ocorrência efetivamente traduzida em 1QS e consulta preenchida, sem declarar Gênesis traduzido. Propostas novas: meshiche, ungidos de, plural construto; terumah, contribuição. Formas já registradas foram reutilizadas.
- Fidelidade e revisões: pelos que fazem juízo [?] em VIII,3 recuperou a forma participial apagada no primeiro rascunho atos de juízo. Vontade [?] em VIII,6 substituiu aceitação, preservada como alternativa. Não julgará homem algum em VIII,25 tornou clara a negativa portuguesa sem resolver a ambiguidade de sujeito/objeto. Em IX,5, os nomes de oferta voltaram à relação construta; em IX,25, terá prazer [?] substituiu agradará, com a referência pronominal ainda aberta.
- Diferenças do apoio mantidas: satisfazer a culpa [?] e pelos que fazem juízo [?], em vez de normalizar tudo como expiação por atos; não se apressarão [a sair] de seu lugar [?]; [mais] que a carne [?], com sem a carne como alternativa; medir [?], com aprender como alternativa; seus fazedores [?], com seu Criador como alternativa contextual. Nenhuma hipótese foi apresentada como certeza só por divergir do inglês.
- Apoio posterior: inglês da mesma edição, PDF 114,116,118. As páginas incluem finais de VII e continuidades, mas só VIII-IX foram traduzidas neste lote. Texto-base e imagens originais permaneceram acima do apoio na decisão das propostas.
- Colação localizada: 4Q258 VI-VIII, p. 522-524 / PDF 547,549; 4Q259 II-III, p. 528-530 / PDF 553,555. O começo de 4Q258 IX, p. 526 / PDF 551, serviu para localizar a continuidade, não para traduzir 1QS X. Em 4Q258 VI,3 há conhecimento eterno; em 4Q259 III,4, caminho da verdade; em III,5, יהוה por extenso. As diferenças ficaram nas notas.
- Diferença de extensão: a junção preservada em 4Q259 III,6-7 passa de Mosheh aos estatutos do maskil, sem a sequência equivalente a 1QS VIII,16-IX,11. Não foi tratada como lacuna do paralelo, prova de anterioridade ou autorização para suprimir a espera pelo profeta e pelos ungidos de 1QS.
- Entregas linguísticas: 1qs-coluna-VIII.md e 1qs-coluna-IX.md, com 28 notas cada. Cada unidade tem original, análise, consultas, rascunho independente, dados, conferência, inventário e pendências com original e proposta completos em _trabalho/.
- Revisão futura: 32 marcadores novos em 25 linhas, VIII com 18 em 14 linhas e IX com 14 em 11. Os 57 itens anteriores continuam abertos. Total I-IX: 235 linhas textuais e dois espaços adicionais registrados; 89 marcadores em 77 linhas. O índice geral conserva um ID por ocorrência e referências às notas.
- Verificação material: numeração, original TXT, Markdown, dados e notas conferidos; 32 itens novos preservam original e português completos, motivo e nota. Inventário hebraico: VIII 1.301, IX 1.394, total 2.695, igual ao extraído pela linha de base dos segmentos. As inserções foram verificadas visualmente, pois igualdade de contagem não prova posição nem sentido.
- Correção do recorte de conferência: o corte por caixas de caracteres havia capturado três lamed da linha IX,1 no limite inferior de VIII. A seleção pela origem/linha de base dos segmentos excluiu as hastes da unidade seguinte e conferiu com o original salvo; nenhuma letra foi acrescentada ou retirada do original para forçar a igualdade.
- Preservação: os quatro SHA-256 do registro anterior permaneceram iguais: Study Edition, Klein, DCH II e DCH VI. DCH II não foi consultado linguisticamente neste lote; sua presença na verificação registra apenas integridade. Arquivos de referência foram abertos só para leitura.

### Pedido de HTML e conferência da cópia

- Durante o lote, Walber perguntou onde estava o HTML para ler. Foi informado de que o arquivo ainda não existia. O pedido de acesso imediato foi registrado em DECISOES.md e atendido com 1qs-leitura.html, na mesma pasta das entregas.
- A cópia reúne I-IX com original acima do português, navegação por coluna, notas, numeração e dúvidas destacadas. O estado de rascunho e a aprovação filológica pendente ficam visíveis. Funciona sem conexão e sem fontes, imagens ou programas externos carregados pela página.
- Gerador reutilizável: ferramentas/gerar-html-1qs.py. Lê os dados existentes na ordem I-XI, inclui apenas unidades já disponíveis e calcula a quantidade de linhas textuais. Não mantém uma segunda tradução escrita manualmente no HTML.
- Na primeira geração, a coluna I apresentou estrutura de notas diferente: titulo em vez de id/linhas. O diagnóstico identificou a diferença nos dados; o gerador passou a aproveitar o título existente, sem alterar os dados antigos. A geração seguinte concluiu.
- Conferência textual: os 237 registros, incluindo dois espaços, conservaram os originais e as propostas; 192 notas incluídas, 89 marcadores no português, identificadores únicos e ligações internas válidas. Direção hebraica separada da portuguesa. Resultado em _trabalho/1qs-html-verificacao.json.
- Prévia visual de mesa: arquivo aberto no Microsoft Edge sem janela e captura 1200 x 1000 inspecionada. Título, estado, navegação e primeiro original/português visíveis. Capturas estreitas e na âncora foram inconclusivas; não se declarou teste em celular aprovado. Isso não alterou a conferência de correspondência do texto.
- A cópia HTML foi entregue no chat por ligação local antes do encerramento dos registros do lote. O formato não atribui a Walber uma nova escolha editorial não feita; atende o pedido com a disposição já fixada em F16.

### Registros e pendências do lote

- PROGRESSO.md, CATALOGO.md, FILA.md, GLOSSARIO.md e REVISAO-PENDENTE.md atualizados. O quadro anterior VI-VII foi identificado como histórico. A seção de materiais concluídos de LICOES.md foi corrigida de I-V para o estado atual, I-IX.
- Lições L025-L029: polissemia e exceção explícita, plural construto do termo preservado, diferença de extensão em junção legível, correspondência da cópia HTML e limites geométricos da extração de PDF. Todas têm evidência e limites; nenhuma altera as decisões editoriais gerais.
- Restam 1QS X-XI, revisão futura das dúvidas e aprovação filológica. O balanço final será escrito depois do término da tradução e revisão do tratado; não foi antecipado. O sistema futuro de validação não foi implementado.
- O commit deste lote reúne as duas unidades, a documentação, o HTML e seu gerador. O identificador efetivo fica no histórico do git, sem referência circular inventada no conteúdo do próprio commit.

## 06/12/2026: 1QS X-XI, HTML integral e balanço

### Autorização, leituras e alcance

- Walber disse siga em frente depois da entrega de VIII-IX e do HTML. A continuidade foi registrada em DECISOES.md junto da F30. Não é escolha de outro livro.
- Foram consultados os registros iniciais exigidos pelo projeto, as entradas recentes deste diário e as lições pertinentes. Ponytail já disponível foi mantida nas tarefas técnicas; não houve instalação.
- O lote abrange somente X,1-26 e XI,1-22, 48 linhas textuais. PDF 125 foi visto para estabelecer o limite com 1QSa, que não foi traduzido.

### Fonte, extração e análise

- Texto-base: transcrição hebraica da Study Edition, segunda edição, 1999. X, p. 94,96 / PDF 119,121; XI, p. 96,98 / PDF 121,123. Original extraído para arquivos -original.txt e reconstruído contra as imagens.
- O agrupamento por caixas de palavras capturou número de linha e pontuação afastada numa caixa só. A reconstrução passou a usar caracteres posicionados, agrupados pela origem/linha de base, e leitura da imagem para a numeração. O número 7 foi um dos pontos que exigiram essa distinção.
- X,19: shin supralinear em שחת e correção após cancelamento, mantendo aleph ativo para formar אתפוש. X,24: pe supralinear em אס{ת}פר, forma ativa אספר.
- XI,6-7: waw em מאנוש, resh em לאש{.}ר, lamed em וינחיל{י}ם e cancelamento do segundo yod. XI,20: he pertence a בן האדם, não à linha 21. As propostas editoriais de XI,10 e XI,21 foram distinguidas de inserções do copista.
- As 48 análises foram salvas antes do português. O complemento sobre אמתכה, tua serva, foi registrado antes da tradução e do apoio; as hipóteses iniciais continuam visíveis, sem serem apresentadas como conclusões.
- Inventário por origem dos segmentos: X 1.565 letras; XI 1.308; total 2.873, coincidente com o salvo. Este controle não prova posição nem sentido.

### Consultas efetivas e tradução

- As páginas necessárias foram abertas em imagem; os índices de texto do Klein e do DCH serviram para localizar verbetes. Arquivos 01-fontes e 03-dicionarios só foram lidos.
- DCH II p. 137-138 / PDF 141-142: בחר e as formas הבחרה/אבחרה, primeira pessoa; p. 267-268 / PDF 271-272: ברך e הברכנו, primeira pessoa Piel. As grafias de X não foram emendadas por hábito.
- DCH VI p. 431 / PDF 432: עלת, hipótese de abreviação de עלתבל, sobre o mundo. A proposta mantém colchetes e [?]; não é significado comprovado.
- Klein: תקופה p. 714 / PDF 730; זבול p. 193 / PDF 209; מסר p. 363 / PDF 379; אות p. 15 / PDF 31; שבוע p. 635 / PDF 651; דרור p. 132 / PDF 148; כנור p. 280 / PDF 296; נבל p. 402 / PDF 418; חליל p. 218 / PDF 234.
- Outras consultas do Klein: פלא p. 507 / PDF 523 e ידה p. 254 / PDF 270; שוח p. 644 / PDF 660 e שיח p. 654 / PDF 670; נחם/נחל p. 411 / PDF 427; נכאים p. 415 / PDF 431; נדה/נדכא p. 405 / PDF 421; נפתל p. 423 / PDF 439; תושיה p. 696 / PDF 712; שוך p. 645 / PDF 661; רכן p. 618 / PDF 634.
- XI: מטה p. 338 / PDF 354; מקוה p. 378 / PDF 394; מבנה/מבני p. 312 / PDF 328; אמה p. 34 / PDF 50; אור p. 14 / PDF 30; גבל, entrada adjetiva, p. 89 / PDF 105; קרוץ, entrada com remissão, p. 592 / PDF 608; תשוקה p. 720 / PDF 736; יוצר p. 257 / PDF 273 e יצר p. 263 / PDF 279. Não foram declaradas como lidas as continuações verbais não abertas.
- Consultas complementares: מערכת p. 368 / PDF 384; כחש p. 275 / PDF 291; ענוה p. 477 / PDF 493; שוב p. 643 / PDF 659; זעזע p. 201 / PDF 217. Reabertos ברך p. 85 / PDF 101, אחזה p. 17 / PDF 33, אנוש p. 39 / PDF 55, מהר p. 322 / PDF 338, רמה p. 619 / PDF 635, Elyon p. 473 / PDF 489 e terumah p. 717 / PDF 733.
- Buscas sem localizar a entrada pretendida ou a forma exata ficaram separadas dos resultados positivos nas consultas: מסר PDF 378; נבל PDF 417; תושיה PDF 715; מבנית PDF 329-330; אור PDF 22; אמה PDF 48; שוב PDF 658. צירוק não apareceu como entrada exata na passagem Klein p. 547-548 / PDF 563-564, nem na busca errada p. 554-555 / PDF 570-571.
- Foram reutilizadas, com identificação de consulta anterior, páginas de El, ruach, shamayim, Beliyyaal, רצה/רצון, סמוך, טהר e סוד. Não houve nova consulta ao GKC ou DCH IV.
- O português independente das 48 linhas foi salvo em -rascunho-inicial.md antes de abrir o inglês das páginas PDF 120,122,124. A análise e o apoio não foram misturados retrospectivamente.

### Releitura, apoio e variantes

- As 48 linhas foram relidas contra o original e comparadas com o apoio. As notas registram correções e divergências, sem tratar o inglês como fonte da tradução.
- Correções: semanas para septênios em X,7-8; disposição para fileira [?] em X,14; reformulação ainda duvidosa de בהפלא מודה em X,16; negação de culpa para mentira culpável [?] em X,22; vara para desvio [?] em XI,2; relação sabedoria/conhecimento em XI,6; negativa nada se fará em XI,17.
- Corrigidos os limites portugueses: com no começo de X,10; E, se abrir no começo de XI,13; meu juízo no começo de XI,14; bênção em XI,15. Não houve mudança no original para ajustar o português.
- Divergências mantidas e justificadas: minha luz em XI,3, contra sua luz do apoio; curvados em XI,1; reservatório [?] em XI,6; leitura reflexiva de consolo em X,21; perfeitos de XI,13-14 marcados [?]; termo tsiruq [?] em XI,21, sem copiar a tradução inglesa saliva cuspida.
- Colação localizada: 4Q256 XIX-XX, p. 514-516 / PDF 539,541; 4Q258 VIII-X, p. 524-526 / PDF 549,551; 4Q260 II-V, p. 538 / PDF 563; 4Q264, p. 544 / PDF 569. Imagens e recortes foram lidos. Restaurações dos paralelos não foram apresentadas como texto integralmente conservado nem importadas para 1QS.
- As entregas novas têm 28 notas em X e 30 em XI. As consultas e as conferências por linha apontam as páginas, escolhas e limites.

### Entregas, índices e verificações

- Entregues 1qs-coluna-X.md e 1qs-coluna-XI.md. A pasta _trabalho conserva originais, análises, consultas, rascunhos anteriores ao apoio, dados finais, conferências, pendências e verificações.
- Novas pendências: X, 15 ocorrências em 14 linhas; XI, 19 em 15. Total do lote: 34 em 29 linhas. Os 89 itens anteriores continuam abertos; total integral: 123 ocorrências em 106 linhas.
- Cada item novo preserva original e proposta completos, posição do marcador na linha, motivo e nota. O índice geral contém 123 IDs únicos, incluindo quatro IDs antigos com sufixos a/b. O primeiro verificador não aceitava esses sufixos e contou 119; a checagem foi corrigida sem mudar os IDs históricos.
- O HTML foi regenerado a partir dos dados: I-XI, 285 registros, 283 linhas textuais e dois espaços adicionais, 250 notas. Conferência confirmou correspondência exata de originais, português e texto das notas, navegação válida, IDs únicos, hebraico RTL e português LTR, sem dependências externas.
- A tentativa de nova captura de mesa no Edge atingiu o limite de 25 segundos sem gerar imagem. Não foi declarada inspeção visual da versão I-XI. A prévia I-IX fora conferida no lote anterior; as capturas estreitas anteriores continuam inconclusivas. A falha da captura não altera a correspondência textual conferida.
- Os quatro SHA-256, Study Edition, Klein, DCH II e DCH VI, coincidiram com os registros anteriores. UTF-8, ausência de caractere substituto e de travessão longo foram conferidos nos arquivos do lote e registros pertinentes.
- CATALOGO.md, FILA.md, GLOSSARIO.md, PROGRESSO.md, REVISAO-PENDENTE.md e LICOES.md atualizados. balanco.md reúne os nove itens exigidos, com estado editorial explícito. Lições novas L030-L034 têm evidência, condições e limites.
- O registro final no histórico tem o assunto Traduz 1QS X-XI e encerra rascunho integral com HTML e balanco. O hash efetivo fica no histórico do commit, sem referência circular inventada.
- Rascunho integral encerrado; revisão filológica futura e aprovação integral de Walber permanecem pendentes. Nenhum sistema de validação foi implementado, nenhum novo livro foi escolhido e nenhuma mensagem foi enviada a terceiros.


## 06/12/2026: escolha e preparação do Gênesis Apócrifo

- Walber escolheu mar morto D: Gênesis Apócrifo, testemunho 1QapGen, conforme FILA.md. A escolha foi registrada em F31. Durante a preparação ele ordenou seguir até terminar o livro; F32 registra a continuidade integral, preservando as demais exigências.
- Leituras: CATALOGO.md, DECISOES.md, GLOSSARIO.md e PROGRESSO.md, nessa ordem, seguidas do diário recente e das lições pertinentes. Usadas especialmente L003-L005, L010, L014, L016, L020-L022 e L028-L034; não transferir para o aramaico as formas verbais hebraicas que o DCH documentou para 1QS.
- Inspeção de 03-dicionarios: nenhum Jastrow ou dicionário específico de aramaico localizado. A presença de cognatos no Klein não foi tratada como dicionário aramaico. Nenhum verbete aramaico foi consultado, nenhuma linha foi traduzida.
- Fonte local aberta: The Dead Sea Scrolls Study Edition, segunda edição, 1999. O índice PDF 1336 localizou 1Q20 na p. 26 e 1QapGen ar na p. 28.
- Abertas as imagens de PDF 51,53,55,57,59,61,63,65,67,69,71,73. A entrada principal vai de p. 28 a 48 / PDF 53 a 73; onze páginas originais, alternadas com apoio inglês não usado para tradução nesta sessão.
- Conferidos cabeçalhos de 17 colunas: I,II,V,VI,VII,X,XI,XII,XIII,XIV,XV,XVI,XVII,XIX,XX,XXI,XXII. III,IV,VIII,IX,XVIII não têm unidade própria nessa seção da edição. Não se afirmou causa material ou editorial sem evidência, nem se completou o texto de outra fonte.
- A entrada de fragmentos 1Q20 (1QapGen ar), p. 26 / PDF 51, contém Frag. 1 i, 1 ii e 2 e foi mantida distinta da numeração das colunas. O trabalho registra essa distinção sem decidir apenas pelo nome a relação de cada fragmento com o rolo principal.
- Fronteira final: em p. 48 / PDF 73 termina XXII e começa CTLevi, outro material. O recorte de trabalho exclui a entrada seguinte; ela não foi traduzida nem escolhida.
- Entregues preparacao.md, _trabalho/1qapgen-inventario-preparacao.json e _trabalho/1qapgen-extracao-bruta.json na pasta 05-traducao/mar-morto/02-genesis-apocrifo/. A extração bruta preserva blocos, posições e texto; não foi apresentada como original já reconstituído e conferido linha a linha.
- Comparado SHA-256 da Study Edition ao registro de XI de 1QS; coincidiu. Arquivos 01-fontes, 02, 03 e 04 permaneceram somente leitura. Alterados apenas documentos e arquivos de preparação na área de tradução.
- Referência pesquisada na página institucional do Palmer Seminary: Marcus Jastrow, A Dictionary of the Targumim, the Talmud Babli and Yerushalmi, and the Midrashic Literature, London: Luzac & Co.; New York: G.P. Putnam's Sons, 1903. Volume I, Aleph-Kaph; II, Lamed-Taw. Fonte: https://tmcdaniel.palmerseminary.edu/Jastrow_1%262.htm .
- A página oferece Jastrow_I.pdf e Jastrow_II.pdf. A abertura desses PDFs pela ferramenta de pesquisa falhou; não houve download, inspeção local, conferência de edição interna ou consulta de verbetes. A identificação foi da página que os oferece. A referência será pedida a Walber conforme F25 e AGENTS.md.
- O Jastrow cobre outro conjunto de literatura aramaica, cuja época/corpus precisa ser distinguida de Qumran; não foi apresentado como prova definitiva de todos os sentidos do Gênesis Apócrifo. Dúvidas futuras seguirão F28.
- Atualizados CATALOGO.md, FILA.md e PROGRESSO.md. GLOSSARIO.md e REVISAO-PENDENTE.md não receberam entradas linguísticas, pois ainda não houve tradução. Não há HTML nem balanço final deste material nesta etapa. O encerramento de 1QS continua documentado e suas 123 pendências permanecem abertas.
- Próximo passo necessário: receber e identificar os dois volumes do Jastrow, reconstruir/analisar a primeira coluna e iniciar as consultas e a tradução. A autorização para completar o material já está registrada; não é preciso perguntar novamente se pode continuar.


## 06/12/2026: recebimento do Jastrow e lote I-II de 1QapGen

- Walber informou que colocou ambos os livros em dicionários; recebimento registrado em DECISOES.md como atualização factual de F31-F32. Dois PDFs identificados por imagens das folhas de rosto, volumes I e II, edição de 1903. SHA-256 e paginação preservados em jastrow-recebimento.json. Nenhum arquivo de fonte/dicionário alterado.
- Reconstruída a ordem física das letras e dos sinais pela posição dos caracteres, com conferência nas imagens p. 28,30 / PDF 53,55. A extração lógica em RTL deslocava colchetes. Em I,28 foi restaurado o limite de [... לא יד]עין; em II,1 a restauração cobre apenas ין de נפילין. A inserção רטת pertence a II,17.
- Análises de I e II registradas antes do português; rascunhos independentes preservados antes da leitura dos respectivos segmentos ingleses de PDF 54,56. A comparação não foi antecipada às outras colunas.
- Consultas efetivas nas imagens do Jastrow e buscas negativas registradas em -consultas.md e nas notas. Entre os resultados: I,26 revisto para tranquilidade/descanso [?]; I,27 descer [?]; II,1 nomes concepção/gravidez corrigidos após apoio e consulta; II,10 respiração/bainha com metáfora preservada; II,17 treme incluído mesmo sem equivalente explícito no inglês; II,21 ouviu recolocado fora dos colchetes. O léxico não resolveu as expressões qumrânicas difíceis nem as etimologias dos nomes.
- Entregas: 1qapgen-coluna-I.md e II.md; dados, originais, análises, rascunhos, consultas, conferências, índices das dúvidas e verificações em _trabalho/. I tem 12 registros (10 com palavras); II tem 27 (26 com palavras), 39 no lote, sem apresentar os intervalos de lacuna como 39 linhas plenamente traduzidas. São 34 notas, 18 marcadores em 14 registros. As 123 pendências anteriores de 1QS continuam abertas.
- Glossário recebeu propostas aramaicas, distinguindo shamayin, Elaha, Ilaya e Mareh das formas hebraicas. Nomes sem verbete próprio confirmado continuam sem etimologia fixada. Arqabat e Parwayin marcados como incertos; não identificados em mapa nem convertidos silenciosamente em nomes modernos.
- HTML parcial gerado com a estrutura já usada em 1QS, aramaico RTL acima do português LTR, notas por coluna. Inclui apenas dados conferidos. As colunas omitidas nesta seção da edição são explicitadas. Correspondência textual e navegação verificadas em arquivo de verificação do lote; inspeção visual só será registrada se efetivamente realizada.
- Atualizados CATALOGO.md, FILA.md, GLOSSARIO.md, PROGRESSO.md e REVISAO-PENDENTE.md. Sem balanço final nesta etapa porque o livro está em andamento. Próximo lote começa em V, sem nova pergunta de continuidade, por F32.


### Correção das inserções elevadas de 1QapGen

A ampliação posterior de PDF 55 corrigiu uma atribuição errada do primeiro lote: רטת está depois de Lemekh em II,19, não no fim de II,17. Retirado treme de 17 e revisto [fui] para corri [?] em 19. O Jastrow רטט consultado para tremer não fundamenta essa ocorrência. Mantida a família רהט, correr, II p. 1454 / PDF 771, com limite da grafia breve. Dados atuais, original de trabalho, entrega, conferência, consultas, glossário, pendência e HTML foram corrigidos. A análise anterior e o rascunho inicial preservam a hipótese errada; o registro anterior deste diário é histórico e fica corrigido por esta entrada. As contagens do lote não mudam: 39 registros, 18 dúvidas. Não houve validação.

Em VI, letras menores tinham sido anexadas à linha física anterior: ת de ואחואת é de 11, não de 10; ע pertence ao segundo עלי de 13, não a 12; עד די ק pertence ao fim de 19, não a 18. Conferidas em recortes ampliados. As letras devem ser associadas pela posição horizontal dentro da palavra e pela imagem, não só pela ordem vertical da extração.


## 06/12/2026: lote V-VII de 1QapGen

- Analisados antes do português 61 registros, incluindo lacunas e espaços; rascunhos independentes salvos antes dos segmentos V-VII do apoio inglês. Aramaico p. 30,32 / PDF 55,57; apoio posterior p. 31,33 / PDF 56,58. Imagens gerais e recortes ampliados relidos.
- Consultas Jastrow nas páginas das notas; OCR usado como localizador, sem declarar verbete por coincidência. Consultas negativas ficaram expostas, sobretudo אוחת e o nome Amizra. Não atribuída etimologia a nomes sem entrada confirmada. Noach identificado em II p. 893 / PDF 210.
- Correções após releitura/apoio: V,5, assemelhava; V,7, aspecto temeu; V,12, rosto ergueu-se [?]; VI,1, injustiça e brotar, em lugar de infância/destinação; VI,3, אוחת distinto de caminho [?]; VI,4, ligação de sabedoria; VI,13, בציר segmentado por um mensageiro, não betsir; VI,18, selado; VII,7, clamei, com ח conservado. Missão do Santo, cadinho, períodos e sangue continuam com dúvidas, não resolvidos por comparação.
- Inserções: ב de VI,3; ת final de ואחואת em VI,11, retirada de 10; ע no segundo עלי de VI,13, retirada de 12; עד די ק depois de וקוית em VI,19, retirada de 18. As análises e rascunhos iniciais preservam hipóteses anteriores; as notas finais as retificam.
- Entregues V,VI,VII em Markdown, com originais, análises, primeiros rascunhos, consultas, conferências, dados e índices de revisão em _trabalho/. Lote: 61 registros, 51 com palavras, 35 notas e 21 dúvidas. Total atual: 100 registros, 87 com palavras, 69 notas, 39 dúvidas em 34 registros. Nenhum marcador de 1QS encerrado.
- HTML parcial expandido para I-II,V-VII, com a correção de II,19. Correspondência de texto, notas, âncoras, IDs e índice de dúvidas verificada nos arquivos do lote. Não declarada inspeção visual do HTML. L035 registra a lição das inserções com o erro e a correção como evidência.
- Atualizados catálogo, fila, glossário, progresso e revisão pendente. Balanço final aguarda o restante; continuidade já autorizada em F32. Próxima unidade X, sem recompor VIII-IX ausentes desta seção. Não houve colação com outro testemunho nem mistura com o texto de Gênesis.


Conferência de F10 no lote V-VII: títulos divinos de II,VI,VII passaram a Melekh, מלך, Rei, e Qaddisha, קדישא, Santo, com as páginas Jastrow II p. 791 / PDF 108 e p. 1315 / PDF 632 efetivamente abertas. Grande continua adjetivo português. Atualizados dados, notas, consultas, glossário, entregas, pendências e HTML; não alteradas as formas do original para acrescentar vogais ou aleph final. A redação anterior ficou preservada nos primeiros rascunhos.


## 06/12/2026: lote X-XIV de 1QapGen

- Salvas análises dos 65 registros antes do português; primeiros rascunhos anteriores aos segmentos X-XIV do apoio. Aramaico p. 32,34,36 / PDF 57,59,61; comparação posterior p. 33,35,37 / PDF 58,60,62, excluídos XV e seguintes. Conferidas imagens gerais e recorte de X, com letras elevadas.
- Letras reposicionadas: א em לאיסוד de X,15, retirada de 14; י em תיבותא de XI,1, retirada de X,18; י em למשתיה de XII,15, retirada da posição isolada da extração. XI,18-24 ganhou indicação da lacuna visível, onde o agrupamento preliminar tinha texto vazio.
- Consultas Jastrow abertas como imagens nas páginas citadas nas notas. Distinguidos sentidos de festa/pé, cadinho e contexto vegetal, cessar/consumir, broto/salgueiro, esquerda/norte. A consulta negativa não foi apresentada como definição da forma qumrânica. Pura/misturada de X,16 e jarro de XII,15 continuam provisórios. Fogo eterno ou do mundo, X,12, marcado [?].
- Corrigidos depois da comparação e releitura: construção de a arca pousou [?] [sobre]; concordância e continuação das filhas em XII; jarro [?] em vez de instituir kumra; muitas horas [?] em XIII,13, em vez de apoios; aparecer e abundância de folhagem em XIII,14, com limites das formas; tu [és] em XIV,9. Mantidos imperativos de X,8 [?], voltei [?], retribuição e broto [?]/esquerda [?] com alternativas em notas.
- Nomes registrados a partir das letras desta fonte, sem substituir Mitsrayin por Mitsrayim ou Meshukh por Meshekh. Consultas próprias confirmadas para Shem, Cham, Aram e Kush; páginas dos demais homógrafos e limites nas notas. Localizador OCR não tratado como verbete nem prova de ausência. Vinte e uma propostas onomásticas em glossário e seção própria de REVISAO-PENDENTE.md, sem etimologia fixada ou identificação geográfica moderna. A revisão especializada continua pendente.
- Entregues X,XI,XII,XIII,XIV em Markdown, arquivos de trabalho e HTML ampliado. Lote: 65 registros, 54 com palavras, 46 notas, 30 dúvidas em 23 registros. Total atual: 165 registros, 141 com palavras, 115 notas, 69 dúvidas em 57 registros. Intervalos de lacuna não foram contados como texto traduzido recuperado.
- Atualizados catálogo, fila, glossário, progresso e revisão pendente. Verificação textual do HTML, notas, originais de trabalho, IDs, âncoras, índice e UTF-8 registrada em 1qapgen-verificacao-atual.json. Nenhuma inspeção visual do HTML declarada. Fontes permaneceram somente leitura; as coincidências SHA-256 foram verificadas no primeiro lote. Próximo lote XV-XVII; livro não encerrado nem aprovado.


## 06/12/2026: lote XV-XVII de 1QapGen

- Análises e primeiros rascunhos dos 37 registros salvos antes de abrir os segmentos XV-XVII do inglês. Aramaico p. 36,38 / PDF 61,63; apoio posterior p. 37,39 / PDF 62,64. Imagens relidas; מחען de XVII,11 ampliado para conferir as letras. A inserção pequena de PDF 63 está em XIX, ainda não usada neste lote.
- Jastrow: consultas nas páginas das notas, inclusive foice/rolo, mensageiro/anjo, língua/faixa/entrada, lote, touro/Taurus, Chiddeqel/Tigre, Purat/Eufrates, fonte/poço. A busca OCR falhou em localizar lote, mas o verbete foi encontrado na imagem de II p. 1043 / PDF 360; isso não prova ausência de outras entradas quando uma busca falha. Consultas negativas de nomes próximos e formas raras foram registradas sem virar etimologia.
- Correções após comparação: XV,9 maioria deles [?], em lugar da hipótese de erros/arrependimento; XV,12 perversidade [?] como fragmento antes do verbo lançar; XV,13 virá entre, comparado com יתה de 11; XVI/XVII braço [de mar] [?], com língua literal e faixa de terra como alternativas; XVI,17 como nascente [?]; XVII,11 seio [?], sem verbete exato confirmado; XVII,13 ilha [?] singular; XVII,17 ilhas [?], com identidade de Lud [?] aberta. Os casos sem confirmação lexical não foram validados.
- XI,15 recebeu correção adicional: להון é verbo futuro, assim como em XV,9; retirados colchetes indevidos de serão, com nota, entrega, dados e pendência atualizados. O ID e a revisão da construção continuam abertos. Nenhuma fonte alterada.
- Entregues XV,XVI,XVII, originais, análises, rascunhos, consultas, conferências, índices de dúvida e HTML ampliado. Lote: 37 registros, trinta com palavras, 25 notas, 15 marcadores em nove registros. Total: 202 registros, 171 com palavras, 140 notas, 84 marcadores em 66 registros. Glossário e seção onomástica passaram a 27 propostas, sem etimologia inventada nem mapa contemporâneo.
- Mantidas as variantes גמר/גומר e משך/משוך no original, com uma forma portuguesa por nome e explicação, sem criar personagens novos. Grandes mares não foram trocados por nomes geográficos modernos. Direita literal de XV não virou sul silenciosamente.
- Documentação e HTML conferidos em 1qapgen-verificacao-atual.json: texto, notas, IDs/âncoras, idiomas, UTF-8, correspondência dos originais e das pendências. Inspeção visual do HTML não alegada. Próximas quatro colunas XIX-XXII, depois entrada separada de 1Q20 e balanço. Sem nova pergunta de continuidade por F32; nenhuma mensagem enviada a terceiros.


## 06-07/12/2026: lote XIX-XX de 1QapGen

- Análises aramaicas e 57 registros de rascunho independente salvos antes do apoio deste lote. Original p. 38-42 / PDF 63,65,67; apoio posterior p. 39-43 / PDF 64,66,68. Releitura das imagens e das quebras por linha. A tav elevada de XIX,15 integra תמרתא; a nun elevada de XX,15 integra וינדעוך; ambas corrigidas na transcrição de trabalho, sem alteração da fonte.
- Consultas visuais ao Jastrow nas páginas citadas nas 30 notas finais. Entradas positivas de clamar, conjurador, médico, coerção, comércio/benefício, silêncio, linho/púrpura e títulos; resultados negativos ou apenas cognatos identificados como tais. Nenhum dicionário foi tratado como prova definitiva do uso qumrânico. Elahi/Elah e Mari são flexões distintas, não substituições hebraicas.
- Conferência corrigiu a hipótese sendo hostilizado para obter benefício [?], fiquei triste para fiquei em silêncio, o pronome de XX,17 para ele esteve com ela [?] e o sujeito de XX,34 para eu acampei com ele [?]. Mantidos o sentido literal de sombra e os dois anos repetidos. Sem completar juramento perdido nem inserir descrições de Hagar ausentes do aramaico.
- A página 68 do apoio mostrou incidentalmente XXI,1-3 antes da análise dessa coluna. Isso não será chamado de rascunho independente nesses três registros. Restante da coluna ainda não consultado em inglês.
- Lote: 57 registros, 54 com palavras, 30 notas, 17 marcadores. Total conferido: 259 registros, 225 com palavras, 170 notas, 101 marcadores em 80 registros. Nove propostas onomásticas adicionais, 36 no total; quatro formas de títulos no glossário. Entregues Markdown, originais, análises, rascunhos, consultas, conferências, índices e HTML.
- Próximas XXI-XXII e avaliação da entrada fragmentária 1Q20. Revisão futura e aprovação pendentes. Data do primeiro rascunho preservada em 06/12; conferência concluída em 07/12. Fonte e dicionários somente leitura.


## 07/12/2026: lote XXI-XXII de 1QapGen

- 68 análises e primeiros textos salvos. XXI,1-3 tiveram exposição incidental ao apoio no fechamento de XX, registrada sem alegar independência nesses registros; o restante de XXI e toda XXII foram escritos antes do inglês correspondente.
- Fonte aramaica p. 42-48 / PDF 67,69,71,73; apoio posterior p. 43-49 / PDF 68,70,72,74. Limite final de XXII conferido antes de CTLevi. A edição para em quem sair; não foi completado o desfecho a partir de Gênesis 15.
- Ampliações e coordenadas: lamed de XXI,21 compõe תלתת; mem elevada de PDF 71 vai em זומזמיא de XXI,29; nun de XXII,17 completa נכסיא; yod de 19 compõe איתי; mem de 22 completa דלמא. Letras foram removidas dos lugares soltos anteriores; originais de trabalho corrigidos, fontes intactas.
- Jastrow consultado em imagem para carvalho, vale, força/sonho, desnudez, correia, equipamentos, família de contar/escrever e nomes encontrados. Consultas negativas ou de homógrafos não foram chamadas de confirmação. A proposta recompensa de XXII,31 foi rejeitada; teu broquel [?] segue como hipótese de proteção, ainda sem verbete exato confirmado. Nenhuma consulta lexical foi fabricada.
- Outros ajustes: Chalta virou grande vale [?]; cativeiro coletivo tornou-se os cativos em 12/25; retirada a falsa lacuna portuguesa da fórmula de juramento. [Não tomarei]/[nem] são suplementos que explicitam a recusa na fórmula condicional, com o literal em nota. Deu-lhe um décimo conserva sujeito implícito; Avram não foi inserido por harmonização.
- Nomes, sentidos não fixados e falta de verbetes próprios estão no glossário e no índice, sem fingir revisão onomástica encerrada. Variantes aramaicas e consoantes finais incomuns foram preservadas. Sem mapa moderno, etimologias especulativas ou cronologia harmonizada.
- Lote: 68 registros com palavras, 28 notas, 19 marcas de dúvida. As 17 colunas principais agora cobrem 327 registros, 293 com palavras, 198 notas e 120 marcas. Entregues os dois capítulos, notas, análises, rascunhos, consultas, conferências, pendências e HTML. Falta tratar os fragmentos separados 1Q20 e escrever balanço/lições finais.


## 07/12/2026: apêndice 1Q20 e encerramento do rascunho

- Conferida a identificação 1Q20 (1QapGen ar) da edição, p. 26 / PDF 51, e preservado o conjunto como apêndice sem encaixe inventado. Excluídos os fragmentos de 1QNoah acima do cabeçalho; a indicação Milik/DJD é bibliografia da edição, não consulta alegada ao volume.
- 23 registros de análise e primeiro português antes de ler o apoio p. 27 / PDF 52; releitura posterior dos originais. Jastrow consultado nas páginas das nove notas: נסך, אני/אנה, כבי, מחא/מחי e palavras vizinhas. Resultados negativos e formas fragmentárias permanecem marcados. Corrigidos cessar para derramar [?], aniti para oprimi [?], pois estes para despojados [?], apagar para golpear [?], com limites expressos.
- Apêndice: 23 registros, catorze com palavras, nove notas e oito marcas em seis registros. Total do material disponível: 350 registros, 307 com palavras, 207 notas, 128 marcas em 102 registros. São registros editoriais, não 350 linhas completas recuperadas. Mantidas 86 propostas onomásticas separadas; várias consultas próprias ainda pendentes, sem etimologia inventada.
- HTML ampliado ao apêndice com os mesmos estilos e navegação; nenhum serviço externo ou nova habilidade instalado. Ponytail já disponível foi aplicado à solução técnica simples. Os arquivos de análise, consulta, rascunho, conferência, dados e índice permanecem junto às entregas.
- Balanço em nove partes entregue; L035 recebeu a referência final e L036-L041 registram lições com evidência, condições e limites. Quadro atual, catálogo e fila foram atualizados. As entradas antigas são históricas, não autorização para ignorar o resumo atual.
- Conferência estrutural final: originais, português e notas do HTML iguais aos dados em ordem; Markdown e originais correspondentes; todos os 128 marcadores indexados com original/proposta/motivo; 86 IDs onomásticos distintos; IDs/âncoras, idioma/direção e UTF-8 conferidos. Não houve inspeção visual final do HTML, nem validação linguística automática.
- SHA-256 da Study Edition e dos dois Jastrow igual ao recebimento, em 1qapgen-integridade-final.json. Fontes e dicionários somente leitura. Nenhuma exclusão, mudança de fontes ou mensagem a terceiros. Os arquivos copta recém-adicionados pelo usuário não foram alterados nem incluídos neste lote.
- Encerramento da cobertura provisória, não da revisão definitiva. Aprovação de Walber pendente, dúvidas reservadas para outro projeto conforme F28; sistema futuro de validação não implementado. Nenhum livro seguinte escolhido por conta própria.

## 07/12/2026: Jubileus escolhido e fontes inventariadas

- Pedido de Walber: versão portuguesa o mais fiel possível, combinando exame das versões antigas e novas; conferir os arquivos para começar. Registrada F33 com alcance específico para Jubileus, sem atribuir aprovação à hierarquia editorial proposta, downloads ou interpretações futuras.
- Retomados catálogo, decisões, glossário, progresso, diário recente e lições pertinentes. Aplicadas as habilidades já disponíveis de leitura de PDF, humanizer e ponytail à preparação, sem instalação ou nova infraestrutura.
- Identificados 14 PDFs em 01-fontes/jubileus-diversos/, mais o Schodde preexistente em 02-apoio-ingles. Todos abertos por PyMuPDF, com contagem, tamanho e SHA-256; imagens das folhas/amostras abertas conforme fontes-identificadas.json. A primeira busca por nomes encontrou apenas parte dos arquivos; o levantamento foi ampliado à pasta inteira antes do inventário final.
- Confirmado Dillmann 1859: folha PDF 7, prefácio p. V / PDF 9; texto etíope p. 1-166 / PDF 15-180; correções PDF 181. Amostras PDF 15,17,40,170,179,180 abertas. O OCR não preserva o etíope com segurança. Não houve transcrição confiável nem alegação de leitura integral dessas 166 páginas.
- Confirmado VanderKam 1989, CSCO 511 / Scriptores Aethiopici 88, folha PDF 2 e amostra p. 3 / PDF 40: inglês e notas, não o texto crítico etíope CSCO 510. vanderka1.pdf, PDF 1-2, é o estudo The Dead Sea Scrolls and the Bible, 2012. Corrigida a possível identificação pelos nomes genéricos, sem renomear arquivos.
- Díez Macho tomo II, folha e sumário PDF 3-4: Jubileus em espanhol por Corriente/Piñero; apêndice de Livro de Noé/Midraš Wayyissau não presumido como testemunho direto de Jubileus. Schodde 1888 confirmado na folha PDF 7. Demais identificações e limites no inventário; Jastrow não foi confundido com léxico etíope, nem textos de Nag Hammadi com Jubileus.
- Study Edition: localizadas 14 entradas principais hebraicas; imagens abertas PDF 47,49,239,251,483,497,499,1229. Cabeçalho de 1Q17 no PDF 47, texto no 49; 4Q223-224 é entrada combinada, 4Q217 tem interrogação. As entradas de PDF 489,491,493,495 foram localizadas por extração, sem abertura dessas páginas em imagem nesta sessão. O levantamento não é censo completo nem colação por versículo. Pseudo-Jubileus 4Q225-227 excluído da incorporação automática.
- Pesquisa bibliográfica externa: catálogo Wellcome distingue os volumes CSCO 510 (texto) e 511 (tradução); editora Harrassowitz confirma Leslau e reimpressão; página de Ran HaCohen/TAU descreve transcrição seguindo VanderKam, sem aparato, e anuência do editor, mas não licença aberta geral. As tentativas de abrir o léxico digital Dillmann/Beta maṣāḥəft falharam. Nenhum verbete consultado; nenhuma fonte nova salva em 01-fontes. Links e limites registrados na preparação.
- Preparada proposta de texto contínuo ge'ez com comparação hebraica nas passagens preservadas e registro de cada opção, usando traduções modernas somente como apoio. A proposta não garante recuperar o original perdido nem resolve divergências pela idade ou quantidade de traduções.
- Exposição incidental a trechos do capítulo 1 em inglês e espanhol durante a identificação registrada conforme L039; não haverá alegação de rascunho inteiramente independente dessa exposição. Não houve tradução, análise linguística de capítulo ou consulta de dicionário para Jubileus.
- Entregues preparacao.md, manifesto sem reproduzir traduções modernas e localizador hebraico. Atualizados DECISOES, CATALOGO, FILA e PROGRESSO. Glossário e índice de dúvidas linguísticas preservados, sem entradas novas por atividade apenas bibliográfica; balanço final não antecipado.
- Próximo passo depende da preparação/conferência da base etíope e de léxico adequado. Recomendado pedir a Walber o texto crítico CSCO 510 e Leslau com títulos completos. Há alternativas históricas/digitais a conferir se ele preferir. Fontes existentes somente lidas, sem apagar, mover ou renomear PDFs.

- Conferência final da preparação: os 15 arquivos do manifesto mantêm tamanho e SHA-256; a Study Edition confere com o manifesto do material anterior. Detectado e corrigido um erro de cópia do hash no novo localizador (dois caracteres a mais), usando o registro anterior e o cálculo atual, sem modificar o PDF. Oito arquivos documentais conferidos em UTF-8, sem caracteres de substituição ou travessão longo; diff sem erro de espaços.

## 07/12/2026: referências recebidas, transcrição autorizada e Jubileus 1

- Walber respondeu A e informou os livros na pasta. F34 registrada imediatamente: acrescentar as duas referências recomendadas, sem transformar o recebimento em aprovação de estilo ou interpretação. Confirmadas por imagens as folhas de rosto de VanderKam CSCO510/SA87 (1989, PDF2, 318 páginas) e Leslau (1987, PDF3, 867 páginas). Nomes e caminhos originais preservados; fontes somente lidas.
- O novo PDF etíope mantém OCR de caracteres errados. Apresentada novamente a fonte digital concreta de Ran HaCohen/TAU; Walber respondeu A autorizando a obtenção e conferência, registrada em F35. O acesso inicial via Python encontrou restrição de rede e depois certificado local; o acesso HTTPS do Windows funcionou sem desativar a verificação de certificado. Capítulo 1 e informação da fonte salvos, com hashes e condições declaradas, sem chamar fair use/anuência de licença aberta geral.
- Extraídos apenas os campos etíopes para TXT com um registro por unidade. Prólogo separado e numeração 1-29 conferidos; o HTML bilíngue bruto foi preservado localmente e ignorado no histórico para não republicar a tradução inglesa. O manifesto da nova fonte registra a extração e o estado no momento da obtenção; a conferência posterior fica em 05-traducao.
- Fonte de trabalho CSCO510 p.1-7/PDF18-24, sete páginas: 1:29 continua na p.7, antes de 2:1. O anúncio inicial de seis páginas foi corrigido ao localizar a continuação. Aparato e convenções p.XVI-XVIII/PDF15-17 abertos. O editor explica que propostas de emenda no inglês não são automaticamente incorporadas ao etíope; não se confundiram os dois textos.
- Análise por unidade salva antes do primeiro português; primeiro rascunho preservado. Exposição incidental anterior ao prólogo e partes de 1:1/1:29 em inglês registrada. Depois do primeiro rascunho, apoio sistemático: CSCO511 p.1-7/PDF38-44, imagens abertas. A localização do limite também expôs trechos do capítulo 2, em imagens e cabeçalhos/saídas curtas de PDF45-49; isso será considerado na continuidade, sem alegação de ausência de exposição. Não houve tradução do capítulo 2.
- Leituras selecionadas de Dillmann 1859 p.1-5/PDF15-19 comparadas; PDF20, início do capítulo 2, também aberto, sem traduzir. Fonte hebraica: 4Q216 I e II/IV, Study Edition p.458,460/PDF483,485; ampliação específica I,13. Identificadas as duas letras יד reconstruídas no verbo proposto conhecer. Retirada do corpo a proposta saibam do primeiro rascunho: mantido vejam etíope, alternativa em nota. Nenhuma substituição hebraica efetiva no corpo deste capítulo.
- Consultas efetivas do Leslau nas imagens, com entrada, página impressa/PDF, uso e limites em jubileus-01-consultas.md/json. Resultados negativos e páginas que continham apenas referências bibliográficas foram diferenciados de verbetes. Klein p.254-255/PDF270-271 aberto para ידע. Nomes geralmente fora do escopo do Leslau não receberam etimologia inventada; Belhor encontrado na p.95/PDF147.
- Quatro leituras do texto digital foram retificadas em trabalho contra imagens ampliadas: 1:6, 1:12, 1:13 e 1:29, com recebido/proposto/fonte/limite em JSON. A análise inicial equivocada de ṣrʿ em 1:12 foi retirada após reconhecer frs e consultar p.167/PDF219. Fls em 1:13 foi comparado com o de 1:16, p.160/PDF212: retirar e transplantar variam pelo contexto, registrado no glossário. A fonte digital recebida não foi regravada.
- Corrigido apareceu para viu em 1:3, e antes que entrem para antes que eu os faça entrar em 1:7. A falsa atribuição automática de terceira pessoa a 1:18 foi corrigida após consulta efetiva à gramática de Dillmann, §48.6, p.92/PDF129, regra da semivogal depois da negação; cópia pública obtida só para consulta temporária, URL e hash nas notas. Imagens p.38,92-93,380/PDF75,129-130,417 abertas. Não se alegou consulta original às teses/gramáticas meramente encontradas na busca.
- Mantidas dez dúvidas, incluindo relação da lei/testemunho, justiça de 1:6, testemunho de 1:8, finalidade de 1:11, início do mês/lua nova, encontro de 1:15, negação de 1:19, coordenação em 1:24, eu/tu em 1:28 e cronologia da criação nova em 1:29. Em 1:28, o tu de Dillmann p.5/PDF19 e dos testemunhos do aparato não foi apagado; o eu da base crítica permanece marcado. Em 1:29, o suplemento proposto no inglês não foi colocado no corpo como letra conservada.
- Entrega: capítulo Markdown, HTML local, dados, análises, consultas, primeiro rascunho, conferência, correções e índice de pendências. São prólogo e 29 versículos, 30 notas, dez marcas em dez versículos; treze propostas de nomes/títulos no glossário. Inventário atualizado para 17 PDFs, dos quais 16 na nova pasta e um Schodde preexistente; não se alegou conferência sistemática do inglês de Schodde neste capítulo.
- As primeiras tentativas de captura do HTML tiveram demora/limite de tempo; uma captura efetiva mostrou início, prólogo e primeiro versículo com ge'ez legível, português abaixo e navegação. A solicitação de âncora 1:19 resultou em captura do início, por isso não foi contabilizada como inspeção visual de 1:19. O procedimento não substitui conferência linguística.
- Parada prevista após o primeiro capítulo para Walber ajustar o estilo. Capítulos 2-50 e balanço final pendentes; não foi iniciado outro material. Lições finais do livro serão registradas no encerramento, sem chamar este lote de livro concluído. O sistema futuro de validação não foi criado.

- Conferência final executada: igualdade de ge'ez, português e notas entre HTML e dados; textos correspondentes no Markdown; ordem/âncoras/links resolvidos; dez marcadores indexados; quatro diferenças de transcrição explicadas; treze formas no glossário. Os 21 arquivos de fonte com hashes disponíveis conferem com os registros. Arquivos textuais do lote lidos como UTF-8, sem travessão longo ou caracteres de substituição; resultados em conferencia-estrutural.json e integridade.json. A aprovação filológica não foi inferida desses resultados.


## 07/12/2026: F36 e continuidade de Jubileus, capítulos 2-3

- Resposta A de Walber registrada em F36 no início: manter estilo e apresentação, continuar; não resolve dez dúvidas anteriores nem aprova toda a filologia. Anunciado lote 2-6. Walber reiterou continue durante a conferência de 3; mantida a mesma tarefa.
- Obtidos de Ran HaCohen/TAU, sob a autorização F35 para o livro, os HTMLs de 2-6 e extraídos apenas os campos etíopes para TXT: 33,35,33,32,38 versículos distintos, total 171. HTML bruto bilíngue ignorado no histórico. Origem, URL, autorização e hashes em origem-02-06.json. Nenhuma fonte anterior sobrescrita. O capítulo 5 tem 33 registros recebidos por duplicação do prefixo de 5:27: confrontado com CSCO510 p.33-34/PDF50-51 e excluído só o prefixo do trabalho, mantendo 32 versículos, sem renumerar. Não é tradução do capítulo 5.
- Capítulo 2: imagens CSCO510 p.7-15/PDF24-32, análise por 33 unidades antes do primeiro português; primeiro rascunho salvo, depois comparação com texto inglês e notas CSCO511 p.7-15/PDF44-52. Na busca do fim, houve exposição incidental a partes de 3:1-12/PDF52-54; registrada antes do primeiro rascunho de 3. Sem alegação de ausência de exposição, conforme L039. Apoio foi consultado por extração e imagens selecionadas; não se alega leitura visual de cada folha inglesa.
- Capítulo 2: imagens de Epifânio/Sincelo, CSCO510 p.258-260/PDF275-277; 4Q216 V-VII, Study Edition p.460-462/PDF485-487, abertas para localizar a cobertura, sem colação completa nem nova tradução integral do hebraico. Uma escolha comparada efetiva: [neve][?] de χιόνος em 2:2 em lugar de tudo ge’ez, com ambas as formas visíveis. Abbott-Smith p.482/PDF496 aberto no verbete χιών. Glória por santificação e outras diferenças não foram adotadas. Não se chamou a citação grega de original hebraico integral.
- Capítulo 2: calor corrigido de r a w, መርቄ para መውቄ; distributivo bäbä restituído em 2:7 contra ampliação do impresso. Dois registros de correção, recebido preservado. Suspeita de z final espúrio em 2:6 retirada após gramática Dillmann §146 p.328-329/PDF365-366, imagens abertas: demonstrativo breve junto à palavra. Fora deste firmamento foi mantido. Corrigidos os infinitivos supostos de 2:21-22 para fez e a ligação da proibição e sexto dia de 2:29; retirado objeto conjectural de abençoar em 2:31. Alterações e dúvidas nas análises/notas, sem reescrever o primeiro rascunho.
- Capítulo 3: imagens CSCO510 p.15-21/PDF32-38, análise por 35 unidades antes do português. Três falhas de transcrição corrigidas: verbo foi criado em 3:8, esteve em 3:15 e jardim em 3:29; originais recebidos intactos. Primeiro português preservado. Comparação sistemática do corpo de apoio CSCO511 p.15-22/PDF52-59; notas de p.22 não inteiramente lidas na localização do limite, sem alegar comparação exaustiva. Nenhum corpo de 4 traduzido de inglês. Grego de Sincelo tem primeiro dia em 3:1; diferença mantida em nota, base ge’ez marcada. Direção a ela em 3:6, retorno em 3:24, terra em 3:25, lábio/língua em 3:28 e até em 3:34 não foram harmonizados.
- Consultas: imagens efetivas do Leslau, páginas e usos em jubileus-02-consultas.json e jubileus-03-consultas.json; gramática e Abbott identificados em registros próprios. Encontrado nome Adam no Leslau p.7/PDF59 durante a distinção do adjetivo agradável em 3:20; corrigida a indicação anterior de verbete não localizado, sem alegar consulta retroativa. Corrigida também a raiz suposta tmʿ para mʿʿ no verbo indignar-se. Botânica de gálbano/estacte mantida com [?]; verbetes não foram tratados como prova definitiva.
- Entregas parciais do lote: capítulos 2-3, 68 versículos e 68 notas novas; dezesseis [?] em treze versículos, mais quatro nomes propostos no glossário. HTML agora 1-3, 97 versículos mais prólogo, 98 notas, 26 marcas em 23 versículos. Índices de revisão com original/proposta/motivo/nota; análises, consultas, primeiras versões e retificações preservadas. Feito exportador local simples seguindo a aparência já aprovada, sem dependências novas e com conferência básica de unidades/âncoras.
- Lote 2-6 ainda em andamento: 4-6 não traduzidos neste registro. Balanço final e lições do livro só no encerramento; nenhuma dúvida foi declarada validada nem foi criado o sistema futuro de validação.

- Conferência técnica 2-3 aprovada: igualdade ge’ez/português/notas em 98 unidades, links e âncoras, índices de dúvida, cinco retificações explicadas e dez hashes das novas fontes. O conferidor temporário inicialmente não coletava parágrafos sem classe; corrigido o leitor, não o texto. No exportador, restaurados tamanho do português e 26 destaques [?] do formato aprovado. Captura da abertura efetivamente vista: navegação 1-3, números corretos e texto legível; captura por âncora 3 ficou vazia e não foi considerada revisão visual de 3. O navegador usou perfil temporário separado, sem perfil pessoal. Nenhuma dessas verificações resolve a filologia.


## 07/12/2026: Jubileus 4, genealogia e falhas da transcrição

- Continuada a F36, sem iniciar outro livro. CSCO510 p.21-28/PDF38-45, oito páginas, imagens abertas; ampliações em 4:2-4, nomes de 4:9-16 e 4:25. O HTML de origem contém no fim de 4:2 palavras de 4:14, não a passagem sobre Abel. Reposta do impresso a oferta aceita/não aceita, sem usar uma tradução moderna como fonte do português. Dezessete ajustes iniciais em onze versículos: deslocamento, preposições/letras, tábuas, negação reunida, Amlak/tudo, nomes, quebra de Qaynan, testemunho/gerações, sílabas em jubileu e esposa. Recebidos em 01-fontes e JSON original intactos; trabalho retificado.
- Análise por 33 unidades salva antes do português, seguida de primeiro rascunho preservado. Exposição incidental anterior a cabeçalhos/partes de 4:5,9,17 registrada. Em 4:4, consultada antes do primeiro português a discussão CSCO511 p.22/PDF59, após abrir o verbete nūḫ de Leslau p.409/PDF461; a exposição é declarada e não virou tradução indireta. Mantido prolongamento [de vida][?], sem impor fugitivo de Gênesis. Apoio sistemático depois do primeiro rascunho: CSCO511 p.22-31/PDF59-68, corpo e notas por extração; sem alegar inspeção visual de todas essas folhas.
- A comparação apontou erro meu na primeira transcrição manual de 4:2: omitido -na dos dois verbos. Nova ampliação confirmou primeira pessoa plural tawakkafna/ʾi-tawakkafna; corrigido para aceitamos/não aceitamos, sem sujeito divino singular acrescentado. Registro extra de ajuste próprio, total dezoito registros em onze versos. Corrigido também digam/assim seja de 4:5 para disseram/seja [amaldiçoado], conforme forma da fala e léxico bahla p.89/PDF141. Primeiros rascunhos não reescritos.
- Mantidas divergências conscientes do inglês: irmã do pai e irmã em vez de irmão do pai; repetições de por mulher para si; semana singular de 4:18; sintaxe de seis jubileus de anos [?]; Qetr/Meio-dia em vez de incenso conjectural; ano daquele ano em 4:27 em vez de semana emendada; me/minha de 4:28. Não se alegou consulta direta aos estudos apenas citados por VanderKam. 4Q227 foi reconhecido como texto aparentado/Pseudo-Jubileus, sem ser confundido com manuscrito direto de Jubileus.
- Leslau: consultas efetivas e busca negativa em jubileus-04-consultas.json/md. Nūḫ p.409/PDF461, vigilância p.571/PDF623, Qetr p.452/PDF504, Tsebah p.545/PDF597, expressão humanos p.11/PDF63, dilúvio p.49/PDF101, tarde p.368/PDF420, aceitar p.519/PDF571, consolar p.412/PDF464, instrumento p.410/PDF462, dizer p.89/PDF141, mundo/era p.61/PDF113, um/mesmo p.12/PDF64. Saḥwa p.495/PDF547 relido; busca em sāḥaga p.493/PDF545 era outra raiz e foi registrada como negativa. Não se tratou verbete isolado como validação de luto ou duração.
- 11Q12, frag.1,1-11: Study Edition p.1204,1206/PDF1229,1231 abertas. Sobreposição fragmentária com o encadeamento 4:6-11, inclusive as palavras por Abel quatro semanas, mostradas no HTML em comparação. O verbo de luto reconstruído pelo editor não foi chamado de palavra inteira conservada; lacunas não preenchidas silenciosamente. Não se alegou ter encontrado nesta entrada da Study Edition o fragmento de 4:29 apenas referido no apoio. Nenhuma leitura hebraica substituiu o corpo de 4.
- Entrega de 4 em rascunho: 33 versículos, 33 notas, quinze [?] em catorze versos, trinta e três novas propostas de nomes/termos. Originais e nomes preservados por testemunho, não trocados por formas hebraicas; segmentações finais e pronúncias seguem propostas. HTML 1-4, 130 versículos mais prólogo, 131 notas, 41 marcas em 37 versos. Índice de dúvidas, análises, primeiras versões, consultas e correções atualizados. Uma chamada de gravação foi interrompida pelo ambiente; ausência de resultado conferida antes de repetir em partes, sem alegar execução concluída.
- Faltam 5-6 no lote e 7-50 depois. Livro em andamento: balanço e lições finais não antecipados; nenhum sistema de validação implementado.

## 08/12/2026: revisão de Jubileus 1-4, texto impresso reposto e lições

- Pedido de Walber: verificar a tradução e as transliterações de Jubileus e dizer o que pode melhorar. Depois do relato, resposta registrada na F37: corrigir e documentar para que os erros não se repitam. Nenhum capítulo novo traduzido; 5 e 6 continuam pendentes.
- Método de conferência: página do impresso CSCO510 em imagem, ampliada de quatro a sete vezes; letra comparada com outras ocorrências na mesma página; lema do aparato ao pé da página como segundo testemunho; forma recebida procurada no Leslau antes de qualquer troca. Página e linha anotadas nas notas.
- Achado principal: nove retificações de 07/12 estavam erradas. Sete trocavam uma forma recebida correta por outra mais conhecida: ጸደቁ em 1:6, ያፀርዑ em 1:12, አሴስሎሙ em 1:13, ይትሔደሱ em 1:29, ወለመርቄ em 2:2, ነሠአ em 4:11, ትዝምደ em 4:18. Duas restauravam nome danificado por semelhança com outro verso: ኤኖኅ em 4:9 e ኤኖስ em 4:13 tinham virado ሄኖኅ e ሄኖስ. As sete foram anuladas e as duas corrigidas; o texto ge’ez de trabalho agora é igual ao impresso nesses pontos. Os arquivos recebidos em 01-fontes não foram tocados.
- Capítulo 4 relido inteiro contra CSCO510 p.21-28/PDF38-45. Falhas da transcrição que tinham passado: 4:7 ይላሕዉ, 4:9 በፍጻሜ, 4:15 ወይግበሩ, 4:17 ሥርዓተ, 4:23 ወኵሎ, 4:30 ዕለት e ዕፀ, 4:32 ይትቀተል; e duas palavras da cópia manual de 4:2 feita em 07/12. No capítulo 1, 1:12 ይሰድድዎሙ. Nove registros novos de retificação.
- Português corrigido por causa da letra: 1:6 fui mais justo do que eles, sem [?]; 1:12 tudo abolirão; 1:13 eu os removerei; 4:7 ficaram lamentando por Abel, sem [?]; 4:9 Enoh; 4:13 Enos; 4:18 entre as linhagens da terra. Português corrigido sem mudança no ge’ez: 1:3 no meio da nuvem; 1:8 para testemunho, palavra que tinha ficado sem tradução; 1:9 e lhes serão, verbo plural, sem o [isso] suprido; 1:20 fazê-los tropeçar, mesma palavra de 1:21; 1:29 acampamentos, não olhos; 4:1 deu à luz Qayan, sem para ele.
- Leslau, imagens abertas: ʾaḍrəʿa p.152/PDF204; ʾasassala p.516/PDF568; taʿayyənt p.80/PDF132; lāḥawa p.312/PDF364; raqaya II com marqe p.473/PDF525; zmd p.638/PDF690, com a linha de təzmədd lida na camada de texto. Gramática: Dillmann, Ethiopic Grammar, §102, p.206/PDF243, imagem aberta, explica ጸደቁ como primeira pessoa. Uma busca na web tinha apontado a mesma regra em outra gramática, que não foi aberta e não conta como consulta.
- Nomes: aplicada uma regra única de escrita, registrada no glossário. Iyerusalem virou Iyarusalem; Qayen, Qayan; Melalel, Malalel; Betenos, Betanos; Qetr, Qatr. Henos de 4:11 e Enos de 4:13 ficam nas duas grafias do impresso. Continuam propostas, sem aprovação.
- Contagens conferidas: 130 versículos mais prólogo, 131 notas, 39 marcas [?] em 35 versículos; eram 41 em 37. Capítulo 1 com nove em nove; capítulo 4 com catorze em treze. Dados, páginas dos capítulos e HTML iguais; toda diferença contra a transcrição recebida tem registro; nenhuma forma antiga de nome; nenhum travessão longo.
- Arquivos: dados, pendências, retificações e consultas dos capítulos 1, 2 e 4; original de trabalho de 2 e 4; páginas dos capítulos 1, 2 e 4; HTML de leitura; GLOSSARIO.md; REVISAO-PENDENTE.md; DECISOES.md, F37; LICOES.md, L042 a L051; PROGRESSO.md; conferência nova em _trabalho/jubileus-01-04-revisao-0812-conferencia.md e .json. Os arquivos de conferência e os primeiros rascunhos de 07/12 não foram reescritos.
- Pendências: capítulos 1 a 3 sem releitura integral palavra por palavra contra o impresso; capítulos 5 e 6 recebidos sem conferência; 39 dúvidas abertas; nomes sem aprovação; balanço do livro só no fim.
- Depois do relato, Walber autorizou a regra proposta: "Sim, acrescentar". Seção Correção de transcrição recebida acrescentada ao AGENTS.md, depois de Honestidade do trabalho, com o texto exato mostrado a ele. F37 atualizada.

## 08/12/2026: releitura integral de Jubileus 1-3 contra o impresso

- Pedido de Walber: "Sim, reler 1 a 3". Primeira aplicação da seção Correção de transcrição recebida do AGENTS.md, F37.
- Método: CSCO510 p.1-21/PDF18-38 cortado em faixas de sete linhas e ampliado; palavra em dúvida ampliada outra vez e comparada com a mesma letra na mesma linha ou página; lema do aparato ao pé da página; forma recebida procurada no Leslau, com a imagem do verbete aberta antes de citar.
- Capítulo 1: nenhuma falha nova.
- Capítulos 2 e 3: nove falhas em oito versículos. 2:21 ወገብረ, não ወግብረ; 2:29 ወለአውፅኦ, palavra pulada; 3:13 ወለአንስት, duas vezes, não ወለእንስት; 3:14 ወስምዕ, não ወሰምዕ; 3:18 እምኔሁ, não እመኔሁ; 3:25 እምኔሃ, não እመኔሃ; 3:26 ወአልበሶሙ, não ወአልቦሶሙ; 3:28 አራዊት, não አራዊተ. O lema do aparato confirmou 2:29, 3:13, 3:14, 3:18 e 3:26; em 2:21, 3:25 e 3:28 não há lema, e a troca se apoia na imagem, na comparação com a mesma letra na mesma linha e no dicionário.
- 2:29: a palavra pulada tinha produzido uma nota errada, que dizia não haver em 2:29 o verbo levar para fora. Nota reescrita. Português de 2:29: tirar água, trazer para dentro e levar para fora nele, por seus portões, qualquer carga; o nele do segundo ባቲ também tinha ficado de fora. Português de 2:30: E não levem para fora nem tragam para dentro de casa em casa. Os mesmos dois verbos recebem agora as mesmas palavras nos dois versículos. Glossário atualizado.
- 3:12: o texto do impresso traz ውለተ, erro tipográfico da edição; o lema do aparato, p.17/PDF34, lê ውስተ, como a transcrição recebida. Ficou a forma recebida, com nota.
- Leslau, imagens abertas: gabra p.178/PDF230; bwʾ p.114/PDF166; wḍʾ p.605/PDF657; ʾanəst p.32/PDF84; samʿa com səm(ə)ʿ p.501/PDF553; ʾəmənna p.25/PDF77; labsa p.305/PDF357; ʾarwe p.40/PDF92.
- Limite: o escaneado não distingue ኦ de አ nem ጎ de ኅ; nesses pontos ficou a forma recebida.
- Conferência automática: dados, páginas dos capítulos e HTML iguais; toda diferença contra a transcrição recebida tem registro; 39 marcas [?] em 35 versículos, sem mudança; nenhum travessão longo. A comparação foi ajustada para aceitar a forma registrada dentro de palavra com prefixo ou sufixo; antes dava falso alarme em 1:13, 4:6 e 4:9.
- Arquivos: dados, original de trabalho, pendências, retificações e consultas dos capítulos 2 e 3; páginas dos capítulos 2 e 3; HTML de leitura; GLOSSARIO.md; conferência da revisão de 08/12, .md e .json; DECISOES.md, F37; LICOES.md, L047 e L052; PROGRESSO.md. Os arquivos recebidos em 01-fontes não mudaram.
- Pendências: capítulos 5 e 6 recebidos ainda sem conferência contra o impresso; 39 dúvidas abertas; nomes e texto sem aprovação; balanço do livro só no fim.

## 08/12/2026: conferência integral de Jubileus 5-6 antes da tradução

- Pedido de Walber: "Sim, conferir 5 e 6". Segunda aplicação da seção Correção de transcrição recebida do AGENTS.md, F37. Nenhuma tradução feita.
- Leitura: capítulo 5 contra CSCO510 p.28-34/PDF45-51; capítulo 6 contra p.34-42/PDF51-59. Faixas de sete linhas ampliadas; achados ampliados de novo e comparados com a mesma letra na mesma linha; lema do aparato; verbete do Leslau aberto em imagem.
- Resultado: dezessete falhas em dezesseis versículos, sete no capítulo 5 e dez no 6. Palavras puladas em 5:9 (a repetição de አሐዱ), 6:13 (ኵሎ), 6:20 (ወርኅ), 6:23 (ወበሠርቀ ፡ ወርኅ ፡ ሳብዕ, o sétimo mês, que faltava na lista dos quatro dias de memória) e 6:35 (እስመ). Letras trocadas em 5:2, 5:3, 5:23, 5:25, 5:26, 5:28, 6:1, 6:3 duas vezes, 6:18, 6:22 e 6:37 duas ocorrências. Em 6:3 a letra errada dava o verbo amadurecer grão em vez de derramar.
- O aparato confirmou onze formas. Nas palavras puladas de 5:9, 6:13, 6:20 e 6:35 o aparato não trata da palavra; ela está no texto impresso.
- Mantidos como recebidos, com nota para a tradução: 5:23 ወስተ, erro do próprio impresso que a transcrição segue; 6:18 እስከ, onde o impresso traz አስከ.
- Leslau, imagens abertas: ʾəkkuy p.17/PDF69; kʷəll- p.281/PDF333; ʾafʾā p.9/PDF61; ləhqa p.309/PDF361; dabr p.121/PDF173; məśwāʿ p.538/PDF590; swṭ I p.521/PDF573; ʾəska p.42/PDF94; warḫ p.617/PDF669; sābəʿ p.482/PDF534; ʾəsma p.43/PDF95; rəkus p.470/PDF522. Já abertos antes: wḍʾ p.605/PDF657, gabra p.178/PDF230, ʾaḥadu p.12/PDF64. śawaya, p.539/PDF591, só na camada de texto.
- Limites: o escaneado não distingue ኦ de አ nem ኀ de ኅ; ficaram as formas recebidas. Pontuação não comparada.
- Arquivos: `jubileus-05-original.json` e `jubileus-06-original.json` de trabalho; retificações dos capítulos 5 e 6, a do 6 criada agora; [conferência dos capítulos 5-6](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-05-06-conferencia.md), .md e .json; conferência da revisão de 08/12; DECISOES.md, F37; LICOES.md, L053; PROGRESSO.md.
- Pendências: tradução dos capítulos 5 e 6, que completa o lote 2-6 da F36; 39 dúvidas abertas em 1-4; nomes e texto sem aprovação; balanço do livro só no fim.


## 08/12/2026: tradução de Jubileus 5-6

- Pedido de Walber: "Sim, traduzir". Completa o lote 2-6 da F36.
- Ordem: análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio inglês, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; releitura; comparação com CSCO511 p.31-43/PDF68-80; notas e registros.
- Leslau, imagens abertas nesta etapa, além das da conferência: raʿāyi p.460, tābot p.570, mənbāḥbāḥt e baḥakʷ p.91, ṣənḥāḥ p.560, ṣew p.565, manṭiṭ p.352, māḥsəʿ e maḥaḍa p.337, ṭali p.590, dadak p.123, sisāy e ʾansosawa p.517, tamāḥlala p.335, mannana p.350, ləwwus p.321, ḥəlyān p.231, mogas p.333, śarrawa p.535, kafala p.276, ḥawwaṣa p.250, qast p.447, zakr e təzkār p.636, ḍamara p.150, qʷaraṣa p.444, ʿṣf p.75 (só a continuação), śəbḥ p.525, ʾabasā p.5, gegaya p.185, ʿamaḍā p.63, damsasa p.136, taʿadawa p.56, ʾaʿrafa p.69, ʾamāsana p.366, naḍafa p.387, ḥaddasa p.225, tamaḥara p.336, natga p.407, ʾastarʾaya p.459, ḫadaga p.258, saraya p.515 e siʾol p.480. Página PDF = impressa + 52.
- Transcrição: 6:31 ተቈርዐ passou a ተቈርፀ, pelo impresso p.40/PDF57, linha 12, e pelo lema do aparato; a forma recebida não dava palavra no dicionário. 5:31: pontuação ። reposta. As duas tinham escapado da conferência integral. Total de 5-6: dezenove retificações.
- Mudanças depois da comparação e das consultas: 5:6, 5:10, 5:16, 5:17, 6:4, 6:12, 6:24, 6:37 e 6:38; marcas [?] acrescentadas em 6:1, 6:21 e 6:31. Mantido contra o apoio, com nota: 5:14, 5:19, 5:22, 6:2, 6:3, 6:19 e 6:21.
- Alinhamento em 1-4, depois de varrer as mesmas palavras ge’ez: 3:28 andam, 3:32 início do mês, 4:26 transgressão.
- Resultado: capítulo 5 com 32 versículos e sete [?] em cinco; capítulo 6 com 38 e dezesseis [?] em catorze. Livro: 200 versículos e prólogo, 201 notas, 62 [?] em 54 versículos.
- Verificação: gerador com seis capítulos; todo texto e nota no Markdown e no HTML; toda diferença da transcrição registrada; sem travessão. Captura visual do HTML não feita.
- Arquivos: dados, análise, consultas, pendências e primeiro rascunho dos capítulos 5 e 6; jubileus-05.md, jubileus-06.md e jubileus-leitura.html regerados; dados e pendências de 3 e 4; retificações de 5 e 6; conferência da transcrição com acréscimo; [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-05-06-traducao-conferencia.md); GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L054 e L055; CATALOGO.md.
- Pendências: 62 dúvidas abertas; nomes e texto sem aprovação; próximo lote depende de Walber; balanço do livro só no fim.


## 08/12/2026: tradução de Jubileus 7-11

- Pedido de Walber: "Sim, 7 a 11", registrado na F38. Lote de cinco capítulos, 144 versículos.
- Ordem: conferência integral da transcrição de HaCohen contra CSCO510 p.42-72/PDF59-89 antes de traduzir (F37); análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; comparação com CSCO511 p.43-69/PDF80-106; notas, glossário e pendências.
- Transcrição: 37 falhas em 33 versículos, 8 no capítulo 7, 8 no 8, 4 no 9, 9 no 10 e 8 no 11. Três palavras puladas (7:25 ዘከዐዉ, 10:21 e 11:4), nove de pontuação, as demais letras trocadas. Detalhes na [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-07-11-conferencia.md). Os números de linha dados pelos leitores auxiliares foram conferidos nas faixas ampliadas antes de entrar no registro.
- Leslau, imagens abertas nesta etapa, além das da conferência (impressa/PDF): ʾatata 46/98, maṣwata e məṣwāt 371/423, kʷannana 287/339, ʿəḍā 57/109, ʿlw 62/114, rasʿa 473/525, sagal 491/543, dawal 145/197, ʿoda 77/129, dadak 123/175, qaśama 448/500, ṣallala 555/607, tabawḥa 115/167, malʾak 303/355, tabaʾasa 82/134, ganfal 197/249, ṣəbur 546/598, maraga 357/409, sazr 523/575, śoṭa 521/573, nataga 407/459, hakaka 216/268, śarʿa 533/585, ʾakala e ʾəkul 15/67, ʿabra 54/106, galafa 190/242, ḥaql 239/291, heda 220/272, ʾaraya 40/92, ṣnṣn 561/613, sabaka 484/536, mannana 350/402. Não localizados no Leslau nesta sessão, por isso com [?] onde o sentido depende deles: gamṣa, dəngāg, marqe, tusḥat, wəśāṭe, mbl, wafaṭa, śarawa, məʿrāf e a palavra do arado de 11:23.
- Mudanças depois da comparação e das consultas: 53 versículos, listados com o primeiro rascunho ao lado na [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-07-11-traducao-conferencia.md). As principais: 7:17 norte passou a sul, porque em Jubileus ደቡብ é norte e ሰሜን é sul, como no capítulo 8; 10:21 reestruturado pelas medidas da torre; 7:30 caridade; 7:36 criador do céu, da terra e de tudo; 10:24-25 transtornou e cessaram.
- Emendas desfeitas: o primeiro rascunho tinha seguido emendas implícitas em 7:18 (nasceu), 10:9 (faça[-se]), 11:1 ([ano]) e 11:24 (objeto acrescentado). Voltaram ao texto impresso, com a dúvida em [?] e nota.
- Nomes: na finalização, onze formas foram corrigidas pela regra única do glossário (primeira ordem a, sexta pronunciada e): Endake, Farnak, Sak, Dafa, Kaladewon, Kaldewon, Kaladawyan, Kaladawiyan, Magog, Geyon. Em 10:8 o vocativo ficou Egzio, como em 1:19. Em 8:3 o verbo ረስዐ ficou agiu impiamente[?], porque pecado é reservado a ኀጢአት.
- Resultado: capítulo 7 com 39 versículos e cinco [?] em cinco; 8 com 30 e oito em seis; 9 com 15 e dois em dois; 10 com 36 e onze em oito; 11 com 24 e cinco em quatro. Lote: 31 [?] em 25 versículos. Livro: 344 versículos e prólogo, 345 notas, 93 [?] em 79 versículos.
- Verificação: gerador com onze capítulos; todo texto e nota no Markdown e no HTML; toda diferença entre a transcrição recebida e a de trabalho registrada; sem nomes na forma antiga; sem travessão. Toda palavra ge’ez citada nas notas foi conferida por script contra o versículo. Captura visual do HTML não feita.
- Arquivos: em 01-fontes, os ge’ez recebidos de 7-11 e origem-07-11.json; em _trabalho, original, original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo, e as duas conferências; jubileus-07.md a jubileus-11.md e jubileus-leitura.html regerados; GLOSSARIO.md com 93 propostas de nomes e escolhas de vocabulário; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L056 a L059; CATALOGO.md; DECISOES.md, F38.
- Pendências: 93 dúvidas abertas no livro; nomes e texto sem aprovação; próximo lote depende de Walber; balanço do livro só no fim.
