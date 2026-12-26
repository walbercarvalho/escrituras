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


## 08/12/2026: tradução de Jubileus 12-16

- Pedido de Walber: "Sim, 12 a 16", registrado na F39. Lote de cinco capítulos, 149 versículos.
- Ordem: conferência integral da transcrição de HaCohen contra CSCO510 p.72-98/PDF89-115 antes de traduzir (F37); análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; comparação com CSCO511 p.69-102/PDF106-139; notas, glossário e pendências.
- Transcrição: 42 falhas em 34 versículos, 8 no capítulo 12, 14 no 13, 8 no 14, 8 no 15 e 4 no 16. Sete palavras puladas (12:1, 12:15, 12:28, 13:11, 14:2, 14:14, 14:21), sete de pontuação ou colchete, as demais letras trocadas. Detalhes na [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-12-16-conferencia.md).
- Leslau: 170 registros de consulta com imagem aberta, nos arquivos jubileus-12-consultas.json a jubileus-16-consultas.json. A maior parte foi recortada por leitores auxiliares, que registraram lema, página e glosa lidos na imagem; doze verbetes foram abertos pelo tradutor para fechar dúvidas: ʾamara 25/77, malakot 344/396, libā 304/356, kabra 274/326, ṭali 590/642, zabḥa 631/683, maftəw 171/223, malʾak 303/355, nafsāt e nafəst 389/441, ʾatata 46/98, ḥawwaṣa 250/302, ʿoda 77/129.
- Comparação com CSCO511: feita sobre o texto extraído do apoio, com um leitor auxiliar por capítulo; os relatórios estão em [notas do apoio](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-12-16-apoio-notas.md). Cada ponto levantado foi conferido no ge’ez de trabalho antes de mudar o português. Em 16:31 o impresso foi reaberto (CSCO510 p.98/PDF115, linha 14 e aparato): ይጼብሕ confirmado, raiz amanhecer; o apoio traduz como louvor, sem nota, e não foi seguido.
- Mudanças depois da comparação e das consultas: 34 versículos, listados com o primeiro rascunho ao lado na [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-12-16-traducao-conferencia.md). As principais: 15:26 ሥጋ ፡ ነፍስቱ passou de carne da sua alma a carne do seu sexo, porque ነፍስቱ é ነፍስት (corpo, genitais, Leslau p.389) com sufixo, não ነፍስ; 14:14 eu julgarei por eles passou a eu os julgarei; 14:18 Egziabher pactuou aliança, porque ኪዳን não está em construto; 14:20 renovou a festa e a ordenação, sufixo antecipando o objeto; 13:8, 13:15 e 13:25 construtos e relativa refeitos; 16:9 nenhuma descendência; 16:13 e 16:18 conjunções devolvidas; 12:3 mudez; 12:7 se apegou.
- Fora do lote: 1:19 desvio passou a erro, para ስሕተተ ፡ ልብ, como nos demais lugares do livro; nota J01 e página do capítulo 1 atualizadas.
- Nomes: 58 propostas novas pela regra única; doze nomes já registrados mantidos. A mulher de Abram fica Sora, Soray, Saray e Sara conforme o impresso de cada trecho.
- Resultado: capítulo 12 com 31 versículos e um [?]; 13 com 29 e oito em sete; 14 com 24 e cinco em cinco; 15 com 34 e seis em seis; 16 com 31 e sete em seis. Lote: 27 [?] em 25 versículos. Livro: 493 versículos e prólogo, 494 notas, 120 [?] em 104 versículos.
- Verificação: gerador com dezesseis capítulos; todo texto e nota no Markdown e no HTML; toda diferença entre a transcrição recebida e a de trabalho registrada; sem travessão. As palavras ge’ez citadas nas notas foram conferidas por script contra o capítulo; as que não estão no texto são lemas de dicionário, formas do glossário ou do aparato. Captura visual do HTML não feita.
- Arquivos: em 01-fontes, os ge’ez recebidos de 12-16 e origem-12-16.json; em _trabalho, original, original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo, as duas conferências e as notas do apoio; jubileus-12.md a jubileus-16.md, jubileus-01.md e jubileus-leitura.html; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L060 a L062; CATALOGO.md; DECISOES.md, F39.
- Pendências: 120 dúvidas abertas no livro; nomes e texto sem aprovação; próximo lote depende de Walber; balanço do livro só no fim. Para o relato: a linha de Lud no glossário traz na coluna ge’ez ሉደ, e o impresso tem ወሉድ; Mesek e Gebts não seguem o mesmo tratamento de encontro consonantal. Não corrigidos neste lote.

## 08/12/2026: tradução de Jubileus 17-21

- Pedido de Walber: "Sim, 17 a 21", registrado na F40. Lote de cinco capítulos, 107 versículos.
- Ordem: conferência integral da transcrição de HaCohen contra CSCO510 p.99-119/PDF116-136 antes de traduzir (F37); análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; comparação com CSCO511 p.102-127/PDF139-164; notas, glossário e pendências.
- Transcrição: 26 falhas em 24 versículos, 9 no capítulo 17, 6 no 18, 1 no 19, 1 no 20 e 9 no 21. Duas palavras puladas (18:10, o segundo Abreham; 20:2, o segundo አሐዱ), cinco de pontuação, as demais letras trocadas. Detalhes na [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-17-21-conferencia.md). Depois da consulta ao Leslau, três itens da lista de formas mantidas foram atualizados: 19:28 ይመብሉ é o verbo mabbala, dominar, e não erro por ይመልኩ; 17:10 ኤልያስ é oliveira; 21:12 ክመ tem ከመ em três manuscritos.
- Leslau: 143 registros de consulta com imagem aberta, nos arquivos jubileus-17-consultas.json a jubileus-21-consultas.json. A maior parte foi recortada por leitores auxiliares, que registraram lema, página e glosa lidos na imagem; o verbete mabbala 328/380 foi aberto pelo tradutor; ḫʷallaqʷa 261/313 vem da consulta de 14:4. Uma palavra sem verbete: ሬዋ, 21:13, que fica rewa[?].
- Comparação com CSCO511: feita sobre o texto extraído do apoio, com um leitor auxiliar por capítulo; os relatórios estão em [notas do apoio](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-17-21-apoio-notas.md). Cada ponto levantado foi conferido no ge’ez de trabalho antes de mudar o português.
- Mudanças depois da comparação e das consultas: 32 versículos, listados com o primeiro rascunho ao lado na [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-17-21-traducao-conferencia.md). As principais: 20:5 pastores[?] passou a gigantes, forma já fixada em 5:1; 21:19 a terra, emenda de Dillmann que entrara sem marca, voltou a e o sangue[?]; 21:8 separado, sentido do latim, passou a envolto[?], sentido do ge’ez; 21:12 a palavra ክመ estava traduzida duas vezes e as árvores foram identificadas pelo Leslau; 17:15-18 e 19:8-9 distinguem crente (መሀይምን) de fiel (ምእመን); 17:16 prefere, que o verbete não dá, passou a se compraz; 18:3 selou passou a carregou; 20:6 escárnio passou a jactância[?]; 17:3, 17:5, 18:19, 19:17, 20:8 e 21:10 recuperaram sufixo, preposição ou palavra omitida.
- Nomes: 21 propostas novas pela regra única. Qiryatarbaq do primeiro português passou a Qariyatarbaq, porque ቀ é de primeira ordem. Maday de 19:12 é outra pessoa com a grafia de 7:19; Arab, povo, tem a grafia de ዐረብ, ocidente.
- Resultado: capítulo 17 com 18 versículos e um [?]; 18 com 19 e um; 19 com 31 e quatro em quatro; 20 com 13 e três em três; 21 com 26 e doze em seis. Lote: 21 [?] em 15 versículos. Livro: 600 versículos e prólogo, 601 notas, 141 [?] em 119 versículos.
- Verificação: gerador com 21 capítulos; todo texto e nota no Markdown e no HTML; toda diferença entre a transcrição recebida e a de trabalho registrada; sem travessão. As palavras ge’ez citadas nas notas foram conferidas por script contra o capítulo; as 36 que não estão no texto são lemas de dicionário, formas do glossário ou do aparato. Captura visual do HTML não feita.
- Arquivos: em 01-fontes, os ge’ez recebidos de 17-21 e origem-17-21.json; em _trabalho, original, original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo, as duas conferências e as notas do apoio; jubileus-17.md a jubileus-21.md e jubileus-leitura.html; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L063 a L066; CATALOGO.md; DECISOES.md, F40.
- Pendências: 141 dúvidas abertas no livro; nomes e texto sem aprovação; próximo lote depende de Walber; balanço do livro só no fim.

## 08/12/2026: tradução de Jubileus 22-26

- Pedido de Walber: "Sim, 22 a 26", registrado na F41. Lote de cinco capítulos, 153 versículos.
- Ordem: conferência integral da transcrição de HaCohen contra CSCO510 p.119-148/PDF136-165 antes de traduzir (F37); análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; comparação com CSCO511 p.127-170/PDF164-207; notas, glossário e pendências.
- Transcrição: 39 falhas em 35 versículos, 9 no capítulo 22, 5 no 23, 14 no 24, 5 no 25 e 6 no 26. Quatro palavras puladas (22:1, 24:2, 24:20, 26:20), 18 de pontuação ou posição de colchete, as demais letras trocadas. O registro recebido 26:32 junta 26:32 e 26:33: o texto de trabalho segue a divisão do impresso (p.148/PDF165), e o capítulo fica com 35 versículos; a forma recebida está guardada no dado de 26:33. Detalhes na [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-22-26-conferencia.md).
- Leslau: 102 registros de consulta com imagem aberta, nos arquivos jubileus-22-consultas.json a jubileus-26-consultas.json. Duas páginas duplas do PDF davam a página impressa errada na conversão automática (637 por 636, 132 por 131); corrigidas nos registros do capítulo 23. Sem verbete: ወተቈርዐ (24:33) e ዐዛ (26:22), que ficam com [?]; ሰከሕካሕ (23:13) só dá palha e fica sakahkah[?].
- Releitura do impresso pela F37 nos pontos em que o dicionário não fechava: 24:33 confirmou ዐ, não ፀ; 25:19 confirmou መ, não ወ. As formas recebidas ficaram, com [?] e nota.
- Comparação com CSCO511: feita sobre o texto extraído do apoio, com um leitor auxiliar por capítulo; os relatórios estão nas [notas do apoio](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-22-26-apoio-notas.md). Cada ponto levantado foi conferido no ge’ez de trabalho antes de mudar o português.
- Mudanças depois da comparação e das consultas: 47 versículos, listados com o primeiro rascunho ao lado na [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-22-26-traducao-conferencia.md). As principais: 22:16-19 com os sufixos no masculino, como estão no ge’ez; 23:13 lista dos males pelo Leslau; 24:3 ancianidade (ልህቃን), distinta de primazia (ቅድመት, 24:6); 26:6-11 cabritos, pela forma fixada em 6:2; 26:32 é só uma a tua bênção; 26:35 ameaçava. A consulta e a comparação retiraram 33 marcas [?] do primeiro rascunho, em 22 versículos, e acrescentaram três (22:28, 23:21, 24:33).
- Nomes: 10 propostas novas pela regra única (Kaladawiyan, Abemelek, Felsteem, Geraro, Geraron, Feranga[?], Akozat, Fikol, Keteem, Keftur). Geraro e Geraron ficam como impressos. Edom de 24:6, nome de Esaw, tem a grafia do Edom (Éden) de 2:7; os dois usos ficam separados por nota. Os poços de 24:19-20 vão traduzidos pelo sentido, porque o texto explica o nome.
- Resultado: capítulo 22 com 30 versículos e quatro [?] em três; 23 com 32 e seis em quatro; 24 com 33 e quatro em quatro; 25 com 23 e quatro em quatro; 26 com 35 e cinco em cinco. Lote: 23 [?] em 20 versículos. Livro: 753 versículos e prólogo, 754 notas, 164 [?] em 139 versículos.
- Verificação: gerador com 26 capítulos; todo texto e nota no Markdown e no HTML; toda diferença do lote entre a transcrição recebida e a de trabalho registrada; sem travessão. A verificação do livro acusa só a diferença antiga de 5:27, fora do lote. As palavras ge’ez citadas nas notas foram conferidas por script contra o capítulo; as 21 que não estão no texto são lemas de dicionário. Captura visual do HTML não feita.
- Arquivos: em 01-fontes, os ge’ez recebidos de 22-26 e origem-22-26.json; em _trabalho, original, original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo, as duas conferências e as notas do apoio; jubileus-22.md a jubileus-26.md e jubileus-leitura.html; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L067 a L069; CATALOGO.md; DECISOES.md, F41.
- Pendências: 164 dúvidas abertas no livro; nomes e texto sem aprovação; próximo lote depende de Walber; balanço do livro só no fim.

## 08/12/2026: tradução de Jubileus 27-31

- Pedido de Walber: "Sim, 27 a 31", registrado na F42. Lote de cinco capítulos, 135 versículos.
- Ordem: conferência integral da transcrição de HaCohen contra CSCO510 p.149-175/PDF166-192 antes de traduzir (F37); análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; comparação com CSCO511 p.170-208/PDF207-245; notas, glossário e pendências.
- Transcrição: 13 falhas em 13 versículos, 4 no capítulo 27, 2 no 28, nenhuma no 29, 2 no 30 e 5 no 31. Uma palavra pulada (27:14, ያዕቆብ), 3 de pontuação, as demais letras trocadas. A segunda metade de 31:30 vinha numa linha da tabela sem número e foi unida ao versículo, como no impresso (PDF191). Os números de versículo da transcrição conferem com os do impresso nos cinco capítulos. Detalhes na [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-27-31-conferencia.md).
- Leslau: 120 registros de consulta com imagem aberta, nos arquivos jubileus-27-consultas.json a jubileus-31-consultas.json. Sem sentido de cor para ከቦ e ክቦ (28:27-28): o Leslau só tem kəbo, esterco seco (p.272/PDF324); ficam kabo[?] e kebo[?].
- Comparação com CSCO511: feita sobre o texto extraído do apoio, com um leitor auxiliar por capítulo; as notas de 30:2-3 e 30:7-8 foram vistas na imagem. Os relatórios estão nas [notas do apoio](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-27-31-apoio-notas.md). Cada ponto levantado foi conferido no ge’ez de trabalho antes de mudar o português.
- Mudanças depois da comparação e das consultas: 37 versículos, listados com o primeiro rascunho ao lado na [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-27-31-traducao-conferencia.md). As principais: ጸሎት passa a voto em 27:27, 31:1, 31:26 e 31:29, porque a fórmula é o voto de Betel; ጸዐነ é carregar, não fazer montar (29:4, 31:26, 31:27); 28:23 data refeita, no sétimo [dia] do sétimo mês, no sexto ano da quarta semana; 28:27-28 cores do rebanho pelo Leslau; 29:8 ፍሥሐት é montão, e as três marcas caíram; 30:8 fornicador e impuro, pessoas; 30:10 torná-lo, masculino, como o sufixo; 30:16 [assim] entre colchetes; 31:2 derreteram, a leitura do texto, e carvalho (ድርዮስ); 31:9 escuridão; 31:21 o [que é] em justiça. Grafias do texto restauradas: Maspetomya (መስጴጦምያ, 27:10-13, 29:12, 29:18), diferente de Mespetomya (9:5), e Maelet (29:18).
- Nomes: 49 propostas novas pela regra única, entre elas os doze filhos de Yaaqob e Dina, os lugares da terra dos Rafaem (29:9-10) e os de Saqimon (30). Ficam como impressas as grafias duplas Balan e Bala, Siir e Sir, Sawima, Saqima e Saqimon. Rafael de 29:9 é a grafia do texto; o editor lê Refaim, em nota.
- Resultado: capítulo 27 com 27 versículos e três [?] em três; 28 com 30 e oito em cinco; 29 com 20 e um em um; 30 com 26 e um em um; 31 com 32 e três em três. Lote: 16 [?] em 13 versículos, contra 39 no primeiro português. Livro: 888 versículos e prólogo, 889 notas, 180 [?] em 152 versículos.
- Verificação: gerador com 31 capítulos; todo texto e nota no Markdown e no HTML; contagem de palavras igual entre ge’ez recebido e exibido; toda diferença do lote entre a transcrição recebida e a de trabalho registrada; sem travessão e sem nome antigo. As palavras ge’ez citadas nas notas foram conferidas por script contra o capítulo: cinco formas citadas sem o prefixo ou sem uma palavra foram corrigidas (27:11, 28:29, 29:4, 31:1, 31:15); as restantes que não estão no texto são lemas de dicionário ou variantes. Captura visual do HTML não feita.
- Arquivos: em 01-fontes, os ge’ez recebidos de 27-31 e origem-27-31.json; em _trabalho, original, original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo, as duas conferências e as notas do apoio; jubileus-27.md a jubileus-31.md e jubileus-leitura.html; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L070 a L073; CATALOGO.md; DECISOES.md, F42.
- Pendências: 180 dúvidas abertas no livro; nomes e texto sem aprovação; próximo lote depende de Walber; balanço do livro só no fim.

## 08/12/2026: versão de leitura fluida de Jubileus (F44)

- Pedido de Walber: nova versão HTML só com o português, versículos em texto corrido, nomes na forma portuguesa com o original entre parênteses. Cinco respostas registradas na F44: alcance (todos os nomes com forma corrente), frequência (primeira ocorrência de cada capítulo), forma do original (transliteração e ge’ez), marcas (acrescentado em cinza, dúvida como ? sobrescrito) e Egziabher = Senhor, Amlak = Deus.
- Arquivos: [gerador](ferramentas/gerar-leitura-fluida-jubileus.py), [tabela de nomes](ferramentas/jubileus-leitura-fluida-nomes.tsv) com 200 formas (transliteração, português, ge’ez do glossário, restrição de capítulo quando a mesma grafia tem dois referentes: Edom é Éden antes do capítulo 24; Dina e Balan só a partir do 28; Melka é Milca só no 19) e a [página](05-traducao/jubileus/01-edicao-comparada/jubileus-leitura-fluida.html).
- Resultado: capítulos 1 a 31, 889 unidades, 1513 trocas de nome, 501 parênteses de primeira ocorrência; os 45 parênteses antigos do rascunho (forma portuguesa depois da transliterada) foram invertidos. Egziabher recebe artigo e contração (do Senhor, ao Senhor). Nomes sem forma portuguesa corrente (Awan, Mastema, Misur) e formas iguais nas duas línguas (Sem, Sara, Betel) ficam como estão. Parágrafos por regra simples: novo parágrafo em versículo que abre com data ou transição, ou a cada oito versículos.
- Os capítulos de estudo, os dados e o glossário não mudaram. Capítulos novos entram rodando o gerador; nomes novos precisam de linha na tabela.

- 08/12/2026, ajustes do mesmo dia: painel de tema e tamanho, depois um versículo por linha, e por fim o leitor no estilo de livro eletrônico (registro na F44). A página é montada de três peças em [ferramentas/leitura-fluida/](ferramentas/leitura-fluida/) (modelo.html, leitor.css, leitor.js) e continua num arquivo só, sem internet. Testado no Playwright em 400 e 1280 px: virar página, menu, busca com volta, destaque, duas páginas, rolagem, tema preto; a posição se mantém em dez trocas seguidas de tamanho, margem e modo. O painel de navegador do app não redesenha a página quando ela está oculta, por isso os testes visuais foram feitos no Playwright.

## 08/12/2026: tradução de Jubileus 32-36

- Pedido de Walber: "sim, 32 a 36. quantos ainda faltam?", registrado na F43. Lote de cinco capítulos, 129 versículos. Respondido no chat: depois deste lote faltam os capítulos 37 a 50, catorze capítulos.
- Ordem: transcrição de HaCohen dos capítulos 32 a 36 obtida e guardada em 01-fontes com origem-32-36.json; conferência integral contra CSCO510 p.175-201/PDF192-218 antes de traduzir (F37); análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; comparação com CSCO511 p.208-242/PDF245-279; notas, glossário e pendências.
- Transcrição: 19 falhas em 18 versículos, 3 no capítulo 32, 2 no 33, 3 no 34, 8 no 35 e 3 no 36. Uma palavra pulada (36:10, ዘይነድድ), 2 de pontuação (32:29; 34:20, no colchete do editor), uma palavra trocada (33:10, ነገሩ por ገብሩ), as demais letras de ordem ou consoante trocadas. O capítulo 35 teve cinco falhas do mesmo tipo e foi relido inteiro por outro leitor, sem nova diferença. Mantidos como recebidos, com nota: 33:12 ይከን (o aparato cita ይኩን), 33:18 ወአነተኒ e 35:12 ለቡ, os três assim no impresso. O fim de 33:9 vinha numa linha da tabela sem número e foi unido ao versículo, como no impresso. Detalhes na [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-32-36-conferencia.md).
- Leslau: 117 registros de consulta com imagem aberta, nos arquivos jubileus-32-consultas.json a jubileus-36-consultas.json. Não estão no Leslau: ሐዩው (33:15), ጸው (35:8), ኬጣዊ (36:2) e o sentido de confiar para ተሐበየ (35:26).
- Comparação com CSCO511: feita sobre o texto extraído do apoio, com um leitor auxiliar por capítulo; nenhuma nota precisou da imagem. Os relatórios estão nas [notas do apoio](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-32-36-apoio-notas.md). Cada ponto levantado foi conferido no ge’ez de trabalho antes de mudar o português.
- Mudanças depois da comparação e das consultas: 47 versículos, listados com o primeiro rascunho ao lado na [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-32-36-traducao-conferencia.md). As principais: touros, não novilhos (32:4, 32:6); colchetes que escolhiam uma leitura saíram (33:7 [e afastada], 33:20 [convém], 35:15 [no juramento], este igual à leitura isolada do ms. 38); preposição do texto restaurada (33:17 no meio, 35:10 de diante); 34:3 o espírito estava triste por ele, verbo simples, não causativo; 34:13 ficou febril; 34:17 não sacudiu [o luto] e desça eu; 34:18 o [que] fazia chorar [por] Yosef; 35:13 desde que nasceu, singular; 35:22 misericórdia[?], a palavra do texto, no lugar de seio; 35:23 eu mesmo; 36:2 monumento de sepultura (ዝኅር), distinto de memorial. Em 35:4, 35:24 e 35:26 a dúvida sobre a pessoa do verbo caiu: ኢይ- é também a negação da primeira pessoa.
- Nomes: 42 propostas novas pela regra única, entre elas Benyam, Tosaka, Efrata, Beta Lehem, as cidades de 34:4-8 e as mulheres dos filhos de Yaaqob (34:20). Grafias duplas ficam como impressas: Seragan e Saregan, Selo e Silo, Gaaz e Gagaas, Maanisakir e Amanisakir. Gentílicos transliterados seguem o glossário: Esmaelawiyan (34:11, grafia com ኤ), Kananawit, Gebtsawit e Ketawi. [Neeman ?] de 34:20 fica com o colchete e a interrogação do editor. O critério para Tosaka, nome que o próprio texto explica (foi acrescentado), fica para Walber.
- Resultado: capítulo 32 com 34 versículos e quatro [?] em quatro; 33 com 23 e três em três; 34 com 21 e dois em dois; 35 com 27 e três em três; 36 com 24 e três em dois. Lote: 15 [?] em 14 versículos, contra 38 no primeiro português. Livro: 1017 versículos e prólogo, 1018 notas, 195 [?] em 166 versículos.
- Verificação: gerador com 36 capítulos; todo texto e nota no Markdown e no HTML; contagem de palavras do ge’ez conferida; toda diferença do lote entre a transcrição recebida e a de trabalho registrada; sem travessão e sem nome antigo. O verificador acusa no capítulo 5 um trecho de retificação antiga (ወሀሎ ፡ ማያት) que ele não casa; o arquivo não mudou neste lote. As palavras ge’ez citadas nas notas foram conferidas por script: duas citações corrigidas (32:32 ከብራታን, 32:33 ዐሡሩ ፡ ወአሚሩ); as demais que não estão no texto são lemas de dicionário ou formas da transcrição recebida. Captura visual do HTML não feita.
- Leitura fluida (F44): 14 entradas de nomes do lote com forma portuguesa corrente acrescentadas à tabela de nomes (Benjamim, Efrata, Belém, Zilpa, Siló, Bete-Horom, Timnate-Heres, Potifar, Asenate, cananeia, egípcia, Efrom, heteu) e versão de leitura gerada de novo, agora com 36 capítulos. O gerador ganhou uma exceção, como a de Sala: em 34:8 Robel é cidade e não vira Rúben. Os nomes de identificação incerta (Tafu, Ares, Seragan, Gaaz, Maanisakir, Qafratefa, Elew, Kabratan, Magdaladraef) ficam transliterados.
- Arquivos: em 01-fontes, os ge’ez recebidos de 32-36 e origem-32-36.json; em _trabalho, original, original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo, as duas conferências e as notas do apoio; jubileus-32.md a jubileus-36.md, jubileus-leitura.html e jubileus-leitura-fluida.html; tabela de nomes e gerador da leitura fluida; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L074 a L077; CATALOGO.md; DECISOES.md, F43.
- Pendências: 195 dúvidas abertas no livro; nomes e texto sem aprovação; critério para nomes explicados pelo texto (Tosaka); próximo lote, 37-41, depende de Walber; balanço do livro só no fim.

## 08/12/2026: leitor para todos os livros e estante (F45)

- Pedido de Walber: usar o leitor de Jubileus em todos os livros, inclusive nos que ainda serão traduzidos (Enoque, Nag Hammadi). Sete respostas registradas na F45: um arquivo por livro e uma estante; a regra de nomes da F44 vale para todos, com uma tabela por livro; os rolos do Mar Morto em texto corrido, com o número da linha pequeno; nomes de Deus pelo sentido (El e Elohim = Deus, Elyon = Altíssimo, Mareh = Senhor, YHWH = SENHOR em versalete); passo 7 do AGENTS.md alterado; escopo desta vez Jubileus, 1QS e Gênesis Apócrifo; termos preservados de sentido único passam ao português, os de sentido duplo ou incerto ficam transliterados.
- Arquivos: [gerador único](ferramentas/leitura-fluida/gerar.py), [fichas dos livros](ferramentas/leitura-fluida/livros.json), tabelas de nomes em [ferramentas/leitura-fluida/nomes/](ferramentas/leitura-fluida/nomes/) (jubileus.tsv com 215 formas, 1qs.tsv com 18, 1qapgen.tsv com 100), [modelo da estante](ferramentas/leitura-fluida/estante-modelo.html), leitor comum (modelo.html, leitor.css, leitor.js) e as páginas geradas: [estante](05-traducao/estante.html), [Regra da Comunidade](05-traducao/mar-morto/01-regra-da-comunidade/1qs-leitura-fluida.html), [Gênesis Apócrifo](05-traducao/mar-morto/02-genesis-apocrifo/1qapgen-leitura-fluida.html) e Jubileus.
- Livro novo entra com uma ficha em livros.json e uma tabela em nomes/. A tabela ganhou três colunas: exceção (texto seguinte ou "capítulo|texto"), artigo (o, a, os, as, com contração: do Egito, dos céus, ao Senhor) e a possibilidade de repetir a mesma forma com regra de capítulo diferente (Mitsrayin é Egito sem artigo na genealogia da coluna XII). Quando a glosa da versão de estudo terminava em preposição ("Mareh (מרה, Senhor da) grandeza"), a preposição fica no texto (Senhor da grandeza). Nos rolos, a linha anterior decide início de frase e artigo, porque a frase atravessa linhas.
- Jubileus pelo gerador novo: 1018 de 1018 versículos iguais ao arquivo anterior, com uma diferença aceita: forma igual nas duas línguas mostra só o original no parêntese ("Efrata (ኤፍራታ)"). As exceções de Sala e de Robel em 34:8 passaram para a coluna de exceção.
- 1QS: 285 linhas em 11 colunas, 153 trocas, 55 parênteses de primeira ocorrência. YHWH de VIII,14 (no rolo, quatro pontos) sai como Senhor em versalete. Beliyyaal em X,21 é substantivo (perversidade) e fica transliterado com a glosa. maskil e mevaqqer ficam transliterados, com o sentido no parêntese: a glosa é uma frase que não cabe depois do artigo ("o o que tem entendimento").
- Gênesis Apócrifo: 350 linhas em 17 colunas e os fragmentos 1Q20 no fim, 324 trocas, 182 parênteses. Títulos divinos: Deus, Altíssimo, Senhor, meu Senhor (Mari), Rei (Melekh), Santo (Qaddisha), Soberano (Shallit). Paro sai Faraó, sem artigo, como nome; Paran sai Parã, a forma do texto, e não El-Parã da glosa. Ficam transliterados os nomes sem glosa no estudo (Tidal, Kaftukh, Karmona) e ruach, de sentido variável (espírito, vento).
- Verificação: busca por script de artigo duplicado, contração errada, maiúscula no meio da frase e glosa esquecida, nos dois rolos; toda linha aponta para uma âncora que existe na versão de estudo (285 e 350). Playwright: estante e Gênesis Apócrifo em 1400 px; 1QS em 400 px na coluna X, com a poesia em linhas; Jubileus em 1400 px; links da estante e de volta; nenhum erro de script.
- Revisão independente (Fable 5.2, sem a conversa de quem construiu), linha a linha contra os dados: nenhum artigo duplicado, contração errada, preposição perdida ou nome trocado indevidamente. Corrigido: 1QapGen V,3-4, preposição no fim da linha anterior ("filhos de | céus" passa a "filhos dos | céus"); XXI,29-30, Eil Paran partido entre linhas, agora "El (Eil, איל) | Parã (Paran, פרן)"; o parêntese da primeira ocorrência mostra a forma exata da linha quando a versão de estudo a registrou (מרכון em X,9, רוחהא em II,13, רוחא "vento" em XIII,17, נפיליא, עיריא, שמין). Mantidos: "Amém" com maiúscula depois de dois-pontos (fala direta, mesma regra de Jubileus) e Faraó com maiúscula, como nome. Continuam transliterados os nomes sem glosa no estudo (Arqabat, Parwayin, Lubar, Tinah, Karmona, Gadira, Amana, Kaftukh, Tidal, Bera, Bela, Sarai).
- Pendências: conferência de Walber no Chrome; o gerador antigo (ferramentas/gerar-leitura-fluida-jubileus.py) e a tabela antiga continuam na pasta até Walber decidir; commit.

- 08/12/2026, a pedido de Walber: apagados o gerador antigo (ferramentas/gerar-leitura-fluida-jubileus.py) e a tabela antiga de nomes de Jubileus (ferramentas/jubileus-leitura-fluida-nomes.tsv), substituídos por ferramentas/leitura-fluida/. Os dois continuam no histórico do git.

## 08-09/12/2026: tradução de Jubileus 37-41

- Pedido de Walber: "Sim, 37 a 41", registrado na F46. Lote de cinco capítulos, 108 versículos. Depois deste lote faltam os capítulos 42 a 50, nove capítulos.
- Ordem: transcrição de HaCohen dos capítulos 37 a 41 obtida e guardada em 01-fontes com origem-37-41.json; conferência integral contra CSCO510 p.201-220/PDF218-237 antes de traduzir (F37); análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; comparação com CSCO511 p.242-276/PDF279-313; notas, glossário e pendências.
- Transcrição: 28 falhas em 24 versículos, 7 no capítulo 37, 10 no 38, 2 no 39, 3 no 40 e 6 no 41. Seis palavras puladas (37:2, 37:21, 38:3, 38:12, 40:12, 41:25), seis de pontuação (37:15, 38:14, 39:4, 40:7, 41:12, 41:15), as demais letras trocadas, uma letra omitida (41:1) e uma sílaba a mais (38:10). Os capítulos 37 e 38 tiveram três ou mais falhas do mesmo tipo e foram relidos inteiros; a releitura do 37 achou mais uma (37:17, ወበሰዓተ), a do 38 nenhuma. Mantidos como recebidos, com nota: 37:12 እኀሁ (texto principal; o aparato tem እኁሁ), 37:15 እስመ (o impresso tem እሰመ, provável erro tipográfico), 40:9 ግብድ. Os colchetes de 41:12 são do editor. Detalhes na [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-37-41-conferencia.md).
- Leslau: 168 registros de consulta com imagem aberta, nos arquivos jubileus-37-consultas.json a jubileus-41-consultas.json. Sem forma registrada no Leslau: ከያደ (40:4) com sentido de oficial; o Leslau só tem a raiz de pisar, debulhar (p.301/PDF353). A forma do impresso e o lema do aparato foram revistos na ampliação (PDF231, linha 2 e aparato). Formas sem verbete próprio, com sentido pela raiz: ምስክ e ንድፍ (38:1), መርብዕት (38:4).
- Comparação com CSCO511: feita sobre o texto extraído do apoio, com um leitor auxiliar por capítulo. Os relatórios estão nas [notas do apoio](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-37-41-apoio-notas.md). Cada ponto levantado foi conferido no ge’ez de trabalho antes de mudar o português.
- Mudanças depois da comparação e das consultas: 36 versículos, listados com o primeiro rascunho ao lado na [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-37-41-traducao-conferencia.md). As principais: 37:15 dizendo, que estava no texto e virou [dizer], e o [e] tirado; 37:6 ousados na batalha (dalaga, não dalawa); 37:20 se [as] amaciar, com as cerdas por objeto, e cabra-montês, não cervo; 37:9-10 dez centenas, literal; 38:2 abateu-o (o Leslau não dá derrubar); 38:14 não deixaram o jugo; 39:2 linhagem, não gerações; 39:7 esta fala; 40:1 encantadores; 40:4 debulhadores[?], armazenem e para a cidade na cidade; 40:7 proclamou, selo e fê-lo governar; 41:4 mulher de levirato; 41:22 abundância, distinta de fartura; 41:23 achou-o vergonhoso.
- Nomes: 43 propostas novas pela regra única, entre elas Moab, Aduram e Aduran, Korews e Korewon, Ketewon, os reis e as cidades de Edom (38:15-23), Fatifaran, Gebtsawi, Ebrawi, Sefantifans, Iliyopalis, Er, Temar, Selom, Bedsuel, Temnata, Adolamawi e Fares. Três grafias do primeiro rascunho foram acertadas pela regra única: Koreus para Korews e Koreon para Korewon (como Qenews, 14:18) e Metebedzaab para Metabedzaab (ተ de primeira ordem). Grafias duplas do impresso ficam: Beelunan e Baelunan, Fatifaran e Futifaran, Bedsuel e Betasuel. Awnan de 41:4 (Onã) tem a grafia do aliado de Abram (13:29).
- Resultado: capítulo 37 com 25 versículos e dois [?] em dois; 38 com 24 e um; 39 com 18 e três em três; 40 com 13 e dois em dois; 41 com 28 e um. Lote: 9 [?] em 9 versículos, contra 45 no primeiro português. Livro: 1125 versículos e prólogo, 1126 notas, 204 [?] em 175 versículos.
- Verificação: gerador com 41 capítulos; todo texto e nota no Markdown e no HTML; contagem de palavras do ge’ez conferida; toda diferença do lote entre a transcrição recebida e a de trabalho registrada; sem travessão e sem nome antigo. O verificador continua acusando no capítulo 5 o trecho de retificação antiga ወሀሎ ፡ ማያት, que o arquivo deste lote não toca. As palavras ge’ez citadas nas notas foram conferidas por script: duas notas corrigidas (39:16 ወሐለሙ ፡ ክልኤሆሙ ፡ ሕልመ; 40:11 ቆመ ፡ ዮሴፍ ፡ ኀበ ፡ ፈርዖን); as demais que não estão no texto são lemas de dicionário ou formas da transcrição recebida. Captura visual do HTML não feita.
- Leitura fluida (F45): 37 entradas novas na tabela de nomes, com o gerador novo (ferramentas/leitura-fluida/). Duas regras por capítulo: Enok é Hanoque só em 38 e Awnan é Onã só em 41. Leitores e estante gerados de novo. Ficam transliterados os nomes sem forma corrente segura: Aduram, Aduran, Ketewon, Bedsuel, Il e Abirer.
- Arquivos: em 01-fontes, os ge’ez recebidos de 37-41 e origem-37-41.json; em _trabalho, original, original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo, as duas conferências e as notas do apoio; jubileus-37.md a jubileus-41.md, jubileus-leitura.html, jubileus-leitura-fluida.html e estante.html; tabela de nomes da leitura fluida; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L078 a L080; CATALOGO.md; DECISOES.md, F46.
- Pendências: 204 dúvidas abertas no livro; nomes e texto sem aprovação; critério para Tosaka; próximo lote, 42-46, depende de Walber; balanço do livro só no fim.

## 09/12/2026: tradução de Jubileus 42-46

- Pedido de Walber: "Sim, 42 a 46", registrado na F47. Lote de cinco capítulos, 115 versículos. Depois deste lote faltam os capítulos 47 a 50, quatro capítulos.
- Ordem: transcrição de HaCohen dos capítulos 42 a 46 obtida e guardada em 01-fontes com origem-42-46.json; conferência integral contra CSCO510 p.220-239/PDF237-256 antes de traduzir (F37); análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; comparação com CSCO511 p.276-305/PDF313-342; notas, glossário e pendências.
- Transcrição: 19 falhas em 18 trechos de 17 versículos, 4 no capítulo 42, 4 no 43, 8 no 44, 1 no 45 e 1 no 46. Três palavras puladas (duas em 42:25, uma em 43:6), sete de pontuação, as demais letras trocadas ou omitidas. O capítulo 44 teve três letras trocadas e foi relido inteiro; a releitura achou mais uma (44:30 ወጋሃኒ). Mantidos como recebidos, com nota: 44:34 ኣውናን e 46:10 አብራም, este revisto na ampliação (PDF256, linha 2), onde se espera Amram. Os colchetes de 44:20 e 44:21 são do editor. Detalhes na [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-42-46-conferencia.md).
- Leslau: 101 registros de consulta com imagem aberta, nos arquivos jubileus-42-consultas.json a jubileus-46-consultas.json. Sem verbete: አኪታ, serva (44:19 e 44:27). O impresso foi reaberto na ampliação (PDF248) e confirma ለአኪታ; o aparato registra ልእክት nos manuscritos 12 20 21 35. Fica serva[?], com nota.
- Comparação com CSCO511: um leitor auxiliar por capítulo, sobre o texto extraído e as imagens das páginas, porque as formas etiópicas das notas saem corrompidas no texto. Os relatórios estão nas [notas do apoio](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-42-46-apoio-notas.md). Cada ponto levantado foi conferido no ge’ez de trabalho antes de mudar o português.
- Mudanças depois da comparação e das consultas: 34 versículos, listados com o primeiro rascunho ao lado na [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-42-46-traducao-conferencia.md). As principais: 42:11 me, dativo que o primeiro português deixou cair; 43:2 contende com eles[?], porque tagāʾaza é recíproco; 43:11 fale eu, o teu servo, primeira pessoa; 43:12 o segundo quando, que tinha caído, e abateremos; 43:18 mandou-me primeiro e muito povo, singular coletivo; 44:33 todos eles setenta; e cinco[?] os que morreram, porque as contas do capítulo dão setenta e os cinco mortos estão no texto; 45:6 a relativa que governassem, sem o verbo acrescentado; 45:7 os bens deles e pães; 45:8 sofreu por causa da fome; 45:12 a quarta parte[?], ordinal do ge’ez, onde o primeiro português pôs o sentido emendado.
- Nomes: 55 propostas novas pela regra única, quase todas da lista dos que desceram ao Gebts (44:12-34), além de Gesem, Ramesino, Makamaron, Pito e Ramse. Mesma grafia para pessoas diferentes: Bala (a serva e o filho de Benyam), Sara (15:15 e a filha de Aser), Enok (o filho de Robel), Saar (filhos de Semon e de Zablon).
- Resultado: capítulo 42 com 25 versículos e três [?] em dois; 43 com 24 e um; 44 com 34 e sete em seis; 45 com 16 e dois em dois; 46 com 16 e seis em cinco. Lote: 19 [?] em 16 versículos, contra 37 no primeiro português. Livro: 1240 versículos e prólogo, 1241 notas, 223 [?] em 191 versículos.
- Verificação: gerador com 46 capítulos; todo texto e nota no Markdown e no HTML; contagem de palavras do ge’ez conferida; toda diferença entre a transcrição recebida e a de trabalho registrada; sem travessão e sem nome antigo. As palavras ge’ez citadas nas notas foram conferidas por script: corrigidas antes da geração as citações de 43:11, 43:17, 43:20-22, 45:1, 45:5-7, 45:11, 45:13 e 45:16, e tiradas cinco menções de divisor de 44 que não correspondiam a retificação; as demais que não estão no texto são lemas de dicionário ou formas da transcrição recebida. Captura visual do HTML não feita.
- Leitura fluida (F45): 52 entradas novas na tabela de nomes e duas exceções: Abram fica Abram em 46 e Ermon fica Ermon em 46, porque ali o texto não fala de Abrão nem do monte Hermom. Para distinguir Bala (Belá ou Bila) e Saar (Zoar ou Serede) no capítulo 44, o gerador passou a aceitar exceção que começa por vírgula; antes ele só reconhecia texto depois de espaço. Leitores e estante gerados de novo.
- Arquivos: em 01-fontes, os ge’ez recebidos de 42-46 e origem-42-46.json; em _trabalho, original, original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo, as duas conferências e as notas do apoio; jubileus-42.md a jubileus-46.md, jubileus-leitura.html, jubileus-leitura-fluida.html e estante.html; tabela de nomes e gerar.py da leitura fluida; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L081 a L083; CATALOGO.md; DECISOES.md, F47.
- Pendências: 223 dúvidas abertas no livro; nomes e texto sem aprovação; critério para Tosaka; próximo lote, 47-50, depende de Walber; balanço do livro só no fim.

## 09/12/2026: tradução de Jubileus 47-50 e balanço do livro

- Pedido de Walber: "Sim, 47 a 50", registrado na F48. Último lote do livro, quatro capítulos, 67 versículos.
- Ordem: transcrição de HaCohen dos capítulos 47 a 50 obtida e guardada em 01-fontes com origem-47-50.json; conferência integral contra CSCO510 p.239-255/PDF256-272 antes de traduzir (F37); análise de cada versículo; primeiro português escrito do ge’ez antes de abrir o apoio, preservado nos arquivos de primeiro rascunho; consultas ao Leslau com imagem aberta; comparação com CSCO511 p.305-327/PDF342-364; notas, glossário e pendências.
- Transcrição: 18 falhas em 16 versículos, 5 no capítulo 47, 4 no 48, 4 no 49 e 5 no 50. Uma palavra pulada (50:9 በዕለተ), sete de pontuação ou colchete, as demais letras trocadas, fora de ordem ou omitidas. Em 48:17 a troca mudava o sentido: corações, não vestes. Nenhum capítulo teve três falhas do mesmo tipo. O fecho do livro, depois de 50:13, está no impresso sem número e falta nos manuscritos 20 25 63. Detalhes na [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-47-50-conferencia.md).
- Leslau: 126 registros de consulta com imagem aberta, nos arquivos jubileus-47-consultas.json a jubileus-50-consultas.json. Sem verbete: ለማኅፀት, ferir (49:15), procurado nas raízes ḫḍ e mḫ; fica [?], com a explicação do CSCO511. O verbete de ázimos (nāʾt p.382/PDF434) foi aberto depois da comparação, porque o termo ia ao glossário sem consulta registrada.
- Comparação com CSCO511: um leitor auxiliar por capítulo; relatórios nas [notas do apoio](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-47-50-apoio-notas.md). Cada ponto conferido no ge’ez de trabalho antes de mudar o português.
- Mudanças depois da comparação e das consultas: 36 versículos, listados com o primeiro rascunho ao lado na [conferência da tradução](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-47-50-traducao-conferencia.md). As principais: 48:2 no abeto[?] do abrigo, porque አላቴ é o grego ἐλάτη e não uma preposição; 48:7 cruéis, que o verbete sustenta, em lugar de duros; 48:14 reestruturado em três frases; 48:18 cobre, não bronze; 49:3 isto [é] o que Egziabher lhes deu, sem o sinal que só os manuscritos tardios têm; 49:10, 49:18 e 50:13 a perífrase de continuidade (sejam os que vêm, estejam vindo, estejam guardando), que a análise tinha e o primeiro português deixou cair; 49:12 e além, palavra que tinha ficado sem tradução; 49:18 hostes, não tribos; 50:3 [que] conheçam, subjuntivo; 50:4 até que [ele os] faça atravessar para além, causativo singular do texto de trabalho, contra a leitura dos tradutores anteriores; 50:8 palavra de trabalho e venda e comércio, porque o verbete não dá comprar; 50:11 continuamente, advérbio; 50:12 seja fera e ave, seja peixe.
- Nomes: nove propostas novas: Marya, Tarmut, Ebrawiyat, Iyokbet, Ebran, Gebtsawiyan, Fasika, Paska e Elim. Sina em 50:1 nomeia o deserto e o monte, como todos os manuscritos; o português não emenda para Sin.
- Resultado: capítulo 47 com 12 versículos e nenhum [?]; 48 com 19 e nove em seis; 49 com 23 e nove em oito; 50 com 13 e três em três. Lote: 21 [?] em 17 versículos, contra 35 no primeiro português. Livro inteiro: prólogo e 50 capítulos, 1307 versículos, 1308 notas, 244 [?] em 208 unidades.
- Verificação: gerador com 50 capítulos; todo texto e nota no Markdown e no HTML; contagem de palavras do ge’ez conferida; toda diferença entre a transcrição recebida e a de trabalho registrada, salvo o aviso antigo do capítulo 5, que tem registro de retificação e que o verificador não reconhece; sem travessão e sem nome antigo. As palavras ge’ez citadas nas notas foram conferidas por script: corrigidas antes da geração as citações de 47:1, 50:11 e 50:12; as demais que não estão no texto são lemas de dicionário, formas da transcrição recebida ou o fecho. Duas vezes neste lote um comando ficou parado por erro meu de invocação do Python; os dois foram interrompidos sem efeito nos arquivos. Captura visual do HTML não feita.
- Leitura fluida (F45): nove entradas novas na tabela de nomes (Miriã, Termute, hebreias, Joquebede, Anrão, egípcios, Páscoa duas vezes, Elim). Leitores e estante gerados de novo.
- Balanço do livro escrito em [balanco.md](05-traducao/jubileus/01-edicao-comparada/balanco.md), pela relação de LICOES.md. Estado: rascunho integral, sem aprovação de Walber.
- Arquivos: em 01-fontes, os ge’ez recebidos de 47-50 e origem-47-50.json; em _trabalho, original, original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo, as duas conferências e as notas do apoio; jubileus-47.md a jubileus-50.md, jubileus-leitura.html, jubileus-leitura-fluida.html e estante.html; tabela de nomes da leitura fluida; balanco.md; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; LICOES.md, L084 a L086 e Materiais concluídos; CATALOGO.md; FILA.md; DECISOES.md, F48.
- Pendências: 244 dúvidas abertas no livro; nomes e texto sem aprovação; critério para Tosaka; revisão filológica no projeto de revisão (F28).

## 09/12/2026: documentação depois do encerramento de Jubileus e abertura da revisão

- Pedido de Walber, depois do lote 47-50: "abra uma nova sessao para revisar jubileus". Foi aberta outra sessão de trabalho, na mesma pasta, com as regras do AGENTS.md, as restrições técnicas e a instrução de perguntar a ele o escopo da revisão antes de começar. O escopo e a ordem que ele escolheu estão registrados por essa sessão na F49.
- Pedido seguinte de Walber: "documente tudo que foi realizado ate aqui". Conferido o que estava registrado: os lotes de Jubileus até 47-50 têm entrada neste diário, resumo no PROGRESSO.md, lições L042 a L086, decisões F33 a F48, glossário, revisão pendente, conferências, balanço do livro e commit de cada lote. A evidência que faltava no projeto eram os 33 relatórios das consultas ao Leslau dos lotes 12-16 a 47-50, que estavam só na pasta temporária da sessão, e duas lições (L082 e L086) apontavam para ela. Foram copiados para [05-traducao/jubileus/01-edicao-comparada/_trabalho/leslau-relatorios/](05-traducao/jubileus/01-edicao-comparada/_trabalho/leslau-relatorios/LEIAME.md), com um LEIAME, e as duas referências e o balanço passaram a apontar para lá.
- Limites: os recortes de imagem dos verbetes e os scripts de trabalho de cada lote continuam fora do projeto; o que eles produziram está nos arquivos de dados, consultas, conferências e notas. Os lotes 1 a 11 não têm relatório do Leslau nesse formato.
- Arquivos: 05-traducao/jubileus/01-edicao-comparada/_trabalho/leslau-relatorios/ (novos); LICOES.md; 05-traducao/jubileus/01-edicao-comparada/balanco.md; DIARIO.md. DECISOES.md não foi tocado aqui, porque a sessão de revisão está gravando nele.

## 09/12/2026: revisão de Jubileus (F49), frente B, coerência dos termos

- Escopo, ordem e paradas decididos por Walber e registrados na F49: A+B+C+D; primeiro a varredura dos termos nos 50 capítulos, depois os lotes de releitura e dúvidas; parada só depois do lote 1-5.
- Plano da revisão montado e publicado: [PLANO-REVISAO-JUBILEUS.md](PLANO-REVISAO-JUBILEUS.md) e plano/revisao-jubileus/.
- Varredura: forma ge’ez contra palavra portuguesa (ruidosa, só calibração); depois por raiz consonantal, com 173 raízes de duas famílias fortes e 115 pares de palavras que nunca coincidem no mesmo versículo. Lidos os 115 pares; 19 raízes conferidas versículo a versículo.
- Verbetes do Leslau abertos em imagem: p.40/PDF92, p.61/PDF113, p.163/PDF215, p.238/PDF290, p.253/PDF305, p.258/PDF310, p.325/PDF377, p.469/PDF521, p.535/PDF587, p.585/PDF637, p.638/PDF690.
- Aplicadas 112 trocas em 75 versículos, no português, nas notas e nas pendências (lista em _trabalho/revisao/termos-aplicados.json): ፈነወ enviar e despedir; ሐነጸ construir; አሕዛብ nações; ሠረወ extirpar; ረከበ achar; ተምዐ irar-se e ተቈጥዐ encolerizar-se; ዓለማት eras; አርዌ animal selvagem; ጠብሐ abater; ቀጽዐ prostrar; ዘመድ família e ትዝምድ linhagem; አማልክት deuses. Variações mantidas por sentido e registradas: ኀደገ, ዘመድ, ቀረበ, ኰነነ; abater também para ገደለ (38:2) e ሐረደ (50:12).
- GLOSSARIO.md: seção nova da revisão e três entradas antigas corrigidas (ተምዐ, ትዝምድ em 25:5, ቀጽዐ).
- Gerados de novo jubileus-02.md a jubileus-50.md, o HTML de estudo, a leitura fluida e a estante; jubileus-01.md corrigido à mão em 1:27. Contagens iguais às anteriores: 1307 versículos, 1308 notas, 244 [?].
- Conferência (verificar.py): português e nota de cada registro presentes no Markdown e no HTML, nenhum travessão longo, trocas presentes na leitura fluida: 1308 registros, 0 falhas.
- Relatório: [_trabalho/revisao/revisao-b-termos.md](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/revisao-b-termos.md). Lição L087.
- Limites: a varredura não acha palavra pulada nem paráfrase; isso fica para a releitura dos lotes. ኀደገ será conferido ocorrência a ocorrência nos lotes. Não é validação filológica.
- Próximo: lote 1-5 (releitura com L083 a L085 e reabertura dos [?]) e parada para Walber.

## 09/12/2026: revisão de Jubileus (F49), lote 1-5, releitura e dúvidas

- Cinco leitores independentes, um por capítulo (prólogo com o 1), releram 163 unidades contra o ge’ez com L083 a L085 e reabriram os [?] com a imagem do CSCO510 (texto e aparato), o CSCO511 e o Leslau, pelo roteiro comum. Só escreveram propostas, com página e linha: 234.
- A sessão principal conferiu cada proposta contra o ge’ez: 204 trocas aplicadas (135 no português, 69 nas notas), 4 recusadas, 6 com ajuste. 90 dos 163 versículos tiveram o texto mudado, quase sempre por palavra pequena caída (ወ, -ሂ, -ኒ, -ሰ, ማእከለ, ውስተ). Correções de sentido: 1:8 um deus estrangeiro; 2:2 serve; 2:6 se retiraram; 2:25-27 tornar impuro e contaminar; 3:6 e 3:25 se levantou, com [?]; 4:23 partiu; 4:24 foi dado; 4:27 sua mulher; 5:23 o fechou por fora dele; e outras no relatório.
- Transcrição: três retificações novas no ge’ez de trabalho, conferidas pela sessão principal na imagem ampliada: 3:19 እምኔሁ (faltava), 3:23 ወተምዕዖ, 4:14 ወበፍጻሜ (CSCO510 p.19/PDF36 e p.23/PDF40). Nenhuma tinha sido achada em 08/12.
- Marcas [?]: no lote, 46 em 40 unidades para 43 em 39; no livro, 244 para 241. Retiradas 1:11, 1:15, 4:23 (foi retirado), 5:23 (dele); nova 3:25. REVISAO-PENDENTE.md e pendências atualizados.
- GLOSSARIO.md: seção do lote 1-5, com as formas fixadas e os pontos que aguardam Walber.
- Livro gerado de novo (jubileus-02 a 50, jubileus-01.md à mão, HTML de estudo, leitura fluida, estante); verificar.py: 1308 registros, 0 falhas.
- Pedido de Walber no meio do lote: acelerar e, se possível, usar o servidor Ubuntu com Ollama. Decisão F50. O servidor novamedia foi olhado só em leitura: sem Ollama instalado ou respondendo na porta 11434, sem GPU NVIDIA, 4 núcleos e 11 GB. Triagem por script criada (revisao/triagem.py): pegou 3 de 5 palavras caídas conhecidas em 42-45, mas sinalizou 65% das unidades de 1-5; serve só como ordem de leitura.
- Walber perguntou se a revisão vale a pena; o lote mediu mais de um erro de texto a cada dois versículos, o que justifica a releitura completa.
- Relatório: [lote-01-05/RELATORIO.md](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-01-05/RELATORIO.md). Lição L088.
- Próximo: parada para Walber (F49, pergunta 3); depois lotes 6-10 a 46-50.

## 09/12/2026: revisão de Jubileus (F49), lotes 6-10 e 11-15

- F51: Walber decidiu repor sempre o ወ, e, inclusive no início de frase; os lotes 6-50 seguem sem nova parada. Roteiro comum dos lotes: [ROTEIRO-LOTES.md](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/ROTEIRO-LOTES.md).
- Pela F50, dez leitores Sonnet (frente A, um por capítulo) e dois leitores Opus (frente C, as marcas [?] de cada lote) trabalharam em paralelo. Só escreveram propostas, com página e linha: 287 ao todo, mais 6 da sessão principal (11:15 e listas do capítulo 13).
- A sessão principal conferiu cada proposta contra o ge’ez da unidade, simulou a aplicação (simular.py, nenhum choque) e aplicou: 137 trocas em 6-10 e 94 em 11-15; recusadas só 2 (8:12, derramam). Critério novo: o ወ de apódose, depois de oração temporal ou de gerúndio, também ganha o seu e (6:1, 8:10, 15:22); fica a exceção do ወ jussivo traduzido por que (6:20, 6:32).
- Correções de sentido: 6:7 em vossas almas; 6:17 nova aliança; 8:11-12 possuir; 8:24 e 8:29 para si e para seus filhos; 9:9 a partir do ocidente; 10:3 me salvaste e também a meus filhos; 10:30 serás extirpado; 11:15 antes que fosse concebido o filho de sua filha; 11:23-24 viga do arado; 15:33 deixarão sobrar; e outras nos relatórios.
- Transcrição: 6:18, recebido አማስኑ, impresso አማሰኑ, conferido nos quatro passos da F37 (CSCO510 p.38/PDF55, linha 8; aparato; Leslau p.366/PDF418).
- Marcas [?]: 67 para 46 nos dois lotes; no livro, 241 para 220. Fecharam 21, quase todas porque o verbete do Leslau, antes dado como não localizado, foi aberto. REVISAO-PENDENTE.md, pendências e GLOSSARIO.md atualizados; no glossário, corrigida a citação de ኰነነ (12:29, não 12:20 nem 19:28).
- Livro gerado de novo; verificar.py: 1308 registros, 0 falhas.
- Relatórios: [lote 6-10](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-06-10/RELATORIO.md) e [lote 11-15](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-11-15/RELATORIO.md). Lição L089.
- Próximo: lotes 16-25, 26-35, 36-45 e 46-50, do mesmo modo.

## 09/12/2026: revisão de Jubileus (F49), lotes 16-20 e 21-25; método F52

- F52: Walber aprovou as três medidas contra os erros medidos nos lotes 1-15 (lista de conferência no passo 5, procura da raiz antes do [?], leitor independente por lote). O AGENTS.md ganhou os passos 5 a 9 do Método. A pedido dele, prompts para revisar no Codex o Gênesis Apócrifo e depois a Regra da Comunidade: 05-traducao/mar-morto/PROMPT-CODEX-REVISAO.md.
- Dez leitores Sonnet (frente A) e dois Opus (frente C), em paralelo. Propostas: 79 em 16-20 e 103 em 21-25, mais 1 da sessão principal (título da nota de 24:29). Aplicadas: 76 e 74; recusadas 2 (21:22, literal já na nota; 23:32, -ኒ depois de pronome, ponto para Walber).
- Conferência nova: contar_e.py conta, por versículo, os ወ conjunção e os e do português. Serviu para checar o leitor do capítulo 22, que achou só um e caído: a contagem confirmou que não havia outro. Depois das trocas, os 20 versículos apontados nos dois lotes eram falso alarme (números, ወ da raiz, ወስተ).
- Correções de sentido: 16:24 igualmente igualado; 19:18 povo protetor[?]; 19:20 o amado[?]; 20:4, 24:31 e 24:33 extirpar (ሠረወ escrito com ሤ tinha escapado da frente B); 22:22 se levantaram[?] (era foram tirados; o impresso tem ተንሥኡ); 23:13 ferida (era ódio[?], outra raiz); 24:13 e a tudo o que [é] dele (era ou); 24:23 o anterior; 25:10 confia que farei.
- Transcrição: 24:33, recebido ወተቈርዐ, impresso ወተቈርፀ. A nota antiga dizia que o impresso reaberto tinha ዐ; a sessão principal reabriu a imagem (CSCO510 p.138/PDF155, linha 5), viu o traço interno de ፀ, conferiu o lema do aparato e o Leslau p.444/PDF496, e retificou. 16:28, 16:30 e 17:1 são erros tipográficos do impresso: a letra fica, a nota dá a leitura.
- Marcas [?]: 46 para 35 nos dois lotes, com uma nova em 22:22; no livro, 220 para 209. REVISAO-PENDENTE.md, pendências e GLOSSARIO.md atualizados (gloss_16_25.py, rp_16_25.py).
- Livro e leitor gerados de novo; verificar.py: 1308 registros, 0 falhas.
- Relatórios: [lote 16-20](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-16-20/RELATORIO.md) e [lote 21-25](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-21-25/RELATORIO.md). Lição L090.
- Próximo: lotes 26-35, 36-45 e 46-50.

## 09/12/2026: revisão independente de 1QapGen, primeiro lote I-II

- Pedido recebido no anexo de Walber: revisar o rascunho completo, começando por I-II e parando para avaliação. Escopo registrado na F53; não foi retomada a tradução de Jubileus nesta tarefa.
- Leituras preparatórias: AGENTS, catálogo, decisões pertinentes, glossário aramaico e seções do livro, progresso, diário recente, lições, pendências, preparação, balanço e relatórios-modelo da revisão de Jubileus. Os dados das duas colunas e seus arquivos de trabalho foram lidos antes das trocas.
- Frente A: duas passagens pelas imagens aramaicas da Study Edition p.28,30/PDF53,55; 39 registros, 36 com palavras e três sem palavra traduzível, preservando os intervalos. Conferidas 40 conjunções, preposições e repetições, sufixos, formas verbais, suplementos e restaurações. Identificadas análises antigas que contradiziam correções já feitas; sincronizados dezoito campos. Não se corrigiu de novo a transcrição nem se alterou uma fonte recebida.
- Frente C: dezoito marcas antigas reabertas com as imagens e os verbetes registrados em auditoria-duvidas.json. Fecharam I,1, planta, e a dúvida lexical de vontade em II,23; novas marcas em II,20 e II,22. Corrigida a referência de ענתא para Jastrow II p.1097/PDF414, depois de conferir a antiga p.1067/PDF384. As dúvidas contextuais permaneceram; as imagens dos verbetes e seus limites estão relacionados nos arquivos de consultas e no relatório.
- Frente B: busca de dezoito famílias consonantais em todas as colunas, com exame dos falsos candidatos. Planta e alterar uniformizados dentro do lote; a mesma limitação de רטת foi marcada em רט. Achados das demais colunas ficaram para seus lotes. Nomes não decididos.
- Propostas: 49, escritas antes da aplicação. A mesma sessão fez a segunda conferência como pede o anexo; nenhum segundo agente foi usado. Aceitas 45, recusadas quatro. Sete trocas no português, vinte nas notas e dezoito nas análises. Hipóteses de baixa confiança ficaram registradas sem aplicação. O script recusou uma troca inexistente antes de gravar e conferiu todos os trechos exatos dos dois arquivos antes de escrever.
- Apoio posterior: somente I-II em p.29,31/PDF54,56; divergências permaneceram nas notas, sem importação automática de interpretação inglesa.
- Entregas: Markdown I-II e seus arquivos de trabalho, propostas, decisões da segunda conferência, aplicação, auditorias, coerência, pendências e relatório. HTML de estudo e leitura fluida gerados de novo; estante regenerada; tabela de nomes conferida e conservada. Os arquivos das outras colunas permaneceram iguais ao histórico.
- Conferência das entregas: 350 registros, 207 notas e 128 marcas em 103 registros no livro com apêndice; zero falhas no script. As três fontes conservaram os hashes do recebimento. Não houve inspeção visual do HTML nem teste de celular, e a conferência estrutural não é validação filológica.
- Documentação: GLOSSARIO, REVISAO-PENDENTE, PROGRESSO, DECISOES e este diário atualizados; lição L091. [Relatório](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-I-II/RELATORIO.md). Pendente: mostrar o lote a Walber e aguardar seu aval antes de V-VII. O balanço do livro de 07/12 é histórico; a revisão integral ainda não terminou.

## 09/12/2026: revisão F49 de Jubileus, lotes 26-30 e 31-35

- Fonte: CSCO510, p.143-196 (PDF160-213), com o aparato; CSCO511 e Leslau nas páginas citadas nos relatórios.
- Método: F50 e F52. Dez leitores Sonnet fizeram a frente A, um por capítulo, e dois leitores Opus a frente C, um por lote. A sessão principal julgou cada proposta contra o ge’ez.
- Leslau aberto pela sessão em imagem: bāḥəttu, p.92/PDF144, para ባሕቱ em 27:6 e 27:26. ባሕቱ não tinha forma fixa no glossário.
- Lote 26-30: 84 trocas, 46 de 138 versículos com o texto mudado, marcas [?] de 18 para 10.
- Lote 31-35: 54 trocas, 31 de 137 versículos com o texto mudado, marcas [?] de 15 para 11; uma recusa (35:26, o ወ depois de negação fica "nem").
- No livro, as marcas [?] passam de 209 para 197.
- A conferência `contar_e.py` depois da aplicação achou dois "e" que os leitores deixaram passar: 30:22 (ወእመሰ, "E se, porém") e 33:16 (lista ሥርዓት ፡ ወኵነኔ ፡ ወሕግ). Foram corrigidos por propostas da sessão. Os outros 37 avisos eram falso alarme.
- Cinco títulos de nota repetiam a palavra trocada: 26:8, 27:6, 30:13, 32:6 e 32:12. Foram acertados (L092).
- Achado de transcrição sem troca: 26:22, ወዐዛ no texto e መዐዛ no lema (F37, forma recebida mantida).
- Glossário e REVISAO-PENDENTE acertados por gloss_26_35.py e rp_26_35.py. Livro e leitor gerados de novo; verificar.py: 1308 registros, 0 falhas.
- Relatórios: [lote 26-30](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-26-30/RELATORIO.md) e [lote 31-35](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-31-35/RELATORIO.md). Lição L092.
- Próximo: lotes 36-40, 41-45 e 46-50.

## 09/12/2026: revisão de 1QapGen, lote V-VI-VII

- Continuidade autorizada pela resposta A, F54. Leitura dos registros atuais e das lições antes do lote.
- Releitura integral de 61 registros, 35 notas e 51 conjunções contra as imagens indicadas em auditoria-linhas.json. As preposições, sufixos, formas verbais e suplementos foram confrontados; análises históricas preservadas com seção corrente.
- 55 propostas escritas antes das trocas; segunda conferência na mesma sessão independente, sem outro agente. Aplicadas 52, recusadas 3. Correspondências únicas de todos os campos conferidas antes da escrita; ensaio com última troca inválida recusado.
- - V,8: fiel/confiável fechou com o próprio מהימן em Jastrow I p.347/PDF363, além da família de p.77-78/PDF93-94. V,13: fogo fechou com נור/נורא em II p.890/PDF207. VI,7: filha dele fechou com ברת/ברתא, I p.198/PDF214; a identidade do pai não foi recuperada.
  - V,21: neste mistério repõe ב; VI,6: fortaleci-me em repõe ב antes da lacuna; VII,2: e as estrelas repõe ו. VI,2: [na] torna visível a preposição suprida na hipótese adverbial, sem eliminar a alternativa transitiva ainda discutida.
  - VI,11: fui mostrado passou a foi-me mostrado, distinguindo receber uma demonstração de ser exibido; dois predicados preservados, com [?] abrangendo a análise de voz do par. A forma rara não foi declarada resolvida pelos verbetes de חוי, I p.432/PDF448, e ידע, I p.565/PDF581.
  - VI,4: nova marca em visão [?], porque I p.443/PDF459 não documenta diretamente חזין; manto tem verbete em II p.815/PDF132, mas a ligação do trecho continua marcada.
  - VI,19: incluídas nos dados e no original.txt de trabalho as palavras elevadas עד די e a qof isolada, já descritas na nota antiga e visíveis em p.32/PDF57. Até que já estava no português. Os quatro passos F37 estão em retificacoes.json; o PDF recebido não mudou. שפי admite também verter lentamente, além de ficar tranquilo, e קוה admite esperar/reunir, II p.1615,1326/PDF932,643: as alternativas contextuais continuam abertas.
  - VII,5: a referência de retribuir foi ampliada até II p.1586/PDF903, onde está a acepção aramaica de compensar/pagar. VII,7: a análise antiga ouvir foi substituída pela análise de ואציחת com chet, já correta nos dados e no português; II p.1266/PDF583. Isso não é nova troca de transcrição.
  - אוחת, VI,3, e a regência de לאנפוהי נסבא בי, V,12, não fecharam. As tentativas novas de sentido ficaram recusadas, com a proposta antiga ainda [?]. A sequência inicial …דא de VII,2 não foi convertida em demonstrativo seguro.
- Marcas: 21 em 20 registros para 19 em 17. As fechadas preservam original e proposta anterior em fechadas.json; novas e mantidas conservam motivos e páginas. Nomes não decididos.
- Apoio inglês lido depois da releitura aramaica, apenas nos segmentos do lote, sem copiar notas ou adotar seus sentidos automaticamente.
- Markdown, análises, consultas, conferências, pendências, HTML de estudo e leitor atualizados; estante regenerada; tabela de nomes conferida, sem forma nova a alterar. Verificação: 350 registros, 207 notas, 126 marcadores em 100 registros, zero falhas estruturais. Os dados das colunas fora do lote permaneceram iguais ao início.
- Documentação atualizada; L093. [Relatório](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-V-VI-VII/RELATORIO.md). Próximo: X-XIV, sem nova parada de avanço pela F54. Revisão integral e aprovação filológica ainda pendentes; HTML sem inspeção visual nesta revisão.

## 09/12/2026: revisão F49 de Jubileus, lote 36-40

- Fonte: CSCO510, p.196-216 (PDF213-233), com o aparato; CSCO511 e Leslau nas páginas citadas no relatório.
- Método: F50 e F52. Cinco leitores Sonnet fizeram a frente A, um por capítulo, e um leitor Opus a frente C. A sessão principal julgou cada proposta contra o ge’ez.
- 62 trocas (30 no português, 24 nas notas, 8 em títulos), 25 de 104 versículos com o texto mudado; 3 recusas: dois numerais compostos (39:2, 40:12), que ficam para Walber, e o ለ genitivo de 40:9.
- Marcas [?]: de 11 para 10 no lote (37:18 fechou: ao amanhecer, como 32:6); no livro, de 197 para 196.
- Termos que ainda escapavam: ሠረወ com ሤ em 36:9; ተምዐ irritar-se em 37:1; ኀደገ deixar em 37:2 e 38:8; መበለ governar em 40:7-8 (o glossário de tradução dizia governar e foi corrigido); ውስተ sobre ou pelos em 38:4, 40:3, 40:6 e 40:8.
- `contar_e.py` depois da aplicação: 11 avisos, todos falso alarme. Seis títulos de nota e uma nota repetiam a palavra trocada; acertados pela sessão (L092).
- Glossário e REVISAO-PENDENTE acertados por gloss_36_40.py e rp_36_40.py. Livro e leitor gerados de novo; verificar.py: 1308 registros, 0 falhas.
- Relatório: [lote 36-40](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-36-40/RELATORIO.md). Sem lição nova.
- Próximo: lotes 41-45 e 46-50, cada um numa sessão nova.

## 09/12/2026: revisão de 1QapGen, lote X-XI-XII-XIII-XIV

- Continuidade autorizada pela resposta A, F54. Leitura dos registros atuais e das lições antes do lote.
- Releitura integral de 65 registros, 46 notas e 105 conjunções contra as imagens indicadas em auditoria-linhas.json. As preposições, sufixos, formas verbais e suplementos foram confrontados; análises históricas preservadas com seção corrente.
- 75 propostas escritas antes das trocas; segunda conferência na mesma sessão independente, sem outro agente. Aplicadas 73, recusadas 2. Correspondências únicas de todos os campos conferidas antes da escrita; ensaio com última troca inválida recusado.
- - Repostos os e de XI,12, XI,16, cinco nomes de XII,12 e XIII,17; preposições de X,14-15, XI,16 e XIV,11 e o pronome lhe de XII,10. Nenhuma forma onomástica alterada.
  - XII,9: era saiu dos colchetes porque הואת está escrito. A proposta de nascimento passivo conserva a lacuna e [?]; XII,15 explicita possível objeto bebê-lo [?], com alternativa de infinitivo ampliado.
  - XIV,11 e 17: fechadas apenas as dúvidas lexicais madeira e à esquerda, Jastrow I p.99/PDF115 e II p.1591/PDF908. Não se recuperam nexos ou orientação geográfica perdidos.
  - X,12: desceu [?] fica mais próximo de נחת que pousou; XIV,13 usa planta como I,1/II,15. XIV,16 restitui o singular entrou [?], sem fazer dos dois filhos um sujeito plural demonstrado.
  - X,1 ganhou marca para filhos de/meus filhos. XIII,13 conserva duas partículas ארו הא como eis, eis [?], admitindo também eis esta. Não se apagou uma palavra para alisar a frase.
  - נשיפא/פילא, כומרא, מתבונך, משגית e as construções da visão permanecem duvidosas; as buscas exatas e por bases, imagens e limites estão nas notas. Nenhuma transcrição foi retificada.
  - Análises defasadas foram sincronizadas. Recusadas a conversão obrigatória de aspecto em XIV,10 e a leitura única esta de XIII,13. Apoio p.33,35,37/PDF58,60,62 confrontado depois do aramaico, sem harmonizar a genealogia.
- Marcas: 30 em 23 registros para 31 em 23. As fechadas preservam original e proposta anterior em fechadas.json; novas e mantidas conservam motivos e páginas. Nomes não decididos.
- Apoio inglês lido depois da releitura aramaica, apenas nos segmentos do lote, sem copiar notas ou adotar seus sentidos automaticamente.
- Markdown, análises, consultas, conferências, pendências, HTML de estudo e leitor atualizados; estante regenerada; tabela de nomes conferida, sem forma nova a alterar. Verificação: 350 registros, 207 notas, 127 marcadores em 100 registros, zero falhas estruturais. Os dados das colunas fora do lote permaneceram iguais ao início.
- Documentação atualizada; sem nova lição geral neste lote. [Relatório](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-X-XI-XII-XIII-XIV/RELATORIO.md). Próximo: XV-XVII, sem nova parada de avanço pela F54. Revisão integral e aprovação filológica ainda pendentes; HTML sem inspeção visual nesta revisão.

## 09/12/2026: revisão de 1QapGen, lote XV-XVI-XVII

- Continuidade autorizada pela resposta A, F54. Leitura dos registros atuais e das lições antes do lote.
- Releitura integral de 37 registros, 25 notas e 30 conjunções contra as imagens indicadas em auditoria-linhas.json. As preposições, sufixos, formas verbais e suplementos foram confrontados; análises históricas preservadas com seção corrente.
- 30 propostas escritas antes das trocas; segunda conferência na mesma sessão independente, sem outro agente. Aplicadas 28, recusadas 2. Correspondências únicas de todos os campos conferidas antes da escrita; ensaio com última troca inválida recusado.
- - XVI,9: ao recebeu colchetes, porque a lamed é parte da raiz de língua; מן foi restituído em de entre eles, sem verbo de percurso inventado. Braço [de mar] e cabeceira da nascente continuam [?].
  - XVI,11: fechada a dúvida lexical de águas do grande mar, com מי construto documentado em Jastrow II p.775/PDF92; isso não identifica o mar nem resolve o mapa.
  - XVI,14 e XVII,8: preposição repetida para seus filhos e direção para sua cabeça restituídas. XVII,15 conserva os dois dativos de repartiu-lhe e deu a ele. XVII,17 conserva o relativo que [estão] junto a, sem alterar Lud.
  - Análises de להון em XV,9 e יתה em XV,13, já superadas nas notas, foram sincronizadas. Ilha singular de XVII,13 e דיליד de XVII,17 foram atualizados só na análise, sem retificar original.
  - Passarão, maioria, perversidade, seio, ilha/ilhas, braço e Tura mantêm as reservas documentadas. Reabertas as imagens e famílias do Jastrow indicadas nas notas; verbete semelhante ou falta de resultado OCR não valida a proposta.
  - Recusadas afastar-se-ão como sentido obrigatório de XV,9 e do touro como substituição obrigatória de Tura. Apoio PDF62,64 confrontado depois do aramaico; nenhuma colação de outro testemunho.
- Marcas: 15 em 9 registros para 14 em 8. As fechadas preservam original e proposta anterior em fechadas.json; novas e mantidas conservam motivos e páginas. Nomes não decididos.
- Apoio inglês lido depois da releitura aramaica, apenas nos segmentos do lote, sem copiar notas ou adotar seus sentidos automaticamente.
- Markdown, análises, consultas, conferências, pendências, HTML de estudo e leitor atualizados; estante regenerada; tabela de nomes conferida, sem forma nova a alterar. Verificação: 350 registros, 207 notas, 126 marcadores em 99 registros, zero falhas estruturais. Os dados das colunas fora do lote permaneceram iguais ao início.
- Documentação atualizada; sem nova lição geral neste lote. [Relatório](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-XV-XVI-XVII/RELATORIO.md). Próximo: XIX-XX, sem nova parada de avanço pela F54. Revisão integral e aprovação filológica ainda pendentes; HTML sem inspeção visual nesta revisão.

## 09/12/2026: revisão F49 de Jubileus, lote 41-45

- Fonte: CSCO510, p.216-236 (PDF233-253), com o aparato; CSCO511 e Leslau nas páginas citadas no relatório.
- Método: F50 e F52. Cinco leitores Sonnet fizeram a frente A, um por capítulo, e um leitor Opus a frente C. A sessão principal julgou cada proposta contra o ge’ez.
- 67 trocas (43 no português, 19 nas notas, 5 em títulos), 36 de 127 versículos com o texto mudado; 1 recusa: 43:1, ወደየ é o verbo pôr, com o ወ da raiz.
- Retificação F37: ዝየስ para ዝየሰ em 41:14 e 41:15 (CSCO510 p.218/PDF235, linhas 3 e 6, ampliação a 14x; lema "-ሰ] om. 38"; Leslau zəya p.646/PDF698). A partícula -ሰ, porém, estava escondida pela letra trocada.
- Marcas [?]: de 14 para 11 no lote (43:2 disputa, como 24:19; 44:19 e 44:27 criada, ለአኪት com o ለ da raiz, como 28:3); no livro, de 196 para 193.
- Termos que ainda escapavam: መበለ governar em 43:19 e 43:23; ተጋአዘ contender em 43:2; እምቅድመ diante em 42:17; -ሰ vertido por mas, com o "e" caído, em 42:4, 42:5, 43:15, 45:6 e 45:10.
- `contar_e.py` depois da aplicação: 17 avisos, todos falso alarme. Dois títulos de nota repetiam a palavra trocada; acertados pela sessão (L092).
- Glossário e REVISAO-PENDENTE acertados por gloss_41_45.py e rp_41_45.py. Livro e leitor gerados de novo; verificar.py: 1308 registros, 0 falhas.
- Relatório: [lote 41-45](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-41-45/RELATORIO.md). Sem lição nova.
- Próximo: lote 46-50, numa sessão nova.

## 09/12/2026: revisão de 1QapGen, lote XIX-XX

- Continuidade autorizada pela resposta A, F54. Leitura dos registros atuais e das lições antes do lote.
- Releitura integral de 57 registros, 30 notas e 158 conjunções contra as imagens indicadas em auditoria-linhas.json. As preposições, sufixos, formas verbais e suplementos foram confrontados; análises históricas preservadas com seção corrente.
- 56 propostas escritas antes das trocas; segunda conferência na mesma sessão independente, sem outro agente. Aplicadas 54, recusadas 2. Correspondências únicas de todos os campos conferidas antes da escrita; ensaio com última troca inválida recusado.
- - XIX,7: restituído em de ב[שם]. XIX,24-25 e XX,12: relações repetidas e conjunções preservadas; XVII não foi reaberto para alterar dados neste lote.
  - XIX,12,18,23,24 e XX,31: marcadas palavras dependentes de letras restauradas, incluindo passei, temo, muito, Mitsrayin e ouro. Toda a coluna XIX foi relida por esse padrão repetido. Nenhuma letra de fonte recebida foi retificada.
  - O numeral חדא foi restituído em XIX,15, mantendo a quebra palmeira / uma entre 14 e 15. XIX,23 conserva em si mesma; XX,20 explicita a retomada pronominal do espírito e XX,25 o objeto na, a Sarai.
  - XX,7: corrigida a segmentação ודלידיהא para e o que [é] de suas mãos. A nota anterior afirmava erroneamente que mãos não estava escrito. Jastrow I p.563-564/PDF579-580 foi aberto; retirado tudo, que não corresponde a כול nesta expressão, e fechada a marca sem acrescentar fazem.
  - XIX,8 recebeu marca para a pessoa de דבקתה; XX,9 recebeu marca para לעובע, não identificado pela família pesquisada. Passar a não alcançaste e interpretar ויתוך como desprender-se foram propostas recusadas por baixa confiança.
  - Análises e notas foram sincronizadas, inclusive clamou, benefício, silêncio e formas citadas de maneira diferente da transcrição. Os termos de doença e mão/mãos continuam marcados quando a consulta não fecha a forma ou o contexto.
  - Apoio PDF64,66,68 confrontado depois do aramaico. Há exposição incidental ao início de XXI no final de PDF68, também declarada no rascunho anterior; não se alegará leitura cega dessa coluna.
  - O quadro de conjunções registra todos os e conferidos, incluindo dois e já supridos em colchetes em XX,28-29, identificados expressamente como suplementos sem ו próprio. Eles não foram tratados como palavras conservadas no aramaico.
- Marcas: 17 em 14 registros para 18 em 14. As fechadas preservam original e proposta anterior em fechadas.json; novas e mantidas conservam motivos e páginas. Nomes não decididos.
- Apoio inglês lido depois da releitura aramaica, apenas nos segmentos do lote, sem copiar notas ou adotar seus sentidos automaticamente.
- Markdown, análises, consultas, conferências, pendências, HTML de estudo e leitor atualizados; estante regenerada; tabela de nomes conferida, sem forma nova a alterar. Verificação: 350 registros, 207 notas, 127 marcadores em 99 registros, zero falhas estruturais. Os dados das colunas fora do lote permaneceram iguais ao início.
- Documentação atualizada; L094. [Relatório](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-XIX-XX/RELATORIO.md). Próximo: XXI-XXII; correção complementar de X,16 registrada para depois dos lotes principais, sem nova parada de avanço pela F54. Revisão integral e aprovação filológica ainda pendentes; HTML sem inspeção visual nesta revisão.

## 09/12/2026: revisão F49 de Jubileus, lote 46-50

- Escopo pela F49: frente A só no capítulo 46; frente C nas marcas [?] de 46 a 50.
- Fonte: CSCO510, p.237-255 (PDF254-272), com o aparato; CSCO511 e Leslau nas páginas citadas no relatório.
- Método: F50 e F52. Um leitor Sonnet fez a frente A do 46; a frente C ficou com dois leitores Opus (46 e 48; 49 e 50), depois que o primeiro leitor C travou sem gravar nada. A sessão principal julgou cada proposta contra o ge’ez.
- 43 trocas (13 no português, 27 nas notas, 3 em títulos), 12 de 83 versículos com o texto mudado; nenhuma recusa. A sessão achou o -ሰ de ወእመ ፡ አኮሰ em 46:13 (e, se não, porém), que o leitor A não apontou.
- Marcas [?]: de 27 para 19 no lote (fecharam 46:14 chefes de trabalhadores, 48:9 feitiçarias, 48:10 O mal, 48:14 cem miríades e ousados, 49:15 para ferir, 49:21 nela, 50:11 que seja aceita); no livro, de 193 para 185.
- `contar_e.py 46`: três avisos, todos de numeral. Rodado também em 47-50, só como sinal: 30 avisos, e 48:4 e 50:5 têm "e" caído de verdade. Os capítulos 47 a 50 não tiveram frente A; ficou como ponto para Walber.
- Análises de 46, 48, 49 e 50 com adendo das leituras que valem agora (L091). Glossário e REVISAO-PENDENTE acertados por gloss_46_50.py e rp_46_50.py. Livro e leitor gerados de novo; verificar.py: 1308 registros, 0 falhas.
- Relatório: [lote 46-50](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-46-50/RELATORIO.md). Sem lição nova.
- Próximo: frente D (nomes e critério para Tosaka), revisor independente e balanço. Pendente de Walber: ampliar a frente A aos capítulos 47 a 50.

## 09-10/12/2026: Jubileus, releitura A dos capítulos 47-50 (F55)

- Walber respondeu "Sim, reler 47-50"; registrado como F55.
- Fonte: CSCO510, p.239-255 (PDF256-272), texto e aparato em imagem. Quatro leitores Sonnet, um por capítulo; a sessão julgou cada proposta contra o ge’ez.
- 40 trocas (26 no português, 12 nas notas, 2 em títulos), 22 de 67 versículos com o texto mudado; 2 recusadas (50:12, ወእመሂ ... ወእመሂ fica seja ... seja). Marcas [?] sem mudança: 185 no livro.
- Achado de leitura: em 48:10 o ሰ de ፈውሰ é o acusativo de ፈውስ, não a partícula; ficou O mal, porém, ... e a cura.
- contar_e.py 47-50: avisos restantes abertos um a um, todos explicados (numeral, ወ da raiz, jussivo, nem, ou, seja). Títulos (L092) e análises (L091) conferidos.
- GLOSSARIO e REVISAO-PENDENTE por gloss_47_50.py e rp_47_50.py; livro e leitor gerados de novo; verificar.py: 1308 registros, 0 falhas.
- Relatório: [releitura 47-50](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-47-50-A/RELATORIO.md). Lição nova: L095.
- Próximo: frente D (nomes e critério para Tosaka), revisor independente e balanço.

## 09/12/2026: revisão de 1QapGen, lote XXI-XXII

- Continuidade autorizada pela resposta A, F54. Leitura dos registros atuais e das lições antes do lote.
- Releitura integral de 68 registros, 28 notas e 177 conjunções contra as imagens indicadas em auditoria-linhas.json. As preposições, sufixos, formas verbais e suplementos foram confrontados; análises históricas preservadas com seção corrente.
- 64 propostas escritas antes das trocas; segunda conferência na mesma sessão independente, sem outro agente. Aplicadas 63, recusadas 1. Correspondências únicas de todos os campos conferidas antes da escrita; ensaio com última troca inválida recusado.
- - Repostos os e das direções em XXI,9, dos aliados em XXI,21, das cinco ações em XXII,4 e dos anos em XXII,28. Dativos e relações locativas preservados em XXI,1-2,6,8,17,19,26.
  - XXI,16: [junto] marca a dalet restaurada em לי[ד]. XXII,34: [me herdará] marca a restauração do prefixo verbal, não apenas o objeto me. XXII,33: a negativa não fica entre colchetes, só [tenho] é suplemento; o texto corrente foi conferido com לא conservado.
  - XXII,11-12 e 24-25: todos os cativos corrige a concordância portuguesa, mantendo o coletivo aramaico. XXII,4 restitui o perfeito prosseguiram. XXII,29 tem cresceram, plural ativo, e מן comparativo de bens, com a dúvida de dobros/múltiplos ainda marcada.
  - Sete marcas lexicais fechadas: foi mau para mim, esquerda em XXI e XXII, mar de juncos, carvalhos, grande vale e nu. Notas conservam alternativas de orientação, imagem figurativa e limites botânicos/geográficos; não se decidiram mapas ou nomes.
  - Localizados os verbetes de כהן, sacerdote, I p.615/PDF631, e סוף II, junco, II p.967/PDF284, que as notas antigas diziam não ter encontrado. As referências foram corrigidas.
  - Permanecem [?] nossos pastores, Tura, braço, nordeste, Kaftukh, poços, fortaleceu-se, Chelbon, mão/mãos, múltiplos, broquel e sua regência. Recusada a volta automática a recompensa em אספרך.
  - Apoio PDF68,70,72,74 confrontado depois do aramaico; exposição prévia a XXI,1-3 declarada. Nenhuma letra recebida retificada; cancelamento e inserções elevadas preservados.
- Marcas: 19 em 16 registros para 12 em 11. As fechadas preservam original e proposta anterior em fechadas.json; novas e mantidas conservam motivos e páginas. Nomes não decididos.
- Apoio inglês lido depois da releitura aramaica, apenas nos segmentos do lote, sem copiar notas ou adotar seus sentidos automaticamente.
- Markdown, análises, consultas, conferências, pendências, HTML de estudo e leitor atualizados; estante regenerada; tabela de nomes conferida, sem forma nova a alterar. Verificação: 350 registros, 207 notas, 120 marcadores em 94 registros, zero falhas estruturais. Os dados das colunas fora do lote permaneceram iguais ao início.
- Documentação atualizada; sem nova lição geral neste lote. [Relatório](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-XXI-XXII/RELATORIO.md). Próximo: apêndice 1Q20, correção complementar de X,16 e encerramento da revisão integral, sem nova parada de avanço pela F54. Revisão integral e aprovação filológica ainda pendentes; HTML sem inspeção visual nesta revisão.

## 10/12/2026: fechamento da revisão de 1QapGen

Retomado o ponto já executado em 09/12: apêndice e complemento X,16 aplicados após propostas e segunda passagem, na mesma sessão independente, sem outro agente. O apêndice teve 23 registros e nove notas, dezesseis propostas, quinze aplicadas e uma recusada; marcas de oito em seis registros para nove em sete. A nova marca de 1ii,7 explicita de/que após ato. Formas raras e lacunas permanecem documentadas nas notas com páginas efetivamente abertas; referências históricas são identificadas.

O complemento X,16 localizou פילא em Jastrow II p.1163/PDF480, forma de permeado/embebido: embebida em óleo, três trocas aceitas em português, análise e nota. Fecha 1QAPGEN-X-16-2; נשיפא continua [?]. O original p.32/PDF57 e o verbete foram reabertos depois das propostas. A fonte recebida não mudou.

Fechamento atual: 350 registros, 207 notas, 348 propostas, 333 aplicadas e quinze recusadas; 120 marcas em 95 registros, antes 128 em 102. Atualizados balanço, relatórios finais, revisão pendente, glossário, progresso, catálogo, fila e L096; balanço anterior arquivado. Nomes mantidos sem decisão; tabela do leitor conferida e conservada. As alterações de Jubileus e fontes coptas pertencem a outro trabalho e não integram este fechamento.

HTML de estudo e leitura fluida regenerados; estante atualizada. A conferência final cobre correspondência de cada original, português e nota; marcadores e pendências; aplicação reconstituída do histórico; fontes por hash; UTF-8 e ausência de U+2014 nos arquivos conferidos. [Resultado](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/verificacao-final.json). Não é aprovação filológica e não se alega inspeção visual do HTML ou teste de celular. As hipóteses de baixa confiança ficaram recusadas. [Relatório final](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/RELATORIO-FINAL.md).

## 10/12/2026: frente D de Jubileus, nomes e Tosaka

- Três perguntas a Walber, uma por vez; as três respostas seguiram a recomendação e estão em DECISOES.md: F56 (Tosaka (acréscimo)), F57 (aplicar a F13 no texto de estudo) e F58 (aprovar a regra única e as formas dos nomes).
- Fonte consultada: Leslau, wassaka, p.619/PDF671 e p.620/PDF672, imagens abertas: tawsāk, addition; a forma ቶሳከ não está impressa.
- Levantamento: 59 versículos em que alguém dá ou recebe nome; os nomes explicados pelo texto são de pessoa (transliterados), de poço e de filho com palavras comuns do ge’ez (traduzidos) e Tosaka.
- Achado: a F13 só estava aplicada em 35 nomes, quase todos dos capítulos 1 a 5. Entraram mais 272 nomes tradicionais entre parênteses na primeira ocorrência, por aplicar_f13.py; Tosaka (acréscimo) em 32:27, por aplicar_f56.py.
- Leitor sem mudança visível: as glosas do estudo são tiradas pelo gerador. verificar.py: 1308 registros, 0 falhas; 185 [?].
- Relatório: [frente D](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/frente-D/RELATORIO.md). Lição nova: L097.
- Próximo: revisor independente de uma amostra e balanço.

## 10/12/2026: revisor independente de Jubileus (etapa 15)

- Amostra sorteada por script (semente 20261210): uma unidade por capítulo, 50 no total. Dois revisores Fable 5.2, sem a conversa da revisão, com INSTRUCOES.md.
- 39 propostas; 28 aceitas (uma com ajuste, 22:28), nenhuma recusada; 10 da sessão estendem os mesmos achados fora da amostra. 38 trocas: 24 no português, 10 nas notas, 4 em títulos.
- Na amostra, o texto mudou em 14 de 50 unidades. Fora dela: 1:5, 15:4, 15:9, 28:11-22, 49:1.
- Conferidos no impresso pela sessão: aparatos de 48:9 (CSCO510 p.243/PDF260) e 27:11 (p.150/PDF167), que mostram o sufixo -ከ assimilado ao ቅ.
- pendências sincronizadas nos 50 capítulos (as da frente D não tinham sido); jubileus-01.md acertado à mão (md01.py), porque o gerador não escreve o capítulo 1. verificar.py: 1308 registros, 0 falhas; 185 [?].
- Relatório: [revisor independente](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/revisor/RELATORIO.md). Lição nova: L098.
- Próximo: balanço do livro (etapa 16).

## 10/12/2026: balanço da revisão de Jubileus (etapa 16)

- balanco.md atualizado pelo roteiro do LICOES.md: estado rascunho revisto, tabela por capítulo refeita por script ([numeros.py](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/balanco/numeros.py)), resultados das frentes B, A, C, D e do revisor, decisões F49 a F58, lições L087 a L098 (menos L096), dúvidas abertas, entregas e histórico dos commits.
- Números: 185 marcas [?] em 165 unidades (244 em 208 no rascunho); 614 das 1308 unidades com o português mudado desde de93a72, contando os parênteses da F57; 312 registros de retificação (7 da revisão).
- Estado nos cabeçalhos: rascunho revisto, no gerador, em jubileus-01.md e na ficha da leitura fluida. CATALOGO, PROGRESSO e LICOES atualizados.
- Verificação: 1308 registros, 0 falhas. Sem inspeção visual do HTML.
- Pendente: aprovação integral de Walber e as 185 marcas [?] (F28).

## 10/12/2026: Jubileus, oito pontos do revisor decididos (F59 a F66)

- Walber respondeu às oito perguntas, uma de cada vez, todas pela recomendação. Antes de perguntar foram abertos Leslau naqha p.399/PDF451, o aparato de 9:5 (CSCO510 p.58/PDF75) e CSCO511 p.57/PDF94 e p.134/PDF171.
- Aplicadas 47 trocas por script (05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/pontos/aplicar.py): F59 3, F60 7, F61 10, F62 2 notas, F63 20, F64 2 notas, F65 1 nota, F66 2.
- Duas falhas do agente nas perguntas, corrigidas no registro: እክል tem 7 ocorrências, não 8; a pergunta 6 grafou ጅ por ኅ.
- GLOSSARIO, REVISAO-PENDENTE, análises e balanço atualizados; livro gerado de novo; verificação a seguir no commit.
- Continuam abertos do revisor 8:10, 10:7 e 42:13, e os pontos para Walber de cada lote no GLOSSARIO.md.

## 10/12/2026: Jubileus, pontos dos lotes decididos (F67 a F82)

- Reunidos os pontos "não decididos, para Walber" das oito seções de lote do GLOSSARIO.md e as três sobras do revisor (8:10, 10:7, 42:13); triagem em 05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/pontos-lotes/triagem.md.
- Resolvidos sem pergunta: 13 pontos conferidos ou já resolvidos e 6 cobertos por regra fechada (lista na triagem). Conferência no impresso de አልህቀከ (15:4, 15:20, 32:18): CSCO510 p.87/PDF104, p.89/PDF106, p.178/PDF195, ampliação 14x a 16x; forma recebida confirmada.
- Walber respondeu a quinze perguntas e a uma extra (F67 a F82), uma de cada vez, todas pela recomendação. Abertos para as perguntas: Leslau ʾaraga p.37/PDF89, ləhqa p.309/PDF361 e liq p.317/PDF369.
- As perguntas 1 a 13 anunciavam 14 pontos; o ponto de እምቅድመ ፡ ገጸ já estava fixado no glossário e o de ordenar/contar foi dividido em dois, e o total ficou 15. Corrigido nos registros F67 a F79.
- Trocas por script (05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/pontos-lotes/aplicar.py, aplicar82.py, aplicar_pron.py e ajustar_notas.py): 386 no texto e nos títulos (B 6, F67 17, F68 5, F69 16, F70 244, F71 12, F73 1, F74 2, F75 1, F76 2, F78 1, F79 52, F80 20, F82 5, glossário 2), mais notas. A varredura de pronomes (F70) foi proposta por um subagente, com o ge’ez de cada unidade, e conferida antes de aplicar.
- Ficaram fora: ordenança (7 vezes) contra ordenação do glossário para ሥርዓት, cujas notas dizem seguir o glossário; dar ordens (22:25, 36:17) e as ordens (25:7), perífrases do verbo አዘዘ. Ver as pendências.
- Livro gerado de novo; verificar.py e contar_e.py rodados antes do commit.

## 10/12/2026: Jubileus, ordenança passa a ordenação

- Sobra dos pontos dos lotes: ሥርዓት estava como ordenação em 28 lugares do texto e como ordenança em 7, e duas notas (45:12, 48:8) diziam seguir o glossário, que só tem ordenação. Walber disse sim à correção.
- Trocadas por script (05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/pontos-lotes/ordenacao.py) as 7 unidades, no texto, nos títulos e nas notas: 32:11, 33:16, 33:19, 45:12, 48:8, 49:8, 49:22. Conferido que todas têm ሥርዓት ou ሥርዐት no ge’ez.
- Pendências sincronizadas, livro gerado de novo, verificar.py rodado. Os rascunhos e as conferências antigas ficam como estavam, como histórico.


## 10/12/2026: Jubileus, 34:12 e 34:18, décimo [dia]

- Sobra da F69: ዐሡሩ (ordinal) estava como dia dez em 34:12 e 34:18, e como no dez na primeira data de 34:18. Os outros dias ordinais do livro já estavam como no nono [dia] (28:18) ou décimo quarto [dia] (32:2). Walber pediu a conferência.
- Trocadas as três datas para no décimo [dia] do sétimo mês, com nota nas duas unidades (05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/pontos-lotes/dia34.py). Livro gerado de novo; verificar.py rodado.



## 10/12/2026: 1 Enoque aramaico, preparação (F83, F84)

- Lidos AGENTS.md, CATALOGO.md, DECISOES.md (F14, F15, F28, F33, F83), GLOSSARIO.md, PROGRESSO.md, as entradas recentes deste diário e LICOES.md de L083 em diante.
- Levantados os onze testemunhos aramaicos de 1 Enoque na Study Edition, p.398-445 / PDF423-470: as 24 páginas duplas abertas em imagem, e as seções, unidades e linhas tiradas por script do inglês da edição. As letras do aramaico foram contadas por script, fora e dentro dos colchetes do editor; a contagem é estimativa, porque a extração embaralha a ordem das linhas. Tabela no CATALOGO.md, seção 10.
- Milik, The Books of Enoch: abertas as p.5-8 (datas paleográficas), as aberturas de cada cópia, o fim da primeira cópia (p.163), a transcrição diplomática de 4Q201 (p.340-343) e as pranchas I-V e XXIX-XXXII. Página impressa = PDF menos 15; prancha N = PDF 455 + N. As demais páginas de Milik da tabela vêm das referências da Study Edition, ainda não abertas.
- Achado: Milik traz peças que a Study Edition não traduz (4Q201 vi com 12:4-6, 4Q204 vii, 4Q206 xx-xxi, 4Q212 i), e um glossário aramaico-grego-etíope dos fragmentos (p.367-407).
- Jastrow I-II: presentes, SHA-256 iguais aos do recebimento de 06/12/2026, imagens legíveis (vol. I p.284 / PDF300; vol. II p.688 / PDF5).
- Pergunta a Walber, uma só, com recomendação: qual testemunho seguir. Resposta: 4Q201, Enoque a (F84). A pergunta dizia 11 unidades para 4Q204; a contagem dá 10. O erro não mexe na escolha.
- Plano publicado: [PLANO-ENOQUE-ARAMAICO.md](PLANO-ENOQUE-ARAMAICO.md), página https://claude.ai/artifact/AJGaUM7vzkqdDQHgAN3w9a. Próxima etapa: preparar a fonte de 4Q201 numa sessão nova.
- Nenhuma linha traduzida. Scripts do levantamento ficaram na pasta temporária da sessão; os resultados estão no CATALOGO.md.

## 10/12/2026: 1 Enoque aramaico, fonte e coluna i (F85)

- Pergunta a Walber sobre as peças de 4Q201 vi que só Milik lê como 12:4-6: resposta "Nota, com [?]", registrada na F85.
- Fonte: as linhas aramaicas da Study Edition, p. 398-404 / PDF 423-429, foram extraídas por script caractere a caractere. A extração por palavras invertia a ordem e os colchetes. Seis colunas, numeração da edição, gravadas em _trabalho/4q201-colunas-i-vi-original.txt. Coluna i conferida nas imagens ampliadas da Study Edition (PDF 423 e 425) e na transcrição diplomática de Milik (p. 340 / PDF 355).
- Coluna i: análise por linha antes do português; Jastrow aberto em imagem em 10 verbetes (בחיר I p.155; מתל II p.862; רחק II p.1469; מלל II p.792; נפק II p.925; יפע I p.586; גבורה I p.205; זוע I p.388; רום II p.1460; cabeçalho de II p.1409 para קצת); עיר e קדיש pelas consultas do glossário. Comentário de Milik lido nas p. 142-145 / PDF 157-160.
- Diferenças registradas em nota: מתלוהי no plural (Milik singular); negação de 1:2 ausente da restauração impressa; vacat em i,5; גבור (Study Edition) e גברו (Milik) em i,6, mantida a forma recebida pela F37; sentido pessoal de קצות ארעה em Milik; will split da Study Edition contra tremerão (זוע); רמן, alturas [?].
- Conferência palavra por palavra, depois comparação com o inglês da Study Edition (p. 399-401): sem omissão nem acréscimo.
- Glossário: חנך (grafia sem waw), מתל, קדישה, קצות; REVISAO-PENDENTE: 4Q201-i-08.
- Plano: etapas 3 e 4 feitas, 5 (estilo de Walber) é a próxima; artefato republicado no mesmo link.
- Pendente: revisão de estilo de Walber; commit da pasta 05-traducao/mar-morto/03-enoque-aramaico/, que a sessão de origem pediu para não incluir em commit sem combinar.

- 10/12/2026: Walber aprovou o estilo da coluna i sem ajuste (F86). Próximo: lote ii-vi, em sessão nova.

## 10/12/2026: 1 Enoque aramaico, 4Q201 colunas ii a vi (etapa 6 do plano)

- Lote ii-vi traduzido em rascunho conferido, no estilo da coluna i (F86): ii (2:1-5:6), iii (6:4-8:1), iv (8:3-9:3 e restos de 9:6-8), v (10:3-4), vi (10:21-11:1). São 58 linhas com palavras ou letras e 11 intervalos de lacuna ou letras ilegíveis, cada intervalo num registro.
- Fonte: a extração tinha posto fora do lugar cinco letras ou palavras escritas acima da linha (ii,5; iii,10; iii,13; iii,21; iv,3) e o vacat da coluna v. Recolocados pela imagem da Study Edition (p. 400-402 / PDF 425-427) e pela transcrição diplomática de Milik (p. 340-343 / PDF 355-358), com scripts em _trabalho/scripts/ e nota no cabeçalho do arquivo-fonte. Os arquivos de 01-fontes não mudaram.
- Convenção nova, dentro do estilo aprovado: ‹ › marca no aramaico e no português o que o copista escreveu acima da linha (ii,1 ‹sua›; iii,13 ‹dos chefes›; iii,21 ‹e os peixes do mar›).
- Jastrow: 107 consultas, abertas em imagem por três consulentes em paralelo (colunas ii, iii, iv-vi) e sete pelo tradutor (אבד I p. 2; אדין I p. 16; אזל I p. 37; דם I p. 312; ית I p. 602; פתח II p. 1251; קל II p. 1371); seis vêm de consultas anteriores do glossário. Sem verbete próprio: שמיחזה, ירד como nome, חרמון, רמט, יהד, רפאל e שריאל; עסאל só como עזאל, Azael, anjo caído. As páginas estão em _trabalho/scripts/jastrow.json e nas tabelas de consultas de cada coluna.
- O dicionário mudou o texto ou as notas em nove pontos: אדיק é examinar, olhar com atenção, e não olhar para baixo (iv,6); המס é outra palavra (estômago), o que confirma violência por חמסה (iv,8); o Ithpeel de חטא é ser tentado, daí [se] pecou [?] (iv,8); o Ithpaal aramaico de קשט não é justificar, daí se tornarão justos [?] (vi,3); o Ithpeel de רמי é lançar-se, e o texto passou de se prostrará a se lançará (vi,4); אשגר lido como Pael, enviar (vi,5); תושיה só no hebraico, habilidades [?] (iv,2); סרך sem o sentido ordem, que vem do hebraico de Qumran (Klein, 1QS); שכח só achar, não conseguireis [?] (ii,8).
- Diferenças entre a Study Edition e Milik em nota, pela F37: רעמ א[ל e מטר אל em duas palavras; [סתואל] e [ש]תואל; מעבד e מבד (iv,5); קד[שי e קדש[י (iv,7); המסה e חמסה (iv,8); letras de iii,22-23 e iv,19-22 só em Milik; as peças de vi,14-17 lidas por Milik como 12:4-6 (F85).
- Comparação com o inglês da Study Edition (p. 401-405 / PDF 426-430): nenhuma omissão. Ajustes que vieram dela: santuários no plural (iv,7); violência sem [?] (iv,8); o vacat da coluna v no fim da linha 4; יתה lido como a ele (v,5); [o justo] sem [?] (v,3); ‹sua› em ii,1.
- Leitor independente (Fable 5.2, sem a conversa do tradutor): 18 propostas com página e linha, todas conferidas contra Milik e a Study Edition e aplicadas. Sete tocaram o texto: para vós em ii,2 e ii,6; Ano sem lacuna em ii,11; no dia (com a boca) em ii,13, com os parênteses da edição também no português, e (décimo) nono em iii,12; [deste] conselho em iii,2; [um ao outro sobre] ele em iii,5; e [a voz] em iv,5. As demais corrigiram páginas de Milik (colunas iv-vi), sentidos dos nomes na tabela dele (p. 152-154), o ק[ de Milik em iv,5 (ק[צת, parte dos humanos) e notas sobre השוכה, בסרכן, o iod de ii,3 e o nun de חרמון. Registro: _trabalho/revisao/leitor-ii-vi-propostas.md e leitor-ii-vi-aplicadas.md.
- Glossário: seção nova com os vinte chefes dos irin, Yared, Chermon, Mikhael, Sariel, Rafael, Gavriel e catorze termos (דגל, נחש, ממר, עבד, עבר, מלך II, חרם, חרש, כשף, חבר, חרטם, תושין, קודש, בני אנשא). REVISAO-PENDENTE: sete entradas (4Q201-ii-08, ii-13, iii-06, iv-02, iv-08, vi-03, vi-14).
- Pendente no plano: etapa 8 (notas de variante com 4Q202 e 4Q204), etapa 9 (tabela de nomes, leitor do livro e estante), etapa 10 (balanço e lições) e a aprovação de Walber.

## 10/12/2026: 1 Enoque aramaico, 4Q201, notas de variante com 4Q202 e 4Q204 (etapa 8)

- Pedido de Walber: seguir para a etapa 8 do plano.
- Extração: o script da etapa 3 não tinha sido salvo; foi refeito em _trabalho/scripts/extrair_linhas.py (caractere a caractere, da direita para a esquerda, colchetes espelhados) e testado em 4Q201 ii (PDF 425), já conferida. Páginas extraídas: Study Edition p. 402-408 e 412-416 / PDF 427-433 e 437-441.
- Faixas pelo inglês da Study Edition: 4Q204 i (1:9-5:1) cruza com 4Q201 ii,1-11; 4Q202 ii (5:9-6:4; 6:7-8:1) e 4Q204 ii (6:7) com 4Q201 iii; 4Q202 iii (8:2-9:4) com 4Q201 iv,1-11. Colunas i, v e vi sem paralelo nesses dois rolos; 4Q202 iv, previsto no plano, é 10:8-12 e não cruza com 4Q201 v.
- Conferência: imagens ampliadas da Study Edition (PDF 429, 431, 437) e transcrição diplomática de Milik (p. 344-347 / PDF 359-362); tradução e comentário de Milik a 4Q202 (p. 167, 171, 173 / PDF 182, 186, 188). Só letras conservadas nos paralelos contam. Cada trecho aramaico citado nas notas foi procurado por script na extração.
- Resultado: treze diferenças em nota, entre elas: 4Q202 tem רבני uma vez só na inserção de 6:8 (iii,13); 4Q202 conserva חרש em 8:3, que a restauração de 4Q201 iv,1 não tem; 4Q202 escreve וקלא, enfático (iv,5, apoia a voz); 4Q202 conserva נעבד em 6:4 (iii,2); 4Q204 conserva די לכול עלם em 5:1 (ii,11); Asael com shin nos dois paralelos. Vinte e quatro restaurações de 4Q201 confirmadas por letras conservadas nos paralelos; os colchetes ficam no texto.
- Texto português: nenhuma mudança. Notas novas: i N11, ii N11, iii N10, iv N10, v N4, vi N4; remissões em ii N5, iii N5, iii N7, iv N4, iv N5. Glossário: evidência dos paralelos em Ziqiel, Asael, Chermoni, Setawel, Yehadiel e Sariel. REVISAO-PENDENTE: nada novo nem fechado.
- Registro: 05-traducao/mar-morto/03-enoque-aramaico/_trabalho/4q201-variantes-4q202-4q204.md.
- Pendente no plano: etapa 9 (tabela de nomes, leitor do livro e estante), etapa 10 (balanço e lições) e a aprovação de Walber.

## 10/12/2026: 1 Enoque aramaico, 4Q201, leitor do livro e estante (etapa 9)

- Pedido de Walber: seguir para a etapa 9 do plano (F45: o leitor vale para todos os livros).
- Tabela de nomes: ferramentas/leitura-fluida/nomes/4q201.tsv, 30 formas tiradas do glossário. Forma portuguesa corrente onde ela existe (Enoque, Jarede, Hermom, Semiaza, Miguel, Gabriel, o Santo, os céus, vigilantes); os vinte chefes ficam na forma do texto.
- Ficha do livro em livros.json (formato rolo, unidade coluna). Ajuste no gerador: o número romano das colunas agora aceita minúsculas (i a vi); os leitores dos outros três livros saíram idênticos.
- Versão de estudo: ferramentas/gerar-html-4q201.py, feito a partir do gerador de 1QapGen, gera 4q201-leitura.html com o aramaico acima do português, as notas por coluna e links para a leitura corrida e para o registro de variantes. Seis colunas, 78 registros de linha, 50 notas, 6 marcas [?] no texto.
- Leitor: 4q201-leitura-fluida.html; 42 trocas de nome, 39 com o original entre parênteses na primeira vez da coluna. Estante: quarto livro.
- Conferência no navegador do app: as seis colunas abrem, os nomes saem na forma corrente com o original na primeira vez (Enoque (Chanokh, חנך); Hermom (Chermon, חרמון); os céus (shamayin, שמיה)), as restaurações em cinza e o vacat de v,4 abre parágrafo. A versão de estudo mostra 78 linhas e 50 notas.
- Coluna i: estado atualizado para rascunho conferido com estilo aprovado (F86); antes dizia que aguardava a revisão de estilo.
- CATALOGO.md: atualização de 1 Enoque aramaico com os links.
- Pendente no plano: etapa 10 (balanço e lições) e a aprovação de Walber.

## 10/12/2026: 1 Enoque aramaico, 4Q201, balanço e lições (etapa 10)

- Pedido de Walber: seguir para a etapa 10 do plano.
- Conferência por script dos 78 registros e 50 notas entre dados, Markdown, versão de estudo e leitor: nenhuma divergência (_trabalho/verificacao-final.json, com o SHA-256 dos dois PDFs de fonte).
- balanco.md escrito na pasta do livro, pela relação de LICOES.md: alcance e números por coluna, fontes, escolhas difíceis, glossário, erros corrigidos, decisões F83 a F86, lições, dúvidas abertas e entregas.
- LICOES.md: material concluído e lições L100 a L104 (extração e linhas acima da linha; Jastrow com consulentes; paralelo restaurado não é evidência; o que o leitor independente acha; ferramentas na pasta e gerador comum).
- Estado: rascunho conferido das seis colunas; aprovação de Walber (etapa 11), dúvidas [?] e nomes pendentes.

## 10/12/2026: 1 Enoque aramaico, 4Q201, aprovação (etapa 11, F87)

- Walber escreveu "siga em frente" depois da etapa 10. Pergunta de múltipla escolha sobre o que isso queria dizer; resposta: "Aprovar e ir à fila" (F87).
- Estado das seis colunas atualizado para rascunho conferido, aprovado por Walber (F87), nos dados, no Markdown, na versão de estudo e no leitor; balanço, LICOES, PROGRESSO, CATALOGO e plano atualizados. Plano do livro fechado.
- Continuam abertas: 6 marcas [?], 8 linhas de REVISAO-PENDENTE e as formas propostas dos nomes (F28).
- Próximo: mostrar a fila do CATALOGO para Walber escolher o próximo livro.

## 10/12/2026: escolha do próximo livro (F88 a F90)

- Walber escolheu o Livro dos Gigantes (F88); durante o mapa de páginas dos testemunhos na Study Edition, trocou por "outro livro de Enoque, que seja antigo e completo" (F89).
- Busca de edições (F14): Dillmann, Liber Henoch aethiopice, 1851, digitado por M. Jerabek e convertido para Unicode por Ran HaCohen (https://www.tau.ac.il/~hacohen/Henoch/InformationDill.html, uso não comercial), um capítulo por página, Henoch 1.html com 7.343 bytes; Dillmann 1851 em imagem no archive.org (bub_gb_DigVAAAAQAAJ, 12,2 MB, Public Domain Mark); Charles 1906 em imagem no archive.org (ethiopicversiono00charuoft, 19,9 MB). Flemming 1902 e Charles 1906 no site de HaCohen são só imagem.
- Walber escolheu 1 Enoque em ge'ez (F90). Nada foi baixado para 01-fontes; o download espera autorização própria.
- Walber autorizou os três downloads (F91). Baixados para 01-fontes/geez-enoque/: 108 páginas de capítulo e a ficha de Dillmann no site de HaCohen (1,1 MB), Dillmann 1851 (12.209.841 bytes, 158 páginas PDF) e Charles 1906 (19.936.177 bytes, 282 páginas PDF). TXT por capítulo, origem.json e origem-pdfs.json com SHA-256.
- Achado: a transcrição não tem números de versículo (um parágrafo por capítulo); a imagem de Dillmann (PDF 14, p. 8) mostra os versículos numerados na margem. A versão de Jerabek publicada no GitHub geezorg/ebooks (Library of Ethiopian Texts) mostra números de versículo no capítulo 1; não foi baixada.
- F92: baixada a versão LET de Jerabek (GitHub geezorg/ebooks, pasta geez/religious/LET/simplified/Enoch): 108 arquivos, 309.161 bytes, tamanhos iguais aos da árvore do repositório; lista e SHA do git em 01-fontes/geez-enoque/let-jerabek/lista.json.
- Resultado: a LET só numera versículos nos capítulos 1 a 7 (35 números; no capítulo 5 salta de 5 para 8). Do capítulo 8 em diante as quebras são linhas da digitação, não versículos. A numeração de 8 a 108 terá de vir da margem de Dillmann.
- Comparação das letras, sem pontuação: LET e HaCohen diferem em 97 pontos em 41 capítulos (registro em let-jerabek/diferencas-let-hacohen.json). A pontuação difere em tudo: a LET separa palavras por espaço, HaCohen por ፡. Cada uma das 97 diferenças será conferida na imagem de Dillmann (F37) quando o capítulo for trabalhado.
- Plano em etapas de 1 Enoque em ge'ez montado e publicado (https://claude.ai/artifact/T6phitPsps8NJUcSUZHe8V): 15 etapas, de 0 a 14; tempo até o fim calculado de cerca de 23 h 45; tokens do que falta, cerca de 12 milhões. Versão em Markdown: PLANO-ENOQUE-GEEZ.md.
- F93: baixado o Lexicon linguae aethiopicae de Dillmann (1865), archive.org lexiconlinguaeae00dilluoft, 98 MB, 828 páginas PDF, para 03-dicionarios. Imagem conferida na página PDF 41 (colunas 21-22). Fica fora do git (PDF).

## 10/12/2026: 1 Enoque em ge'ez, as 97 diferenças conferidas em Dillmann (etapa 4)

- Feito em paralelo com a etapa 3 (numeração dos versículos), em outra sessão. Usei o mapa de versículos dela (_trabalho/mapa.json) só para achar a página de cada caso.
- Cada uma das 97 diferenças de letra entre HaCohen e LET foi lida na imagem de Dillmann 1851, com recorte ampliado da faixa do versículo. Registro em 05-traducao/enoque/01-geez-dillmann/_trabalho/diferencas/ (registro.md, registro.json, conferir.py).
- Resultado: 85 casos com a forma da LET (30 negações ኢ que HaCohen trocou por እ; 17 ኀዋኅወ; 10 ርኅዋ-; 17 ምሕዋር-; 2 -ኅዉ; 8 ህ/ሕ; o nome ኢዜዜኤል); 10 com a de HaCohen (5 rótulos da LET em 5:6, o cabeçalho ክፍል do capítulo 37, 4 erros de digitação da LET); 1 com nenhuma das duas (52:2, ወበህየ, confirmado pelo aparato, PDF 130); 1 dúvida (82:18, ዕለት ou ዐለት), que fica com HaCohen.
- Aparato de Dillmann aberto em 40, 52, 69 e 82 (PDF 127, 130, 135, 141-142). Lexicon de Dillmann aberto nas colunas 949-956 (PDF 499-502) para ዕለት: a palavra não está nessas colunas.
- Fora das 97: em 40:2 as duas transcrições têm ርኢኢኩ e a impressão e o aparato trazem ርኢኩ. Em 72:35, 74:1 e 74:7 a vogal impressa pode diferir das duas; ficaram em REVISAO-PENDENTE para conferir no capítulo.
- Conclusão para o método: onde HaCohen e LET concordam, a comparação não acusa nada, e há erros comuns às duas. A leitura de cada capítulo contra a imagem continua obrigatória antes da tradução.
- Os arquivos de 01-fontes não mudaram. As trocas entram no texto de trabalho, que a etapa 3 monta a partir de HaCohen; as posições estão em registro.json (hc_ini, hc_fim).

## 10/12/2026: 1 Enoque em ge'ez, versículos pela margem de Dillmann (etapa 3)

- Feito em sessão própria, em paralelo com a etapa 4. Nada traduzido.
- Fonte: imagens de Dillmann 1851 (01-fontes/geez-enoque, 158 páginas PDF), renderizadas a 4x com PyMuPDF; texto de HaCohen sem troca de letra nem de sinal. Charles 1906 em imagem para a contagem.
- Método: scripts em 05-traducao/enoque/01-geez-dillmann/_trabalho/scripts/. levantar.py mede linhas, sinais e tinta da margem (paginas.json); mapear.py acha os cabeçalhos ክፍል, alinha as palavras impressas às de HaCohen e corta no :: da linha numerada (mapa.json); conferir.py monta os mosaicos de conferência, um por versículo.
- Páginas repetidas no PDF (55 a 66, 88, 89, 100, 101) e a p. 49 coberta pela mão do digitalizador: usada a outra cópia (PDF 67). Quatro cabeçalhos de capítulo fixados na imagem: 79 (PDF 73), 90 (PDF 90), 94 (PDF 97), 105 (PDF 109).
- Todos os cortes foram vistos nos mosaicos. 28 versículos em que o alinhamento errou tiveram o início lido na imagem e registrado em correcoes.json; os 28 foram conferidos de novo depois.
- Resultado: fonte/henoch-001.txt a henoch-108.txt, 1060 versículos, um por linha (N, tabulação, texto). verificar.py: juntando os versículos, cada capítulo reproduz o TXT de HaCohen letra por letra e sinal por sinal (só o espaço em branco normalizado); 108 capítulos sem erro.
- Margem ilegível [?]: nenhuma.
- Charles 1906: total igual, 1060. Contagem pela camada OCR de Charles, lida na imagem de Charles em 41 capítulos, entre eles todos em que o OCR destoava de Dillmann. Duas diferenças, vistas nas duas edições: cap. 6 (Dillmann 8, Charles 7: Charles deixa em 6:7 o trecho que Dillmann numera 6:8) e cap. 28 (Dillmann 2, Charles 3: Charles abre 28:3 em ያስተርኢ, sem número na margem de Dillmann).
- Observações para o texto de trabalho: HaCohen tem ፡ onde Dillmann imprime :: no fim de 14:1, 26:3, 30:1 e 61:10. Depois do registro da etapa 4: 87 trocas de letra aplicadas a fonte/ (_trabalho/scripts/trocas.py): as 85 do registro da etapa 4 decididas pela LET, D32 (ወ inserido antes de በህየ em 52:2) e 40:2 ርኢኢኩ para ርኢኩ (impressão no PDF 28 e aparato). As 10 decididas por HaCohen e a dúvida D75 ficam como HaCohen. verificar.py confere a junção contra HaCohen com essas trocas: 1060 versículos, 0 erros.
- LET (capítulos 1 a 7): das 41 marcas de versículo, 20 caem no início de um versículo de Dillmann; as outras dividem de outro modo (1:2, 1:4, 2:2, 2:3, 5:2, 5:9, 6:3 a 6:8, 7:2 a 7:6), e no capítulo 5 a LET subdivide 6 e 7 em 6አ, 6ብ, 7አ, 7ብ e 7ች, em vez de saltar de 5 para 8 como registrado antes. Tabela em _trabalho/let-numeros.md (scripts/let_numeros.py). A numeração de trabalho é a de Dillmann.
- Registros: _trabalho/notas-numeracao.md, tabela-versiculos.md (página PDF e impressa e contagens por capítulo), verificacao.txt.

## 10/12/2026: 1 Enoque em ge'ez, capítulo 1 (etapa 5)

- Fonte: _trabalho/fonte/henoch-001.txt, 9 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 1 / PDF 7. Aparato p. 113 / PDF 119: todas as variantes do capítulo entraram nas notas.
- Troca F37: 1:9 ኵሎ para ኵሉ (HaCohen e LET erram juntas; o impresso é claro). Registro em _trabalho/cap01/retificacoes-transcricao.json; a troca entrou também em scripts/trocas.py (X02), e verificar.py dá 1060 versículos, 88 trocas, 0 erros.
- Análise palavra por palavra em _trabalho/cap01/analise.md; 104 formas da análise conferidas por script contra a fonte. Leslau aberto em imagem em cerca de 40 verbetes (páginas nas notas); Lexicon de Dillmann aberto nas colunas 9-12 (PDF 29-30) e 499-500 (PDF 274) para ወይሀርህ.
- Primeiro português escrito antes do apoio (primeiro-rascunho.json). Apoio: Knibb em 02-apoio-ingles (Books Of Enoch - Complete.pdf, PDF 4), que segue outro manuscrito; nenhuma omissão minha apareceu. Depois do apoio mudaram 1:7 (afundará) e 1:9 (contender), por Leslau.
- Paralelo: 4Q201 coluna i (1:1-6) em nota, sem mistura no corpo.
- Leitor independente (Fable 5.2): 9 propostas (1 erro, 2 dúvidas, 6 sugestões), em _trabalho/cap01/leitor-independente.md. Cada uma conferida no original (leitor-decisoes.json). Entraram: a variante ADE ለዘይመጽኡ (plural) na nota de 1:2; 1:9 e contenderá toda carne, com as leituras de sujeito e objeto; 1:7 sobre tudo; correções da análise. A transliteração proposta para Leslau p.80 foi corrigida de novo pela imagem (təʿəyyənt).
- Dúvidas [?]: 1:2 distantes; 1:3 com aquele que sairá; 1:8 brilhará (ወይሀርህ sem raiz nos dicionários). Em REVISAO-PENDENTE (geez-1-2, geez-1-3, geez-1-8).
- Glossário: nomes reutilizados (Henok, Egziabher, Amlak, Sina, Teguhan) e uma proposta, o Santo e Grande (ቅዱስ ፡ ወዐቢይ).
- Leitor do livro e estante (F45): entram no fim do primeiro lote, na etapa 7.
- Parada do AGENTS.md no primeiro capítulo: Walber aprovou o estilo sem ajustes (F94, etapa 6). Próxima: etapa 7.

## 10/12/2026: 1 Enoque em ge'ez, capítulos 2 a 6 (etapa 7, lote 1)

- Fonte: _trabalho/fonte/henoch-002.txt a henoch-006.txt, 22 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 2-3 / PDF 8-9, em faixas ampliadas e recortes a 6x-14x. Aparato p. 3-4 / PDF 119-120: todas as variantes dos cinco capítulos entraram nas notas.
- Trocas F37: 9 na primeira leitura (3:1 ዕፀው duas vezes; 4:1 ላዕሌሃ, ዋዕያ; 5:4 አላ, ላዕለ; 5:9 መዋዕለ duas vezes; 6:1 መዋዕል) e 3 depois do leitor independente (3:1 ዘኢይትነገፉ; 5:1 ይትከደኑ; 6:7 አኪቤኤል), todas com imagem, aparato, dicionário e registro em capNN/retificacoes-transcricao.json e em scripts/trocas.py (X03 a X14). verificar.py: 1060 versículos, 100 trocas, 0 erros. Padrão: as transcrições confundem ዐ, ዓ e ዕ, e ኵሎ e ኵሉ, onde o impresso é claro.
- Análise em capNN/analise.md, com páginas de Leslau abertas em imagem; Lexicon de Dillmann em 6:8. Primeiro português antes do apoio (primeiro-rascunho.json); Knibb (02-apoio-ingles, PDF 4-5) não acusou omissão; nenhuma mudança por causa do apoio.
- Nomes: Semyaza, Ardis, Armon (Hermom) e os dezessete de 6:7 pela regra única, propostos no glossário; Danel e Amlak reutilizados. Paralelos aramaicos de 4Q201 i-iii só em nota.
- Leitor independente (Fable 5.2): 19 propostas (9 erros, 5 dúvidas, 5 de estilo), em capNN/leitor-independente.md; cada uma conferida na imagem do impresso, do aparato ou do Leslau (leitor-decisoes.json). Mudaram o texto: 4:1 que está e quentura (ሙቀት, Leslau p.375/PDF427, distinta de ዋዕይ, calor); 5:5 os anos da vossa vida pereceram (ተሐጕሉ é perfeito de taḥagʷla, p.215/PDF267; antes, perdereis); 5:8 E também quando (ʾama, p.21/PDF73; antes, E então); 6:5-6 anatematizaram, sem -se; 6:6 o seu cume, do monte Armon; 6:7 dos seus chefes e Akibeel; 6:8 os seus prefeitos (ḥabāyi, pl. ḥabayt, p.225/PDF277; a primeira busca parou na letra ሀ, caso da L089). Notas de aparato corrigidas em 2:2-3, 3:1 e 6:5-6; 6:3 BCD fica com as duas leituras (imagem borrada).
- Dúvidas [?]: 5:6 a vossa paz (geez-5-6, aberta; a letra se lê, a dúvida é de sentido). geez-6-8 resolvida.
- Leitor do livro (F45): entrada enoque-geez em ferramentas/leitura-fluida/livros.json, tabela de nomes nomes/enoque-geez.tsv (25 nomes) e leitura de dados.json com versículos em gerar.py; página de estudo por ferramentas/gerar-html-enoque.py. Gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante (5 livros); os outros leitores saíram iguais.
- Arquivos: enoque-02.md a enoque-06.md; _trabalho/cap02 a cap06; scripts/trocas.py; fonte/henoch-003 a 006; GLOSSARIO.md; REVISAO-PENDENTE.md.
- Pendências: geez-5-6; aprovação de Walber dos nomes propostos. Próxima: lote 2, capítulos 7 a 11 (impresso e aparato já conferidos; 10 trocas F37 anotadas para entrar com o lote).

## 10/12/2026: 1 Enoque em ge'ez, capítulos 7 a 11 (etapa 7, lote 2)

- Fonte: _trabalho/fonte/henoch-007.txt a henoch-011.txt, 45 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 4-7 / PDF 10-13. Aparato p. 4-6 / PDF 120-122: todas as variantes entraram nas notas; as quatro últimas do capítulo 8, no alto da PDF 121, só depois do leitor independente.
- Trocas F37: 10 na primeira leitura (7:2 ዐቢይተ; 8:3 ስብዐታተ; 9:1 e 9:6 ዐመፃ; 9:4 ኵሉ; 10:8 ኃጢአተ; 10:19 ወኵሉ e መስፈርት; 10:20 ኃጢአት; 11:2 ወርትዕ) e 1 depois do leitor (8:2 ዐቢይ), todas com imagem, aparato, dicionário e registro em capNN/retificacoes-transcricao.json e scripts/trocas.py (X15 a X25). verificar.py: 1060 versículos, 111 trocas, 0 erros. O padrão do lote 1 continua: ዐ/ዓ, ኀ/ኃ e ኵሎ/ኵሉ.
- Análise em capNN/analise.md, com páginas de Leslau abertas em imagem. Primeiro português antes do apoio (primeiro-rascunho.json); Knibb (02-apoio-ingles) não acusou omissão; depois dele mudaram 7:1 (o corte de raízes e de árvores) e 10:13 (abismo do fogo, matḥət, Leslau p.573/PDF625).
- Nomes novos pela regra única: Azazel, Amezarak, Armaros, Baraqal, Kokabel, Temel, Asradel (8), Mikael, Gabrel, Suryan, Uryan (9), Arsyalalyur, Rufael, Dudael (10); Mikael, Gabrel e Rufael com a forma tradicional no leitor. Paralelos de 4Q201 iii-vi só em nota.
- Leitor independente (Fable 5.2): 41 propostas em capNN/leitor-independente.md, conferidas uma a uma (leitor-decisoes.json). Mudaram o texto: 7:2 [de] três mil; 8:1 vírgula em de toda pedra, preciosa; 9:1 ordem (do céu depois dos nomes); 9:3 para nós; 9:10 as almas que morreram; 10:9 eles, e eles mesmos; 10:14 arderá e se corromperá; 10:16 plantarão (ይተክሉ com ክ é ativo; o passivo tem ከ, Leslau p.573/PDF625); 10:22 não tornará [a acontecer] que eu envie (ይደግም, terceira pessoa, Leslau p.126/PDF178); pronomes de objeto em 10:4, 10:7, 10:9, 10:11 e 10:15; gerações de geração uniforme em 10:14 e 10:22. Notas de aparato corrigidas: 7:2 A ፫፻ (trezentos, não mil); 7:5 parêntese de Dillmann (ይስተዩ, subjuntivo); 8:1 AD ክቡር ፡ ወኅሬይ (o leitor lia ሩ; o impresso tem ሬ); 8:2 A ወዘመዉ; 9:10 B ነፍሳተ (não ventos); 10:5 D ወይክድኖ; 10:10 BC ወከመሂ; 10:22 CD አይኅ; e outras dez leituras de letra, mais as linhas do aparato do capítulo 10. Leslau: zamməwo (p.640), raʾāye kokab (p.280), sakaya I (p.498), ʿālam (p.61) conferidos.
- Dúvidas [?]: 8:1 o que [é] depois deles (geez-8-1); 9:2 despojada (geez-9-2); 10:7 mataram (geez-10-7); 10:14 arderá (geez-10-14); 10:15 folia (geez-10-15). Todas abertas em REVISAO-PENDENTE.
- Leitor do livro (F45): tabela de nomes nomes/enoque-geez.tsv ampliada; gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante.
- Arquivos: enoque-07.md a enoque-11.md; _trabalho/cap07 a cap11; scripts/trocas.py; fonte/henoch-007 a 011; GLOSSARIO.md; REVISAO-PENDENTE.md.
- Pendências: as cinco dúvidas; aprovação de Walber dos nomes propostos. Próxima: lote 3, capítulos 12 a 16 (seis trocas F37 já localizadas no impresso, a registrar com o lote).

## 11/12/2026: 1 Enoque em ge'ez, capítulos 12 a 16 (etapa 7, lote 3)

- Fonte: _trabalho/fonte/henoch-012.txt a henoch-016.txt, 57 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 7-11 / PDF 13-17. Aparato p. 6-7 / PDF 122-123: todas as variantes entraram nas notas.
- Trocas F37: 7 na primeira leitura (12:5 ኃጢአት; 13:2 ወኃጢአት; 14:9 ላዕለ; 14:10 ዐቢይ; 14:16 ዕበዩ e ይፈደፍድ; 16:3 ያበዝኁ). O capítulo 14 teve três falhas do mesmo tipo (ዐ/ዕ/ዓ) e foi relido inteiro contra o impresso; a releitura achou a X32 (ይፈደፍድ, Leslau fadfada p.155/PDF207). Depois do leitor independente, mais três: 14:24 እርዕድ (X33) e 15:5 ውሉድ (X34), em que a transcrição tinha ዱ e o impresso tem ድ (a 18x, ድ tem a bola no meio da haste direita, ዱ tem o traço no pé), e o ። que fecha 14:1 (X35). Conferidos os demais finais em ዱ/ድ do lote: as formas são as esperadas pela gramática; ወይትወለዱ e ወይፀዐዱ vistos em imagem. verificar.py: 1060 versículos, 121 trocas, 0 erros. Ficaram como recebidas, com nota: 12:1 ወኅበ (letra borrada), 15:3 ኅደግሙ (ኀ ou ኅ), 16:3 ወእእዜኒ (dois እ no impresso).
- Análise em capNN/analise.md, com cerca de cinquenta verbetes de Leslau abertos em imagem. Primeiro português antes do apoio (primeiro-rascunho.json); Knibb (02-apoio-ingles) não acusou omissão; depois dele mudou só 13:6 (longura [?]).
- Leitor independente (Fable 5.2): 48 propostas em capNN/leitor-independente.md, conferidas uma a uma (leitor-decisoes.json): 38 aceitas, 6 só em nota, 2 em parte (13:7 lema de A; 14:18 ilumina), 2 rejeitadas (14:13 አኀዘ; 14:10 A ወአረፋቱ). Mudaram o texto: 13:3 e 13:8 contar (ነገረ, F80) e 13:10 falei (ተናገረ); 13:6 a súplica; 13:7 à direita do ocidente de Armon; 14:2 conto; 14:3 e também a mim; 14:16 e 16:3 anunciar (ዜነወ, Leslau p.641/PDF693); 14:18 que ilumina (ʾabrəha, p.103/PDF155); 15:5 por causa disto; 15:8 de corpo e carne (ነፍስት, nafəst, body, p.389/PDF441); 15:11 se corrompem e 16:1 o que se corrompe, se corromperão (māsana, p.366/PDF418); 16:1 por onde (ʾənta ḫaba, p.32/PDF84) e a carne deles como sujeito do jussivo; o ሰ de contraste como porém em 14:17, 14:20, 14:22, 14:25, 15:4, 15:6, 15:7 e 16:3. Notas de aparato corrigidas: 13:1 D e 13:7 C (falta de ለ e de ወ); 13:7 A ዳንቢዳን [?]; 14:10 C ወበምድሩ; 14:12 E ይነድድ; 15:3 A አዋልድ; 15:11 B ወይደቅቁ (dqq, p.140/PDF192); 16:1 E መናፍስት; números de linha do aparato em quase todas as notas. Verbetes achados: ጽርፈት (ḍarfat, p.152/PDF204) e ያጐጕዑ (gʷaggʷəʾa, p.184/PDF236).
- Dúvidas [?]: 13:6 longura (geez-13-6); 14:24 cobertura (geez-14-24); 15:11 nuvens e não se reconhecem (geez-15-11a, geez-15-11b); 16:1 se consumará (geez-16-1). Todas abertas em REVISAO-PENDENTE. ወደቁ (14:14) e ኅደግሙ (15:3) ficam explicadas em nota cruzada, sem gramática de ge'ez na pasta para fechar.
- Nomes novos pela regra única: Ublesyael e Seneser (Senir no leitor); termo preservado Kirubel (querubins). Reutilizados: Henok, Teguhan, Azazel, Egziabher, Dan, Armon, Libanos.
- Leitor do livro (F45): nomes/enoque-geez.tsv com Dan, Libanos, Ublesyael, Seneser e Kirubel; gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante.
- Arquivos: enoque-12.md a enoque-16.md; _trabalho/cap12 a cap16; scripts/trocas.py; fonte/henoch-012 a 016; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md.
- Pendências: as cinco dúvidas; aprovação de Walber dos nomes e termos propostos. Próxima: lote 4, capítulos 17 a 21.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 17 a 21 (etapa 7, lote 4)

- Fonte: _trabalho/fonte/henoch-017.txt a henoch-021.txt, 44 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 11-14 / PDF 17-20. Aparato p. 7-8 / PDF 123-124: todas as variantes entraram nas notas.
- Trocas F37: X36 (18:11 ዘእሳት), X37 (19:1 መላእክት) e X38 (20:1 አስማቲሆሙ), separadores que a transcrição pôs dentro da palavra e o impresso não tem; X40 (21:2 ወግሩም, a transcrição tinha ፉ) e X39 (21:3 ኅቡረ, a transcrição tinha ኅብረ). Em 21:3 o impresso traz ከዋክከተ, erro tipográfico: fica a forma recebida ከዋክብተ, com registro em cap21/retificacoes-transcricao.json. O capítulo 21 foi relido inteiro a 6,5x. verificar.py: 1060 versículos, 126 trocas, 0 erros.
- Análise em capNN/analise.md, com cerca de sessenta verbetes de Leslau abertos em imagem. Primeiro português antes do apoio (primeiro-rascunho.json); depois de Knibb mudaram 18:7 (plural, depois revertido pelo leitor), 18:13 e 21:3 e 21:7 (marcas [?] retiradas com verbete) e 19:1-2 (fazer errar, pela família de ስሕተ).
- Leitor independente (Fable 5.2): 30 propostas em capNN/leitor-independente.md, conferidas uma a uma (leitor-decisoes.json): 25 aceitas, 3 em parte, 2 só em nota. Achados de consulta: ፔካ tem verbete (pekā I, white marble, alabaster, antimony, p.413/PDF465) e አኪስት também (ʾakist, springs (of water), p.16/PDF68, com a remissão de *kys junto de kaysi, serpent, p.301/PDF353); a primeira busca parou na página anterior, como na L089. ተአዛዚ é commanded, ordered (p.53/PDF105): encarregado ficou sem [?]. ሐፅ é singular (p.247/PDF299). Mudaram o texto: 17:3 flecha; 18:7 do lado do oriente, porém, [um]; o sufixo que antecipa o nome em 18:1, 18:3, 18:4, 18:8, 18:11, 18:14, 19:1 e 21:9; 19:1 como [a] deuses; 20:2 o do estrondo e o do tremor; 20:7 serpentes [?]; 21:7 o seu limite (o ወ é da raiz), não pude olhar e a sua fonte [?]; arde e chameja; anjos santos (መላእክት ፡ ቅዱሳን) ao lado de santos anjos (20:1). Fora do lote, por consistência: 14:9 tomaram-me (ወነሥኡኒ, como 17:1 e 17:4) e 14:5 foi contado (ተነግረ, F80).
- Dúvidas [?]: 18:8 peka (geez-18-8); 20:7 serpentes (geez-20-7); 21:6 a miríade da eternidade (geez-21-6); 21:7 a sua fonte (geez-21-7). Abertas em REVISAO-PENDENTE.
- Nomes novos pela regra única: Urel (Uriel no leitor), Raguel e Saraqael. Reutilizados: Henok, Egziabher, Rufael, Mikael, Gabrel, Kirubel.
- Leitor do livro (F45): nomes/enoque-geez.tsv com Urel, Raguel e Saraqael; gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante.
- Arquivos: enoque-14.md e enoque-17.md a enoque-21.md; _trabalho/cap14 (dados) e cap17 a cap21; scripts/trocas.py; fonte/henoch-018 a 021; verificacao.txt; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md.
- Pendências: as quatro dúvidas; aprovação de Walber dos nomes e termos propostos. Próxima: lote 5, capítulos 22 a 26 (uma troca F37 já localizada no impresso: 22:3 ጊዜ).

## 11/12/2026: 1 Enoque em ge'ez, capítulos 22 a 26 (etapa 7, lote 5)

- Fonte: _trabalho/fonte/henoch-022.txt a henoch-026.txt, 37 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 14-17 / PDF 20-23; letras duvidosas ampliadas a 8x e 16x (ሩ de እምሩጸቱ e ሩጸተ, 23:2 e 23:4; ቡ de ወስቡሕ; ፁ de አዕፁቅ). Aparato p. 8-9 / PDF 124-125: todas as variantes entraram nas notas.
- Trocas F37: X41 (22:3 ጊዜ, a transcrição separava ጊ ፡ ዜ), X42 (24:2 ወስቡሕ, a transcrição tinha ብ), X43 (26:1 አዕፁቅ, a transcrição tinha ፅ) e X44 (26:3, ። no fim do versículo). verificar.py: 1060 versículos, 130 trocas, 0 erros.
- Análise em capNN/analise.md, com cerca de cinquenta verbetes de Leslau abertos em imagem. Três verbetes principais não foram localizados e ficaram citados pela remissão ou pelo índice inglês: ቈላ, vale (índice p.755/PDF807); ሩጸት, corrida (roṣa, remissão a rwṣ, p.475/PDF527; índice p.733/PDF785); አትሮንስ (ʾatrons, remissão a ʾatronos, p.47/PDF99).
- Primeiro português antes do apoio (primeiro-rascunho.json). Depois de Knibb mudaram 22:2 (treva, singular), 24:2 e 26:2 (ሰሜን: de norte para sul [?], pelo Leslau, samen, south, north, p.503/PDF555, e pelo desenho de 18:6) e 26:4 (erro de leitura meu: ካልእ ፡ ደብር é o sujeito, outro monte).
- Leitor independente (Fable 5.2): 25 propostas em capNN/leitor-independente.md, conferidas uma a uma (leitor-decisoes.json): 20 aceitas, 5 em parte. Mudaram o texto: 22:12 e assim (o ወ de ወከመዝ tinha caído); 22:11 até o tempo do dia grande (o አመ tinha caído) e sobre este tormento (ዲበ); ነፍሶሙ, singular, a alma deles, em 22:3, 22:9, 22:11, 22:12 e 22:13, e só ነፍሳቲሆሙ as almas deles; 22:13 não será morta (ኢትትቀተል, feminino singular); 22:9 para que separem o espírito deles; 22:7 que sai, no imperfeito; 22:4 esses lugares (እሙንቱ); 23:4 Isto que viste, a corrida que [é] para o lado do ocidente; 24:2 para o lado dele e sendo diverso; 24:3 como assento de trono [?]; 25:6 para ele [?] fragrância, em cada um dos ossos deles (volta ao primeiro rascunho); 26:5 vales dele [?] (ቈላቱ). Notas: lema e em 25:6 (conferido a 14x); forma de D em 24:4 ainda não lida; ወፍሬሆኒ com ሆ em 24:5; linhas do aparato e do impresso pela contagem do aplinha. O arquivo do leitor do capítulo 23 saiu com o cabeçalho da tabela faltando; o conteúdo foi lido e decidido assim.
- Dúvidas [?]: 22:2 como liso que rola; 22:12 desde antes do mundo; 23:2 assim mesmo; 23:4 todos os luzeiros; 24:2 e 26:2 sul (ሰሜን); 24:3 assento de trono; 24:4 jamais me exalou; 25:6 para ele; 25:7 que lhes deem; 26:5 vales dele. Abertas em REVISAO-PENDENTE (geez-22-2 a geez-26-5).
- Nome novo pela regra única: Qayal (ቃየል, Caim no leitor); em Jubileus o nome é Qayan (ቃየን). Reutilizados: Rufael, Abel, Raguel, Mikael, Henok. Trocadilho registrado em 24:5: አዳም, agradável, e Adão na mesma página do Leslau (p.7/PDF59).
- Leitor do livro (F45): nomes/enoque-geez.tsv com Qayal; gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante (26 capítulos, 214 unidades).
- Arquivos: enoque-22.md a enoque-26.md; _trabalho/cap22 a cap26; scripts/trocas.py; fonte/henoch-022, 024 e 026; verificacao.txt; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.
- Pendências: as onze dúvidas; aprovação de Walber dos nomes e termos propostos. Próxima: lote 6, capítulos 27 a 31.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 27 a 31 (etapa 7, lote 6)

- Fonte: _trabalho/fonte/henoch-027.txt a henoch-031.txt, 15 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 17-18 / PDF 23-24; ampliados ዐረብ (28:2), ዘሰኪኖን (30:2), ኔቄጥሮ (31:1) e ይኔይስ (31:3, a 9x). Aparato p. 9-10 / PDF 125-126 (o do cap. 31 está nas linhas 1 a 5 da p. 10): todas as variantes entraram nas notas.
- Troca F37: X45 (30:1, ። no fim do versículo, onde a transcrição tinha ፡), com cap30/retificacoes-transcricao.json. verificar.py: 1060 versículos, 131 trocas, 0 erros.
- Análise em capNN/analise.md, com cerca de quarenta verbetes de Leslau abertos em imagem, entre eles os nomes de plantas e perfumes: incenso, mirra, lentisco, canela, néctar, estoraque, gálbano, aloés, amêndoa (p.10, 62, 282, 290, 291, 401, 434, 495, 496, 514). Busca na camada de texto do Leslau para achar as páginas; cada verbete citado foi aberto em imagem. መድበራ não tem verbete (p.121-122/PDF173-174).
- Primeiro português antes do apoio (primeiro-rascunho.json). Depois de Knibb mudaram 27:3 (saiu o [?] de misericordiosos), 29:2 (sairam os [?] de árvores do julgamento e vasos: qʷasqʷas, vaso, p.446/PDF498; ፈድፋደ ficou sobretudo, como em 25:2) e 30:1, 30:3 e 31:2 (acima virou sobre, como ላዕለ e ዲበ no resto do livro).
- Leitor independente (Fable 5.2): 11 propostas em capNN/leitor-independente.md, conferidas uma a uma (leitor-decisoes.json): 7 aceitas, 3 em parte, 1 rejeitada (በከመ continua conforme ou como segundo o contexto). Mudaram o texto: 28:2 E, porém (F51); 27:1 entre eles; 29:1 daquele monte; 30:1 sobre estas; 30:3 os que [estão]. Mudaram as notas: DE ዘስሒን (29:2), AB ወከልበኔባ e os lemas com ጽ (31:1). Em 28:2 o sobre ele ficou, pelo Leslau, ba-lāʿlu upon it, at its top (p.304/PDF356).
- Dúvidas [?]: nenhuma neste lote. A forma estranha ዕፀወ ፡ ኵነኔ, árvores do julgamento, num lugar de perfumes, ficou literal com nota.
- Nomes novos pela regra única: Urael (ኡራኤል, Uriel no leitor; o mesmo anjo é Urel, ኡርኤል, em 19:1 e 20:2) e Madbara (መድበራ, deserto no leitor), propostos no glossário.
- Numeração: o cap. 28 tem 2 versículos pela margem de Dillmann; o aparato e Knibb abrem um 28:3 em ያስተርኢ. Nota no capítulo.
- Leitor do livro (F45): nomes/enoque-geez.tsv com Urael e Madbara; gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante (31 capítulos, 229 unidades).
- Arquivos: enoque-27.md a enoque-31.md; _trabalho/cap27 a cap31; cap30/retificacoes-transcricao.json; scripts/trocas.py; fonte/henoch-030; verificacao.txt; GLOSSARIO.md; PROGRESSO.md; leitores HTML.
- Pendências: aprovação de Walber dos nomes Urael e Madbara e dos termos propostos. Próxima: lote 7, capítulos 32 a 36.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 32 a 36 (etapa 7, lote 7)

- Fonte: _trabalho/fonte/henoch-032.txt a henoch-036.txt, 18 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 18-20 / PDF 24-26, a 3,2x; ampliados ካሐካሐቲሆሙ (10x), አድባር (9x), ጽራእ (14x), ወኈለቁ e በኍልቆሙ (16x), ወጸሐፎ (10x) e የኀልፉ (9x). Aparato p. 10 / PDF 126, linhas 6 a 26 do corpo: todas as variantes entraram nas notas; o lema b de 32:3 (DE ከሐከሐቲሆሙ, com ከ) foi lido a 14x.
- Trocas F37: X46 (32:2, አድባ ፡ ር na transcrição, አድባር no impresso) e X47 (36:3, separador depois de ፩, achado pelo leitor e conferido a 10x), com cap32 e cap36/retificacoes-transcricao.json. verificar.py: 1060 versículos, 133 trocas, 0 erros. Sem troca: ጽራእ (32:4), em que ራ e ሬ não se distinguem no tipo, e a marca no alto de የኀልፉ (36:3); ficaram as formas recebidas, com nota.
- Análise em capNN/analise.md, com cerca de quarenta verbetes de Leslau abertos em imagem (entre eles nardo, pimenta, alfarrobeira, frio, granizo, neve, geada, portas, saída, mês, posição, sinal). As páginas foram achadas pela camada de texto, pelo sentido inglês, e cada uma foi aberta antes de citar.
- Primeiro português antes do apoio (primeiro-rascunho.json). Knibb (PDF 14-16 do apoio) não mostrou omissão; as diferenças de interpretação estão nas notas (32:3 Trees of Wisdom; 33:3 counted; 34:2 a ordem de neve e geada; 36:4 his creatures).
- Leitor independente (Fable 5.2): 11 propostas em capNN/leitor-independente.md, conferidas uma a uma (leitor-decisoes.json): 10 aceitas, 1 em parte (ስቡሕ fica glorificado no louvor e glorioso no aspecto, registrado no glossário). Mudaram o texto: 32:2 da cabeça deles; 32:4 muito belo; 33:3 toda a saída delas e o tempo delas; 34:2 pelo lado do norte. Mudaram as notas: ገጾም com ም (33:1), o lema ለእግዚአ e a sigla e de 36:4, as linhas do aparato do cap. 36, e a troca X47.
- Dúvidas [?]: 2, as duas em 33:3 (ወኈለቁ, terceira plural onde o contexto pede eu; ደርግ, conjunção ou posição), em REVISAO-PENDENTE (geez-33-3 e geez-33-3b).
- Nome novo pela regra única: Zutel (ዙጥኤል, Zotiel no leitor). Ertra (o mar Eritreu) segue a forma de Jubileus 8:21.
- Leitor do livro (F45): nomes/enoque-geez.tsv com Zutel e Ertra; gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante (36 capítulos, 247 unidades, 31 marcas de dúvida).
- Arquivos: enoque-32.md a enoque-36.md; _trabalho/cap32 a cap36; scripts/trocas.py; fonte/henoch-032 e 036; verificacao.txt; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.
- Etapa 7 concluída: capítulos 2 a 36 em sete lotes. Pendências: as dúvidas [?] do livro e a aprovação de Walber dos nomes e termos propostos. Próxima: etapa 8, capítulos 37 a 71 (Parábolas), em sessão nova.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 37 a 41 (etapa 8, lote 1)

- Fonte: _trabalho/fonte/henoch-037.txt a henoch-041.txt, 44 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 20-23 / PDF 26-29, a 3x, com as letras duvidosas ampliadas de 6x a 12x. Aparato p. 10-12 / PDF 126-128: todas as variantes entraram nas notas. Os títulos ክፍል não entram no texto. As linhas do impresso de 37 a 39 nas análises foram acertadas pelo leitor independente.
- Trocas F37: X48 a X55 na conferência e X56 (41:4, የኅድር na transcrição, የኀድር no impresso, achada pelo leitor), com cap37, cap38, cap39 e cap41/retificacoes-transcricao.json. verificar.py: 1060 versículos, 142 trocas, 0 erros.
- Análise em capNN/analise.md, com a cobertura das palavras conferida por script e cerca de quarenta e cinco verbetes de Leslau abertos em imagem antes de citar.
- Primeiro português antes do apoio (primeiro-rascunho.json). Knibb (PDF 16-19 do apoio) não mostrou omissão; as diferenças de interpretação estão nas notas (38:2 weighed; 39:3 clouds; 39:7 a leitura de CE; 40:7 Satans; 41:9 judge).
- Leitor independente (Fable 5.2, em dois agentes, 37-39 e 40-41, depois de um primeiro que travou sem gravar): 22 propostas em capNN/leitor-independente.md, conferidas uma a uma (leitor-decisoes.json): 21 aceitas, 1 rejeitada (39:14, rosto; ገጽ fica face nas expressões de presença e rosto quando é o rosto de Henok, como em 14:24). Mudaram o texto: 37:3 [a]os últimos; 38:1 pelo pecado deles; 39:5 na terra; 41:1 são pesados (tadalwa, Leslau p.132/PDF184). Mudaram as notas: lemas do aparato C መንፈሳተ (39:12), AE አእላፋት (40:1), D መባርቅተ e ነፋሳተ (41:3), E ዘኀደሩ (41:5), C ወእምድኅረ e CD ይኔጽሮ (41:7), todos relidos em imagem; linhas do aparato em 37, 40 e 41.
- Dúvidas [?]: 4 (37:3 sintaxe; 37:4 ኢተውህበኒ; 41:3 o pó da terra; 41:5 ብዑል), em REVISAO-PENDENTE (geez-37-3, geez-37-4, geez-41-3, geez-41-5). Três dúvidas de leitura do aparato fecharam com a releitura.
- Nome novo pela regra única: Fanuel (ፋኑኤል). Yared, Malalel, Qaynan, Henos, Set e Adam seguem Jubileus 4. Pergunta F95 (o título ወልደ ፡ ሰብእ) enviada à sessão que coordena; o capítulo 46 espera a resposta.
- Leitor do livro (F45): nomes/enoque-geez.tsv com os sete nomes; gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante.
- Arquivos: enoque-37.md a enoque-41.md; _trabalho/cap37 a cap41; scripts/trocas.py; fonte/henoch-037, 038, 039 e 041; verificacao.txt; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 42 a 46 (etapa 8, lote 2)

- Fonte: _trabalho/fonte/henoch-042.txt a henoch-046.txt, 22 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 23-25 / PDF 29-31, a 3x, com as letras duvidosas ampliadas de 6x a 8x. Aparato p. 12-13 / PDF 128-129: todas as variantes entraram nas notas.
- Trocas F37: X57 (45) na conferência e X60 (43:4, የኅድሩ na transcrição, የኀድሩ no impresso, achada pelo leitor e conferida a 7x), com cap43 e cap45/retificacoes-transcricao.json.
- Análise em capNN/analise.md, com a cobertura das palavras conferida por script; verbetes de Leslau abertos em imagem antes de citar. O número do título ክፍል nas análises de 37 a 49 estava errado (capítulo menos cinco) e foi corrigido.
- Primeiro português antes do apoio (primeiro-rascunho.json). No 46 o texto de Knibb apareceu na tela antes do rascunho estar gravado; o arquivo registra isso.
- Leitor independente (Fable 5.2, em dois agentes, 42-44 e 45-46): 22 propostas, conferidas uma a uma (leitor-decisoes.json), todas aceitas, duas em parte. Mudanças principais: 43:2 como são pesados; 44:1 deixar [o que está] com eles [?]; 45, lemas do aparato relidos; 46:2 a ordem das relativas e de onde é ele; 46:3 e cuja porção venceu tudo.
- Dúvidas [?]: 2 (43:4 ምስለ ፡ ዘዚአሆሙ; 44:1 ኀዲገ ፡ ምስሌሆሙ), em REVISAO-PENDENTE (geez-43-4, geez-44-1).
- Pendente: a forma portuguesa de ወልደ ፡ ሰብእ (F95), sem resposta até aqui; 46:2, 46:3 e 46:4 levam o marcador {F95}.
- Arquivos: enoque-42.md a enoque-46.md; _trabalho/cap42 a cap46; scripts/trocas.py; fonte/henoch-043 e 045; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 47 a 51 (etapa 8, lote 3)

- Fonte: _trabalho/fonte/henoch-047.txt a henoch-051.txt, 28 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 26-28 / PDF 32-34, a 3x, com as letras duvidosas ampliadas de 7x a 8x. Aparato p. 13 / PDF 129, linhas 10 a 32: todas as variantes entraram nas notas.
- Trocas F37: X58 (50:1, መዋዕ por መዋዕል) e X59 (51:4, ያንፈርዕፅ por ያንፈርዕፁ), com cap50 e cap51/retificacoes-transcricao.json. verificar.py: 1060 versículos, 146 trocas, 0 erros.
- Análise e primeiro português antes do apoio, como no lote 2.
- Leitor independente (Fable 5.2, em dois agentes, 47-49 e 50-51): 33 propostas, conferidas uma a uma, todas aceitas, duas em parte. Mudanças principais: 48:1 e não é contada, as moradas deles; 48:7 o odiaram e o desprezaram, este mundo de injustiça; 48:8 que a possuem, a terra seca; 48:10 o negaram, o Senhor dos espíritos; 50:1 reviravolta; 51:3 lhe deu [isso]; 51:4 os montes dançarão; linhas do aparato citadas uma adiante, corrigidas.
- Dúvida [?]: 1 (48:7 ወፈቃዴ), em REVISAO-PENDENTE (geez-48-7). Vírgula dupla em 48:7 e 48:8, deixada por um script de correção, retirada.
- Pendente: 48:2 leva o marcador {F95}.
- Arquivos: enoque-47.md a enoque-51.md; _trabalho/cap47 a cap51; scripts/trocas.py; fonte/henoch-050 e 051; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 52 a 56 (etapa 8, lote 4)

- Fonte: _trabalho/fonte/henoch-052.txt a henoch-056.txt, 38 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 28-31 / PDF 34-37, a 3x, com as letras duvidosas ampliadas de 7x a 12x. Aparato p. 14-15 / PDF 130, linhas 1 a 33, e PDF 131, linhas 1 a 6: todas as variantes entraram nas notas.
- Trocas F37: X61 (53:4, ለመአከ por ለመልአከ), X62 (53:7, እም ፡ ጻማ por እምጻማ), X63 (54:4, እብ por እብል), X64 (56:2, የሐውፉ por የሐውሩ), X65 (56:3, ፩፩ ፡ ለኅሩያነ por ፩፩ለኅሩያነ), X66 (56:8, ሲኦ ፡ ል por ሲኦል), com cap53, cap54 e cap56/retificacoes-transcricao.json. verificar.py: 1060 versículos, 152 trocas, 0 erros.
- Análise em capNN/analise.md, com a cobertura das palavras conferida por script e cerca de cinquenta e cinco verbetes de Leslau abertos em imagem antes de citar (metais, armas, animais, ሀለወ com imperfeito e com sufixo).
- Primeiro português antes do apoio (primeiro-rascunho.json). Knibb (PDF 21-24 do apoio) não mostrou omissão. Duas mudanças depois da leitura: 52:2 cobre sem [?] (ṣariq, moeda de latão; no tigrínia, de cobre); 52:4 se fortaleça, que o leitor independente desfez (ver abaixo).
- Leitor independente (Fable 5.2, em dois agentes, 52-54 e 55-56): 28 propostas, conferidas uma a uma (leitor-decisoes.json): 27 aceitas, quatro delas em parte, e 1 rejeitada (52:8, D ልብሳ, confirmado a 6x). Lemas do aparato relidos de 5x a 16x: 52:8 ABC ወኢልብሰ; 53:3 ABC ወያስተዴልዉ; 53:4 D ያስተዴልወሙ; 54:4 AE መዓሥራተ; 54:5 C አዘዞ; 54:9 AE ወይደመስሱ; 55:4 C በየማነ; 56:6 E omite a partir de ዚአሆሙ. No texto: e nem (52:7, 52:8, 56:7); desencaminharam-nos (54:6); as [coisas] ocultas do céu (52:2); 52:4 volta a para que ele mande [?], porque የአዝዝ cabe em አዘዘ depois de ከመ, e a leitura de Knibb vai na nota; ዘየሐውር ፡ ምስሌየ fica que ia comigo, também em 46:2.
- Dúvidas [?]: 2 (52:4 የአዝዝ; 53:2 ይትቀወሙ), em REVISAO-PENDENTE (geez-52-4, geez-53-2).
- Nomes novos pela regra única: Parte (ጳርቴ) e Med (ሜድ), em 56:5.
- Leitor do livro (F45): nomes/enoque-geez.tsv com Parte e Med; gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante.
- Arquivos: enoque-52.md a enoque-56.md e enoque-46.md; _trabalho/cap52 a cap56 e cap46; scripts/trocas.py; fonte/henoch-053, 054 e 056; verificacao.txt; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 57 a 61 (etapa 8, lote 5)

- Fonte: _trabalho/fonte/henoch-057.txt a henoch-061.txt, 50 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, p. 31-36 / PDF 37-42, a 5x, com as letras duvidosas ampliadas de 8x a 10x. Aparato p. 15-17 / PDF 131, linhas 8 a 31, PDF 132, linhas 1 a 33, e PDF 133, linhas 1 a 4: todas as variantes entraram nas notas.
- Trocas F37: X67 (58:2, ስብሕ por ስቡሕ), X68 (58:4, ወይረክብ por ወይረክቡ), X69 (60:1, ፭፻ ፡ ወበወርኅ por ፭፻ወበወርኅ), X70 (60:1, ለዑል por ለልዑል), X71 (60:20, ኅብር por ኅቡር), X72 (61:2, ሖፉ por ሖሩ), X73 (61:7, ወይጠበብ por ወይጠበቡ), X74 (61:10, ኪሩቤ por ኪሩቤል), com cap58, cap60 e cap61/retificacoes-transcricao.json. verificar.py: 1060 versículos, 160 trocas, 0 erros.
- Análise em capNN/analise.md, com a cobertura das palavras conferida por script; 99 verbetes de Leslau reunidos para o lote, os novos abertos em imagem antes de citar (waddasa, bəṣuʿ, hagʷla, qaddasa, səbbuḥ e os da tabela de apoio).
- Primeiro português antes do apoio (primeiro-rascunho.json). Knibb (apoio, 57.1 a 61.13) não mostrou omissão; as diferenças de leitura vão nas notas (60:1 ano quinhentos, contra fiftieth; 60:2 de pé, contra sitting; 60:6 juramento e inquirição; 60:19 a luz; 61:7 antes da palavra). Mudança depois da leitura: 61:8 pesará [?], com o Escolhido por sujeito.
- Leitor independente (Fable 5.2, em dois agentes, 57-59 e 61, e 60): 42 propostas, conferidas uma a uma (leitor-decisoes.json): 37 aceitas e 5 em parte, todas estas no 60 (o texto fica e a nota dá a outra leitura). Lemas do aparato relidos de 9x a 12x: 59:2 B ነጐድጓደ, CE አስተርአየኒ; 60:4 E ተንሣእኩ; 60:7 e 60:12 ACD/AD ወይትካፈሉ; 60:12 BCD ይትኈለቍ; 60:15 E ቃሎ ፡ ይሁብ; 60:20 BC መንፈሰ; 60:22 D እመካነ; 61:1 AE ለእልክቱ; 61:2 lema ሖሩ (também em retificacoes, X72); 61:6 E ትእዛዝ; 61:9 E ኅብእት; 61:10 ወኀይለ e os códices com አፍኒን; 61:11 C ወይቤሉ; 61:13 D ግብሮ. No texto: 60:3 e caí, sem [?], porque ወደቁ é a primeira pessoa com o ክ assimilado ao ቅ (Dillmann, Ethiopic Grammar §102, p.206/PDF243, já aberta para Jubileus 1:6, L043; como 14:14); sufixos que antecipam o nome (o flagelo dele, de Egziabher; o nome dele, do Senhor dos espíritos; o fez sentar, ao Escolhido); 59:1 e os luzeiros, acusativo; 59:3 apareceram, como o glossário; 61:7 no futuro; 61:12 tudo [o que é] de carne.
- Dúvidas [?]: 6 (59:2 ይደቅቅ; 60:12 ይደሉ; 60:18 ኀደገ; 61:7 መቅድመ ፡ ቃል; 61:8 ይደሉ; 61:10 አጋእዝት), em REVISAO-PENDENTE (geez-59-2, geez-60-12, geez-60-18, geez-61-7, geez-61-8, geez-61-10).
- Nomes novos pela regra única: Lewatan (ሌዋታን), Behemot (ብሔሞት), Dendayn (ዴንዳይን), Dedak (ደደክ), Surafel (ሱራፌል), Ofnin (ኦፍኒን). Em 60:10, ወልደ ፡ ሰብእ é o vocativo do anjo ao vidente e ficou filho do homem, em minúsculas; a F95 trata o título, e a grafia espera a confirmação de Walber.
- Leitor do livro (F45): nomes/enoque-geez.tsv com os seis nomes; gerados enoque-leitura-fluida.html, enoque-leitura.html e a estante (61 capítulos, 429 versículos, 46 marcas de dúvida).
- Arquivos: enoque-57.md a enoque-61.md; _trabalho/cap57 a cap61; scripts/trocas.py; fonte/henoch-058, 060 e 061; verificacao.txt; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.
- Pendências: as seis dúvidas; a grafia de 60:10; aprovação de Walber dos nomes e termos propostos. Fora do lote: 33:3 ወኈለቁ, aberto como [?] (contaram), pode ser a primeira pessoa pela mesma regra do §102 (ቍ com ኩ); fica para a revisão. Próxima: lote 6, capítulos 62 a 66.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 62 a 66 (etapa 8, lote 6)

- Fonte: _trabalho/fonte/henoch-062.txt a henoch-066.txt, 45 versículos, conferidos palavra por palavra na imagem de Dillmann 1851, PDF 42 a 46, a 4x e 5x, com as letras duvidosas ampliadas. Aparato p. 17-18 / PDF 133, linhas 5 a 34, e PDF 134, linhas 1 a 19: as 74 variantes entraram nas notas.
- Trocas F37: X75 (62:2, ኃጥኣነ com ኣ) e X76 (62:5, ወይደነግፁ no plural), com cap62/retificacoes-transcricao.json. No mesmo trocas.py ficaram já as trocas do lote 7 (X77 a X82, capítulos 68, 69 e 71), com os seus retificacoes-transcricao.json e as fontes henoch-068, 069 e 071. verificar.py: 1060 versículos, 168 trocas, 0 erros.
- Análise em capNN/analise.md; primeiro português antes do apoio (primeiro-rascunho.json); Knibb (apoio) não mostrou omissão, e as diferenças de leitura vão nas notas.
- Leitor independente (Fable 5.2, dois agentes): 30 propostas, conferidas uma a uma no impresso e no aparato (leitor-decisoes.json): 23 aceitas, 3 aceitas em parte ou só em nota, 4 recusadas com o motivo. Mudanças no texto: 62:4 na boca do ventre; 62:11 porque os oprimiram, aos filhos dele e aos escolhidos dele; 62:13 de agora em diante; 63:1 o pecado deles; 63:3 não há número; 63:7-9 o feito, a obra, a nossa obra, no singular; 63:8 para confessarmos; 63:9 da face dele, sem diante; 65:6 [a] imagem fundida; 65:7 vem a ser; 65:11 conhece; 65:12 e o firmou, o teu nome, e a firmou, a tua descendência; 66:2 guardassem; o que [é] oculto em 62:6, 64:2 e 65:11. Lemas do aparato acertados: 62:1 (depois de ወለአዚዛን), 62:4 (o primeiro ወሊድ), 62:16 (o aparato a põe sob o 15), 63:3 (o primeiro አልቦ), 65:6 (o segundo ወኵሎ ፡ ኀይሎሙ), 66:1 (D ዘመቅሠፍተ, relido a 9x).
- Fora do lote: 54:6 passou de desencaminharam-nos a fizeram-nos errar, porque o glossário fixa fazer errar para አስሐተ (19:1); enoque-54.md montado de novo.
- Dúvidas [?]: 4 (63:10 ክበድ; 65:6 ኅብራት; 65:8 ይበድር; 65:10 አውራኅ), em REVISAO-PENDENTE (geez-63-10, geez-65-6, geez-65-8, geez-65-10).
- Títulos: 62:5 Filho da Mulher (F97); 62:7, 62:9, 62:14 e 63:11 Filho do Homem (F96). Nome novo: Noh (ኖኅ). A tabela do leitor recebeu também Saytan (ሰይጣን), que faltava desde o capítulo 53.
- Arquivos: enoque-62.md a enoque-66.md e enoque-54.md; _trabalho/cap62 a cap66; scripts/trocas.py; fontes; verificacao.txt; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.
- Pendências: as quatro dúvidas; aprovação de Walber dos termos propostos. Próxima: lote 7, capítulos 67 a 71.

## 11/12/2026: 1 Enoque em ge'ez, capítulos 67 a 71 (etapa 8, lote 7)

- Fonte: Dillmann 1851, capítulos 67 a 71, conferidos na imagem (PDF 46 a 51) a 4x e 5x, com as letras duvidosas ampliadas. Aparato p. 19-21 / PDF 135 a 137: as 153 variantes entraram nas notas (an8.py, erros 0).
- Trocas F37: X77 a X82 (68:1, 69, 71:6), já no commit do lote 6, com os retificacoes-transcricao.json. Em cap71, o passo do aparato da X81 foi corrigido: A traz ፩, e não ፸ (relido a 12x).
- Análise em capNN/analise.md; primeiro português antes do apoio; Knibb sem omissão nossa. A diferença de 67:3 (not put them to the test) é o acréscimo ኢይመክር de AE, que Dillmann não tem; vai na nota.
- Verbos do glossário: አስሐተ ficou fazer errar em todo o lote (67:6, 67:7, 69:4-6, 69:27), como em 19:1, 54:6 e 64:2; አምነ sem objeto ficou confessar em 69:24 (como 63:5-8); አማሰነ ficou corromper em 69:27.
- Conferência das citações em ge'ez das notas contra a fonte, por script, antes do leitor: cerca de 50 correções (ወ que faltava, letras trocadas).
- Leitor independente (Fable 5.2, três agentes): 37 propostas, conferidas no impresso, no aparato e no glossário (leitor-decisoes.json): 33 aceitas, 1 em parte, 3 só em nota, nenhuma recusada. Mudanças no texto: 67:2 virá dela; 67:3 na face, e o ponto e vírgula no lugar do ፤; 67:8 para que sejam julgados [na] carne deles; 67:11 há para elas mudança; 68:1 o sinal, do livro da parábola; 68:2 do julgamento dos anjos; 68:3 sobre ela; 68:4 quando se pôs de pé; 68:5 o julgamento que [é] oculto; 69:2 e o segundo dele; 69:3 do governante de cem deles (singular); 69:17 vêm belas, para os vivos, águas; 69:23 [da] luz dele; 69:25 os cursos deles não se corrompem; 69:27 corromperá; nomes novos com o ge'ez entre parênteses na primeira ocorrência, como em 6:7; Tabaet passou a Tabat; 70:3 no meio deles; 71:1 subiu; 71:4 dos luzeiros; 71:5 pedra de neve (o glossário fixa neve para አስሐትያ; o Leslau dá cristal, em nota); 71:6 aquela casa, [de] fogo, porque ቤት não está em construto.
- Dúvidas [?]: 2 (69:11 ይበልዐኒ; 69:22 ኅብራት), em REVISAO-PENDENTE (geez-69-11, geez-69-22).
- Títulos: 69:26, 69:27, 69:29 e 71:14 Filho do Homem (F95, F96); a nota de 69:29 dá o literal filho de homem, de varão; a de 71:14 registra que o ge'ez não tem artigo. F98 registrada: 60:10 fica filho do homem em minúsculas, e a nota de 60:10 diz que Walber confirmou.
- Nomes novos (26): os anjos de 69:2, os cinco chefes de 69:4-12, Kesbel, Beqa, Aka, Tabat e Hewan (Eva). Glossário e tabela do leitor atualizados.
- Arquivos: enoque-67.md a enoque-71.md e enoque-60.md; _trabalho/cap67 a cap71 e cap60/dados.json; DECISOES.md (F98); GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.
- Pendências: as duas dúvidas; aprovação de Walber dos termos propostos. Etapa 8 encerrada com este lote.

## 12/12/2026: 1 Enoque em ge'ez, capítulos 72 a 74 (etapa 9, lote 1)

- Fonte: Dillmann 1851, capítulos 72 a 74, conferidos na imagem: PDF 52 a 54 e PDF 67 a 69 (impressas 46 a 51). As páginas PDF 55 a 66 são digitalizações repetidas ou ruins; o texto passa da p. 48 (PDF 54) para a p. 49 (PDF 67), e daí a página impressa é o PDF menos 18. Conferência palavra por palavra por um leitor (conf72.md), com as diferenças reabertas por mim a 4x e os numerais ፷ e ፰ comparados a 10x.
- Trocas F37: X83 a X102 (20), registradas em trocas.py e em cap72 a cap74/retificacoes-transcricao.json: numerais (72:3, 72:6, 72:12, 72:14, 72:26, 74:12, 74:14), letras (72:26 ወመዓልት, 72:32 ወረቡዐ, 74:7 ሰቡዐ, 74:16 ሕፀፁ) e separadores. cortar.py e verificar.py: 1060 versículos, 188 trocas, 0 erros.
- Aparato: p. 21-23 / PDF 137 a 139; as 120 variantes entraram nas notas (an9.py, erros 0).
- Análise em capNN/analise.md; primeiro português antes do apoio; Knibb sem omissão nossa. Diferenças de leitura de Knibb em nota: 73:2 (segue AE, o sol), 73:7-8 (seis e sete), 74:9 e o fim de 74:14.
- Leitor independente (Fable 5.2, dois agentes): 40 propostas, conferidas no impresso e no aparato (leitor-decisoes.json). Mudanças no texto: 72:3 o guia delas, das estrelas, e à direita dela e à esquerda dela, daquela porta; 72:4 o luzeiro que é grande; 72:5 e ilumina; 72:22 dez partes exatamente; 72:25 no oriente na primeira porta; 72:33 o comprimento dela, do dia; 72:34 noite mais que noite; 72:36 que se chama; 73:7 a metade da porção e a metade dela; 74:6 e nele; 74:9 ordenação; 74:12 e 74:17 em justiça; 74:14 para ela só e [?]; 74:16 de oito anos. Notas do aparato corrigidas em 72:14, 72:18, 72:26, 72:28, 72:32, 73:3, 73:6, 73:7, 74:10, 74:13 e 74:15.
- Coerência: 74:9 tinha ሥርዐት como ordem, contra ordenação em 63:6; igualado.
- Dúvidas [?]: 3 (72:35 ለእንተ ፡ ፷ይገብእ; 73:5 ፯እደ ፡ ፩; 74:14 a última frase), em REVISAO-PENDENTE (geez-72-35b, geez-73-05, geez-74-14). Resolvidas na imagem: geez-72-35, geez-74-01, geez-74-07.
- Nomes: nenhum novo (Urel já está no glossário).
- Arquivos: enoque-72.md a enoque-74.md; _trabalho/cap72 a cap74; fonte/henoch-072 a 074; scripts/trocas.py; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.
- Pendências: as três dúvidas; aprovação de Walber dos termos propostos.

## 12/12/2026: 1 Enoque em ge'ez, capítulos 75 a 78 (etapa 9, lote 2)

- Fonte: Dillmann 1851, capítulos 75 a 78, conferidos na imagem: PDF 69 a 73 (impressas 51 a 55). Aparato: PDF 139 a 141 (impressas 23 a 25); as 111 variantes entraram nas notas (an10.py, erros 0).
- Trocas F37: X103 a X112 (10), registradas em trocas.py e em cap75 a cap78/retificacoes-transcricao.json: o numeral ፷ de 75:2, o ሩ de የኀድሩ em 76:4, separadores e o distributivo colado aos algarismos em 78.
- Análise em capNN/analise.md; primeiro português antes do apoio (primeiro-rascunho.json); Knibb sem omissão nossa. Diferenças de Knibb em nota: 75:1 dezenas de milhares, 75:8 (segue AE), 76:2 frente e trás, 77:5 (Knibb, do oriente), 77:7 (Knibb lê uma negação), 78:15 (o impresso tem 177, Knibb 127).
- Coerência: ሰብእ passou de os homens para os humanos em 75:2 e 77:3, como no resto do livro; os sufixos masculinos da lua ficaram dele, como em 73 e 74.
- Leitor independente (Fable 5.2, dois agentes): 32 propostas, conferidas no impresso, no aparato e no Leslau (leitor-decisoes.json). Mudanças no texto: 75:3 a quem pôs o Senhor; 75:4 os raios dela, do sol (o Leslau registra ʾəgra ḍaḥāy, raio de sol; o literal, pés, vai em nota) e que lhes são certos; 75:5 sem o e acrescentado antes de quando; 76:11 da porta do meio; 77:1 ao vento primeiro, oriental; 77:5 derrama (ይክዑ é singular); 78:2 e para a lua, quatro nomes [há] para ele: um. Leituras do aparato corrigidas em 75:3, 76:4, 76:6, 76:9, 76:11, 77:1, 77:3, 78:1, 78:2, 78:10, 78:13 e 78:17. Notas novas: ambiguidade de ወእምድኅረ ፡ እሉ ፡ ነፋሳት (76:7, 10, 12), መንገለ sem ለ (76:10), ብርሃነ acusativo (78:7), algarismo de ፯እድ (78:8), gaṣṣa samāy (75:3). Recusada: gira por em 75:9 fica (ዖደ é girar no lote).
- Dúvida [?]: 1 (77:7 ወይቤሉ ፡ መድበራ), em REVISAO-PENDENTE (geez-77-07).
- Nomes novos: Oryares e Tomas (sol), Asonya, Ebla, Benase e Era (lua), pela regra única de transliteração; no glossário e na tabela do leitor fluido.
- Arquivos: enoque-75.md a enoque-78.md; _trabalho/cap75 a cap78; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; ferramentas/leitura-fluida/nomes/enoque-geez.tsv; leitores HTML.
- Pendências: a dúvida de 77:7; aprovação de Walber dos termos e nomes propostos.

## 12/12/2026: 1 Enoque em ge'ez, capítulos 79 a 82 (etapa 9, lote 3)

- Fonte: Dillmann 1851, capítulos 79 a 82, conferidos na imagem: PDF 73, linha 20, a PDF 77, linha 19. Aparato: PDF 141, linhas 9 a 33, e PDF 142, linhas 1 a 14; as 80 variantes entraram nas notas (an11.py, erros 0).
- Trocas F37: X113 a X122 (10), registradas em trocas.py e em cap80 e cap82/retificacoes-transcricao.json; a verificação geral dá 1060 versículos, 208 trocas, 0 erros.
- Análise em capNN/analise.md; primeiro português antes do apoio (primeiro-rascunho.json); Knibb sem omissão nossa. Diferenças de Knibb em nota: 79:4 (Knibb 127, o impresso 177), 80:5 (o carro), 81:1 (Tablets, no plural), 81:3, 81:6 (regained strength), 82:7 (Host), 82:15 (southern Sun), 82:16 (calm).
- Escolhas: ሰንበታት, semanas, e ጸፍጸፍ, tábua, com a variação registrada no glossário (sábado em 10:17, pavimento em 14:10); ትዔዝዝ, te fortaleças, com as duas raízes em nota; 81:4, nenhum livro de injustiça, porque ኵሉ com o verbo negado nega.
- Leitor independente (Fable 5.2, dois agentes): 40 propostas, conferidas no impresso, no aparato e no Leslau (leitor-decisoes.json); 38 aceitas (uma em parte), 2 recusadas (80:7 e 80:8, antecedentes diferentes de ዲቤሆሙ; o plural de ይትዐፀዉ fica em nota). Mudanças no texto: ሐፀ fica diminuir (79:5); singulares refeitos (80:2 campo, 80:7 pensamento, 82:3 ouvido, 82:8 círculo, 82:19 o fruto delas, abrasado e maduro); ሜጠ fica voltar e fazer voltar (80:1, 80:2, 80:6, 80:7); 80:8 para que os destrua, a todos; F94 em 82:13, 82:14, 82:17 e 82:20 (os nomes deles, dos guias); 81:10 terminaram de falar; 82:2 às gerações.
- Aparato lido a 8x a 16x: 81:6 ACDE ወታሰምዕ, com ሰ; 82:19 A ይታልዋ, com ል; 82:20 AB ጌዳኢያል e E ጊዳኢያል (as siglas estavam trocadas); 81:8 E com ኣ.
- Correção do lote 2: a nota de 78:7 dava ብርሃነ como acusativo; o leitor do lote 3 mostrou que o -a diante de ዚአሁ é o do construto (80:2 ወዘርአ ፡ ዚአሆሙ é sujeito). A nota foi refeita e a decisão 6 do capítulo 78 revista; o texto não mudou.
- Dúvidas [?]: 3 (79:5, 80:5, 82:16), em REVISAO-PENDENTE (geez-79-05, geez-80-05, geez-82-16).
- Nomes novos: 16 em 82:13-20 (Melkel, Helemmelek, Meleyal, Narel, Adnarel, Iyasusael, Iylumiel, Melkyal, Tamaani, Berkel, Zalbesael, Heloyasef, Gedael, Keel, Heel, Asfael), pela regra única de transliteração; no glossário e na tabela do leitor fluido.
- Conferência das citações ge'ez das notas (L113): uma citação errada achada e corrigida (79:4, ታሕፃፂተ de 78:15); o restante são lemas de dicionário, variantes e a forma ዐለት do impresso.
- Arquivos: enoque-79.md a enoque-82.md, enoque-78.md (nota); _trabalho/cap78 a cap82; fonte 080 e 082; trocas.py; verificacao.txt; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; ferramentas/leitura-fluida/nomes/enoque-geez.tsv; leitores HTML (82 capítulos, 696 versículos, 59 marcas [?]).
- Pendências: as três dúvidas; aprovação de Walber dos termos e nomes propostos.

## 12/12/2026: 1 Enoque em ge'ez, etapa 9 concluída

- Capítulos 72 a 82 em três lotes (fa6f6ef, 55503b4, 32388ee): 154 versículos, 40 trocas F37 (X83 a X122), 7 marcas [?], 22 nomes novos, 112 propostas dos leitores independentes.
- Plano atualizado e republicado (etapa 9 feita, ~1 h 35; etapa 10 próxima); PLANO-ENOQUE-GEEZ.md; lições L116 a L119 em LICOES.md.
- Próxima: etapa 10, Livro dos Sonhos, capítulos 83 a 90, em sessão nova.

## 12/12/2026: estante e leitores publicados (GitHub e Vercel)

- Pedido de Walber: "commitar no github e fazer o deploy no vercel (publico) da ferramenta de leitura (incluindo a estantes)". Quatro perguntas, uma de cada vez, registradas em DECISOES.md: F99 (repositório público, contra a recomendação de privado), F100 (no site só a estante e os leitores, sem as versões de estudo), F101 (nome escrituras nos dois) e F102 (Vercel ligada ao GitHub).
- Ferramenta nova: ferramentas/leitura-fluida/publicar.mjs monta a pasta site/ com a estante (também como index.html) e os leitores de livros.json, tirando da cópia o link "Versão de estudo" e o botão "Ver no estudo". vercel.json manda a Vercel rodar o script a cada envio; site/ fica fora do git. Passo a passo em ferramentas/leitura-fluida/PUBLICAR.md. Commit ae807e6.
- Antes do envio: busca de senhas e chaves no projeto e no histórico, sem achado. Walber foi avisado de que o e-mail dos commits fica visível no repositório público e confirmou o envio.
- GitHub: https://github.com/walbercarvalho/escrituras, público, branch master, 133 commits no envio, igual ao local.
- Vercel: projeto escrituras na conta de Walber (Hobby), importado pelo Chrome dele; a verificação de identidade foi feita por ele. Endereço: https://escrituras-alpha.vercel.app (escrituras.vercel.app é de outra pessoa).
- Conferência: as sete páginas respondem 200 sem login, com o mesmo tamanho da cópia local; versão de estudo, DECISOES.md e vercel.json dão 404. No navegador: estante, clique em Jubileus, sumário sem o link do estudo, volta à estante pelo link "Estante: todos os livros"; os cinco livros abrem e voltam à estante.
- Pendências: o texto da estante ainda diz que notas, original e dúvidas ficam na versão de estudo de cada livro, que não está no site; mudar estante-modelo.html depende de Walber. A Vercel ofereceu cadastrar uma passkey na conta; ficou para ele decidir.

## 13/12/2026: 1 Enoque em ge'ez, capítulos 83 a 87 (etapa 10, lote 1)

- Fonte: Dillmann 1851, capítulos 83 a 87 (Livro dos Sonhos, primeira visão e começo da segunda), conferidos na imagem: PDF 77, linha 20, a PDF 80, linha 32. Aparato: PDF 142, linhas 16 a 32, e PDF 143, linhas 1 a 18; as 73 variantes entraram nas notas (an10a.py, erros 0).
- Trocas F37: X123 a X129 (7), registradas em trocas.py e em cap84, cap85 e cap86/retificacoes-transcricao.json. As trocas X130 a X144 do lote 2 entraram no mesmo trocas.py e na fonte de 88 a 90, para que o par fique coerente; a verificação geral dá 1060 versículos, 230 trocas, 0 erros.
- Decisões de Walber no início da etapa: F103 (ላህም boi, ሶር touro), F104 (ዝእብ lobo em 89-90; ጽዕብ hiena) e F105 (ዳቤላ macho; ሐርጌ carneiro).
- Análise em capNN/analise.md; primeiro português antes do apoio (primeiro-rascunho.json); Knibb sem omissão nossa. Mudanças ao reler contra o original em 83:11, 84:2, 84:5, 85:4-6, 86:5 e 87:3, registradas em dados.json.
- Leitor independente (Fable 5.2, dois agentes): 28 propostas, todas conferidas no impresso ou no aparato (leitor-decisoes.json); 27 aceitas, 1 em parte (86:2, lamentar-se mantido, com nota). Mudanças no texto: 83:2 e 85:3 antes de eu tomar; 84:3 e nem um, e nem uma sabedoria (F51, sem o só acrescentado); 84:5 na terra (ውስተ); 84:6 a carne [que] te provocou à ira; 85:5 e seguindo atrás dele; 85:9 dois-pontos depois de no meu sono (ሶር é nominativo); 86:5-6 por causa deles (እምኔሆሙ); 87:1 escornar um ao outro, sem reflexivo. Variantes relidas a 8x a 12x: 83:2 AE እንሥአ ፡ ለእምከ e D ይትሜሐሩ; 83:4 E ነዊኃን e D ወይትገደፉ; 84:2 BCD ምንባሪከ; 85:6 ABD ዐቢያተ; 86:1 A ይትረአይ; 86:2 AE የዐወይዉ; 86:6 D ወያድለቀልቁ. Linhas do aparato acertadas para a contagem do corpo.
- Dúvidas [?]: nenhuma neste lote.
- Termos novos: 28 no glossário (boi, touro, bezerro, novilha, cores, cavalo, elefante, camelo, jumento, curral, pasto, torre, escabelo, divindade, posição, posteridade e outros). Nome: Edna (85:3), na forma já registrada em Jubileus 4:27; na tabela do leitor fluido.
- Conferência das citações ge'ez das notas (L113): 14 fora da fonte, todas lemas de dicionário ou formas do aparato.
- Arquivos: enoque-83.md a enoque-87.md; _trabalho/cap83 a cap87; fonte 084 a 086 e 088 a 090; trocas.py; verificacao.txt; DECISOES.md; GLOSSARIO.md; PROGRESSO.md; ferramentas/leitura-fluida/nomes/enoque-geez.tsv; leitores HTML (87 capítulos, 733 versículos, 59 marcas [?]).
- Pendências: aprovação de Walber dos termos propostos; lote 2, capítulos 88 a 90.

## 13/12/2026: 1 Enoque em ge'ez, capítulos 88 a 90 (etapa 10, lote 2)

- Fonte: Dillmann 1851, capítulos 88 a 90 (fim da segunda visão: a queda das estrelas e a alegoria dos animais), conferidos na imagem: PDF 81, linha 3, a PDF 94, linha 11 (as PDF 88 e 89 repetem as 86 e 87). Aparato: PDF 143, linha 19, a PDF 147, linha 9; 248 variantes nas análises (an10b.py, erros 0), 7 entradas sem palavra-lema no corpo.
- Trocas F37: X130 a X144 (15), em cap88, cap89 e cap90/retificacoes-transcricao.json. A X131 (88:1 ወዕፁብ) foi retirada durante a preparação, porque o aparato tinha sido lido como D ወዕፁብ; o leitor independente releu o aparato a 14x, e eu confirmei a 16x: D traz ወዕፀብ, só com o traço do ብ, e o corpo traz ፁ, com o gancho próprio e o traço do ብ à parte (img/v88_l6w.png, v88_ap20w.png). A troca foi restaurada; a fonte e verificacao.txt voltaram ao estado do commit do lote 1 (1060 versículos, 230 trocas, 0 erros).
- Análise em capNN/analise.md; primeiro português antes do apoio (primeiro-rascunho.json). Depois do Knibb, conferido no Leslau em imagem: 89:39 ተክለ, em lugar de (p.573/PDF625); 89:44 ተድላ, decoro (p.132/PDF184); 90:28 ṭamʿa não serve (p.592/PDF644). Gerúndio: o sufixo marca o sujeito (89:77, 90:22).
- Citações ge'ez das notas conferidas contra a fonte do próprio capítulo (chk3.py): seis frases citadas de memória corrigidas (88:3, 89:1, 89:15, 89:29, 89:33, 89:35); restam só formas de dicionário e citações de outro capítulo.
- Leitor independente: o Fable 5.2 atingiu o limite de uso depois de gravar o capítulo 88; 89 (em duas partes) e 90 foram lidos pelo Sonnet 5.5, outro modelo, com o mesmo brief. 26 propostas, todas conferidas no impresso, no aparato ou no glossário e aceitas (leitor-decisoes.json). Mudanças: 88:1 X131 restaurada e linha do aparato; 89:9 assemelhava-se; 89:24 e estava de pé (F51) e entre elas e entre os lobos; 89:25 não as viram; 89:29 sobre o cume; 89:32 não [o] soube; 89:33 que [estavam] escurecidas; 89:39 se calaram do clamor dela, em lugar deles; 89:54 sobre elas; 89:59 as apascentem; 89:60 vo-[las]; 89:62 a 89:66 sufixos antecipados repostos (a destruição deles, a obra deles, a maior parte delas); 89:64 cada um a seu tempo; 89:77 junto dele; 90:2 vieram; 90:26 que [era] cheia. Notas: 89:10 (AE ወአጽልብተ no lugar de ወአጽዕብተ), 89:37 (duas leituras), 89:67 (omissão sem sigla). Uma dúvida do leitor sem proposta, 90:19, conferida por mim a 14x: a sigla é AB, não AE.
- Dúvidas [?]: 90:11 ይሠርፉ; 90:28 ጠምዖ e ተክሉ; 90:38 ነገር (duas vezes); quatro entradas em REVISAO-PENDENTE.
- Termos novos: 25 no glossário (pastor, servidor, arca, telhado, cercado, lago, palácio, corrente, os animais e as aves da lista de 89:10, em lugar de, decoro, mesa, atirar, espécies). ጽርሕ, ውኂዝ e ዐፀድ conferidos em imagem no Leslau (p.563/PDF615, p.611/PDF663, p.74/PDF126). Nenhum nome próprio novo.
- Arquivos: enoque-88.md a enoque-90.md; _trabalho/cap88 a cap90; scripts/trocas.py; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML (90 capítulos, 855 versículos, 64 marcas [?]).
- Pendências: aprovação de Walber dos termos propostos; etapa 11, capítulos 91 a 108.

## 14 e 15/12/2026: 1 Enoque em ge'ez, capítulos 91 a 95 (etapa 11, lote 1)

- Fonte: Dillmann 1851, capítulos 91 a 95 (começo da Epístola de Enoque e Apocalipse das Semanas), conferidos na imagem: PDF 94, linha 12, a PDF 98, linha 29. Aparato: PDF 147, linha 12, a PDF 148, linha 30; as 83 variantes entraram nas análises e nas notas.
- Trocas F37: X145 a X151 (7), em cap91, cap93, cap94 e cap95/retificacoes-transcricao.json. Na mesma preparação entraram em scripts/trocas.py as trocas dos lotes seguintes: X152 a X158 (96 a 99) e X159 a X178 (100 a 108), todas reabertas por mim nas ampliações; a X161 (102:1, ወበእማንቱ) vem da errata impressa da edição (Menda typographica, PDF 155).
- Defeito achado e corrigido em trocas.py: X166 (104:7) e X177 (108:10) tinham sido ampliadas com a palavra seguinte para ficarem únicas, mas com o contexto do versículo anterior; casavam no mesmo lugar de X165 e X176, e a fonte de 108:9 saía com ወተረክቡተረክቡ. As duas passaram a usar o contexto certo (ኃጥአን ፡ ኢትኅሥሡ e ተረክብ ፡ ያፈቅርዎ), e a função trocas() agora recusa trocas sobrepostas. cortar.py e verificar.py: 0 erros; as 34 trocas X145 a X178 mudam só a palavra prevista, cada uma no seu versículo.
- Capítulo 108 relido inteiro contra o impresso (F37: seis falhas do mesmo tipo na transcrição recebida): sem diferença nova. Em 108:3 o ነ final de በመካነ pareceu ን, mas o ነ de ነጽሮ (108:4) tem a mesma forma neste tipo; a imagem não decide e fica a forma recebida.
- 91:6: no Lexicon (col.768/PDF408, aberto em imagem) Dillmann diz que o verbo ወትትእኀዝ caiu da sua edição antes de ኵሉ. A errata impressa não traz o ponto; o texto fica com o impresso, com [?], nota e entrada em REVISAO-PENDENTE (geez-91-6). Decisão de Walber pendente.
- Análise em capNN/analise.md, com o Leslau em imagem (tabela de 189 verbetes feita por um agente) e o Lexicon de Dillmann nas palavras difíceis; primeiro português antes do apoio. Depois do Knibb, conferido no original: 93:12 bordas, 94:2 certos, 95:6 pesam (dalawa I, Leslau p.132/PDF184, aberto por mim); depois do glossário, 91:16 poderes.
- Incidente de método: a página extraída do Knibb para comparar 91 a 95 continha também 96:1 a 98:1, e eu a vi antes de escrever o português de 96 e 97. A análise desses dois capítulos foi feita no ge'ez, com o Leslau, mas o primeiro rascunho deles não é independente do Knibb; isso está dito em cap96 e cap97/primeiro-rascunho.json.
- Leitor independente (Fable 5.2): 16 propostas, todas conferidas e aceitas (leitor-decisoes.json): 93:14 E se há (F51); 94:9 fizeste-la; formas do imperfeito em 93:12, subjuntivo em 94:5 e 95:2; sufixo de ኑኃ em 93:13 e 93:14; ለ repetido em 95:6 e 95:7; 93:6 geração de geração; posição de duas variantes (91:11, 94:1); quatro cabeçalhos de análise. Em 91:9 o [?] que a nota descrevia entrou no texto.
- Dúvidas [?]: 91:6, 91:9, 91:15, 93:1; quatro entradas em REVISAO-PENDENTE.
- Termos novos: 16 no glossário (companhia, existência, blasfemos, oitava, escurecidos, escolhida, tentação, fundar, derrubar, queda, opróbrio, anátema, lançar anátema, próximo, pesar, jugo) e as variações do lote. Nenhum nome próprio novo; a tabela de nomes não muda.
- Conferências das citações ge'ez das notas: palavras fora da fonte, 16, todas lemas de dicionário; sequências com separador fora da fonte, 1, a frase do Lexicon de 91:6.
- Arquivos: enoque-91.md a enoque-95.md; _trabalho/cap91 a cap95; fonte 091 a 104, 106 e 108; scripts/trocas.py; verificacao.txt; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.
- Pendências: aprovação de Walber dos termos propostos; decisão sobre 91:6; ver se as entradas anteriores da errata impressa (PDF 155: 1:8, 7:5, 14:8, 16:3, 24:5, 33:3, 62:4, 69:27, 76:12, 78:9, 81:2, 89:49, 89:65) estão aplicadas nos capítulos 1 a 89.

## 15/12/2026: 1 Enoque em ge'ez, capítulos 96 a 99 (etapa 11, lote 2)

- Fonte: Dillmann 1851, capítulos 96 a 99 (os ais da Epístola de Enoque), conferidos na imagem: PDF 98, linha 30, a PDF 104, linha 25 (as PDF 100 e 101 repetem 98 e 99 na digitalização; o texto segue na PDF 102). Aparato: PDF 148, linhas 31 a 34, e PDF 149, linhas 2 a 31; as 64 variantes entraram nas análises e nas notas.
- Trocas F37: X152 a X158 (7), já aplicadas à fonte no lote 1, registradas agora em cap96 a cap99/retificacoes-transcricao.json: 96:1, 96:4, 97:10, 98:10, 98:11, 98:12 e 99:5.
- Análise em capNN/analise.md, com o Leslau em imagem (tabela de 202 verbetes feita por um agente) e o Lexicon de Dillmann nas palavras difíceis. O primeiro rascunho de 96 e 97 não é independente do Knibb (incidente registrado no lote 1); o de 98 e 99 foi escrito antes do apoio. Mudanças conferidas no original: 97:3 ao reler (haveis de fazer); 98:2 e 98:10 na conferência do glossário (beleza, e cor; e da desonra); 99:11 Siol; 98:4, 98:8, 99:2 e 99:12 depois do Knibb.
- Leitor independente (Fable 5.2): 12 propostas, todas conferidas e aceitas (leitor-decisoes.json). Quatro eram leituras de letra no aparato, reabertas por mim a 5x (img/e11_l2a.png e e11_l2b.png): ምጽላሌክሙ (96:2), ወትዌድኡ (96:6), መድልዋን (98:10) e ወየአምርዋ (99:10). No texto: 97:2 certo será; 98:4 e não a colina (F51); 98:7 todo pecado como objeto de vedes, com nota sobre a frase seguinte; 99:4 no dia, o da destruição; 99:7 e [aos] demônios. Notas: a correção de Dillmann em 98:2 (በመንግሥት contra በመንግል de todos os códices) e a quebra de linha da variante de 96:6. Cabeçalho de 96 corrigido.
- Dúvidas [?]: nenhuma neste lote.
- Termos novos: 24 no glossário (sereias, caverna, gordura, raiz, oprimir, companheiro, memória, lavrador, beleza, púrpura, fornalha, servo, serva, esterilidade, resgate, duro, impiedade, família, estar na penúria, escorregar, templo, barro, medida, herança). Variação: ምጽላል, ninho em 96:2. Nenhum nome próprio novo.
- Conferências das citações ge'ez das notas: palavras fora da fonte, 19, todas lemas de dicionário ou formas do aparato; sequências com separador fora da fonte, 0.
- Arquivos: enoque-96.md a enoque-99.md; _trabalho/cap96 a cap99; GLOSSARIO.md; PROGRESSO.md; leitores HTML.
- Pendências: aprovação de Walber dos termos propostos; lotes 3 e 4 (100 a 108).

## 15/12/2026: 1 Enoque em ge'ez, capítulos 100 a 104 (etapa 11, lote 3)

- Fonte: Dillmann 1851, capítulos 100 a 104, conferidos na imagem: PDF 104, linha 26, a PDF 109, linha 24 (linhas do corpo, sem o cabeçalho). Aparato: PDF 149, linha 32, a PDF 151, linha 23; as 109 variantes entraram nas análises e nas notas. Verifiquei a convenção das linhas: os arquivos de conferência e os recortes contam o cabeçalho como linha 1; trocas, cabeçalhos das análises e retificações usam a linha do corpo, uma a menos. As duas contagens estavam coerentes.
- Trocas F37: X159 a X167 (9): 100:2 ክቡር; 101:4 ወይትመነደቡ; 102:1 ወ pela errata impressa de Dillmann (X161, sem linha no arquivo de conferência, porque a forma do corpo do impresso é a recebida); 103:10 ወተሐጕልነ; 103:12 ወኢመሐሩነ; 103:15 አንሥኡ; 104:6 e 104:7 ኃጥኣን; 104:11 ወኢያሐፅፁ. Registradas em cap100 a cap104/retificacoes-transcricao.json.
- Análise em capNN/analise.md, com o Leslau e o Lexicon de Dillmann. Imagens do Lexicon abertas neste lote: ተግሀ (col.571-572), ግፍቱእ (col.1212), ድጕጸ (col.1133), ተግሣጽ (col.1152), አንቀልቀለ (col.412), ረሲዕ e ርስዓን (col.281), መልአክ (col.48); e o Leslau p.313 (lakʾa) e p.640 (zanab). Pela camada de texto só: ወኅጠ (col.917), አከለ (col.783-784), ምሒር (col.157), ከልአ (col.819-820). Duas glosas ruins da tabela do Leslau foram trocadas pelo Dillmann: ጻሕብ (vaso no Leslau; aflição, como em 50:2) e አከለ (comida na tabela; bastar).
- Primeiro rascunho escrito antes do Knibb. Mudanças conferidas no original depois dele: 100:9 (ረሳዕክሙ é verbo, não nome; Lexicon), 101:5 (os engolirá, ወኅጠ), 103:9 e 104:2 (ስራሕ, aflição, como em 63:8), 103:14 (anjos [?]). Pontos do Knibb anotados sem mudar o texto: 100:6 (ወእሙነ), 100:11 (Knibb sem a negação), 100:12 (Knibb completa a frase), 102:4-5 (Knibb traduz texto mais curto), 104:3, 104:5, 104:6, 104:11.
- Leitor independente (Fable 5.2), em duas leituras (100-102 e 103-104): 33 propostas; 30 aceitas e 3 recusadas, cada uma conferida (leitor-decisoes.json). Reabri em imagem AE አምህል (103:1, aparato) e ኢትኅሥሡ (104:7, com ኅ de sexta ordem). No texto: 100:2 não reterá; 101:3 e 104:11 ዲበ, sobre; 101:6 é sem colchetes e todo ele; 102:1 calamidade, fogo, e fugireis; 102:3 Grande da glória; 102:5 a ... e ao Siol; 102:6 na obra deles; 102:10 viste-los e 103:7 conhecei-los; 103:4 de diante e, com 104:5, para toda geração do mundo; 103:11 viemos a ser (1ª pl., konna); 103:13 fugirmos; 104:6 no desejo deles; 104:7 Não investigueis. Correção de fundo: ወይእዜኒ voltou a E agora, locução fixa do glossário; o também tinha entrado por engano desde o 97, e saiu também de 97:9, 98:1 e 98:10 (lote 2), com registro nos dados desses capítulos. Linhas do aparato corrigidas em 101 (11 a 20) e 104 (9 a 23).
- Dúvidas [?]: 100:2 (ምሒረ), 100:9 (ግብረ ፡ ረሳዕክሙ), 103:14 (መላእክት), em REVISAO-PENDENTE.md. A de 103:2 (ልኩዕ) foi resolvida: a folha do capítulo 108 (ልኩዓን) levou ao Leslau p.313, lakʾa, inscribe, aberto em imagem.
- Termos novos: 29 no glossário. Variações: ነዋኅ longo, ፍጥረት invenção, ስራሕ aflição; ጻሕብ e ስራሕ ficam ambos aflição. Nenhum nome próprio novo.
- Conferências das citações ge'ez das notas: palavras fora da fonte, 31, todas lemas de dicionário ou formas do aparato; sequências com separador fora da fonte, 0.
- Arquivos: enoque-100.md a enoque-104.md; enoque-97.md e enoque-98.md (ወይእዜኒ); _trabalho/cap100 a cap104; cap97 e cap98 (dados e análise); GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML.
- Pendências: aprovação de Walber dos termos propostos; lote 4 (105 a 108).

## 15/12/2026: 1 Enoque em ge'ez, capítulos 105 a 108 (etapa 11, lote 4)

- Fonte: Dillmann 1851, capítulos 105 a 108, conferidos na imagem: PDF 109, linha 25, a PDF 113, linha 11 (linhas do corpo). Aparato: PDF 151, linha 24, a PDF 152, linha 25; as 61 variantes entraram nas análises e nas notas.
- Trocas F37: X168 a X178 (11): 106:7 አቡነ; 106:9 ዕፁብ; 106:14 ወአውሰቡ; 108:1 ወየዐቅቡ; 108:3 እስከ; 108:4 ስቡሓን; 108:5 ዝስቡሕ; 108:6 ይትወደዩ; 108:9 ወተረክቡ; 108:10 ተረክቡ; 108:12 ፩፩ (onde a transcrição tinha ፲፩). Registradas em cap106 e cap108/retificacoes-transcricao.json. Oito são do mesmo tipo (ቡ lido como ብ), e pela F37 o capítulo 108 foi relido inteiro contra o impresso por um leitor independente (Fable 5.2), a 8x, com suspeitas a 14x e 16x (img/c11f_*.png): nenhuma diferença nova; as oito trocas confirmadas, a de 108:6 como provável.
- Análise em capNN/analise.md, com o Leslau e o Lexicon de Dillmann. Imagens do Lexicon abertas neste lote: ዕሤያት (col.974), ደመረ (col.1087), ድምድማ (col.1091), ተንሥአ (col.637), ውሉጥ (col.890), እግር, radius solis (col.804), ከመ com ኢ depois de temer (col.1352), ቀይሐ (col.457), ጽድቅ, veritas (col.1313), ሐደሰ (col.129), ወድአ (col.932), አኅለፈ, negligere (col.581-582), ያርብሕ (col.286), ተኀፀበ (col.625), ሀለወ com o imperfeito (col.4), ትውልድ ፡ እምትውልድ e እምአመ (col.194), አስተፈሥሐ (col.1349), ስቡሕ, lucidus (col.357), ተከበበ (col.848), ተወኀወኀ (col.883); e o Leslau p.11 (ʾəgra ḍaḥāy). Pela camada de texto só: ተገሐሠ (col.1144-1145) e ፀራፊ (col.1330).
- Primeiro rascunho escrito antes do Knibb. Mudanças conferidas no original depois dele: 106:18 በጽድቅ, em verdade; 108:2 sem o [o bem] acrescentado; 108:10 ዘለዓለም com [?]. Mudanças na conferência do glossário: 106:14 ultrapassam (ኀለፈ, 18:15); 108:5 lamentos (83:6); 108:8 sofrimento (ፃዕር); 108:9 cobiçaram (ፈተወ); 108:13 e 108:14 reluzir, porque resplandecer já é ተለሐየ. Pontos do Knibb anotados sem mudar o texto: 105:2 (Amen), 106:2 (sem ድምድማ), 106:13 (transgressed), 108:4, 108:7, 108:10 (yet they blessed their Lord), 108:11 (And the Lord said).
- Leitor independente (Fable 5.2), em duas leituras (105-106 e 107-108): 14 propostas; 13 aceitas e 1 recusada, cada uma conferida (leitor-decisoes.json). No texto: 106:5 e 106:10 os raios dele, do sol (F94); 106:7 estou, meu pai, suplicando-te e pedindo (ሀለወ com o imperfeito); 106:8 vim; 106:10 nasceu para Lamek; 108:2 ponto e vírgula do ፤; 108:6 contou (F80); 108:10 de junto deles; 108:12 aos que o amam (F94). Nota corrigida em 106:5: o Leslau registra ʾəgra ḍaḥāy, ray of sunlight (p.11, reaberto em imagem). Recusada: 108:11, mudarei os que, porque o ለ só marca o objeto.
- Dúvida [?]: 108:10 (ዘለዓለም), em REVISAO-PENDENTE.md.
- Termos novos: 23 no glossário, com variações registradas (ጽድቅ verdade, ስቡሕ luminoso, ተንሥአ ser levantado, ምንባር habitação e outras). ያርብሕ fica gigantes em 1 Enoque, pelo Lexicon, ao lado do nome Yarbeh de Jubileus 7:22. Nenhum nome próprio novo.
- Conferências das citações ge'ez das notas: palavras fora da fonte, 28, todas lemas de dicionário ou formas do aparato; sequências com separador fora da fonte, 0.
- Arquivos: enoque-105.md a enoque-108.md; _trabalho/cap105 a cap108; GLOSSARIO.md; REVISAO-PENDENTE.md; PROGRESSO.md; leitores HTML. A linha do lote 3 no PROGRESSO.md foi reescrita para não ler E agora também como forma fixada.
- Leitores HTML: os dois geradores (ferramentas/gerar-html-enoque.py e a entrada de 1 Enoque em ge'ez em ferramentas/leitura-fluida/livros.json) procuravam só pastas cap?? de dois dígitos, e a ordem era de texto; por isso os capítulos 100 a 104, do lote 3, não tinham entrado nos leitores, embora o diário daquele lote diga que foram gerados. O padrão passou a cap* com ordem numérica, e os leitores agora têm 108 capítulos e 1060 versículos, em ordem.
- Pendências: aprovação de Walber dos termos propostos; fechamento da etapa 11.

## 15/12/2026: 1 Enoque em ge'ez, etapa 11 concluída (capítulos 91 a 108)

- Quatro lotes com commit: 3d5229b (91-95), f9365b1 (96-99), c5283b3 (100-104), 213abee (105-108). 205 versículos; 34 trocas F37 (X145 a X178); leitor independente em todos os lotes, 75 propostas, 71 aceitas; 8 marcas [?], em 8 entradas de REVISAO-PENDENTE.md.
- Tempo real: cerca de 3 h (14/12 21:00 a 22:15 e 15/12 02:55 a 04:50, menos a pausa do limite de uso); previsto, 3 h.
- Lições L125 a L130 em LICOES.md. Plano atualizado (PLANO-ENOQUE-GEEZ.md, plano/enoque-geez) e republicado no mesmo endereço. Próxima: etapa 12, conferência final do livro.

## 15/12/2026: 1 Enoque em ge'ez, etapa 12 (conferência final do livro)

- Regras de forma conferidas por script nos 108 capítulos (relatório em 05-traducao/enoque/01-geez-dillmann/_trabalho/conferencia-final/RELATORIO.md). F94: 55 nomes sem a glosa ge'ez na primeira ocorrência do livro, mais Sina (1:4) só com (Sinai); corrigidos por script, registro em f94-aplicados.tsv. Matusala, Siol e Abel entraram na tabela de nomes do leitor, com glosa na primeira ocorrência. Teguhan voltou em 10:7, 10:9, 10:15 e 91:15, onde o texto tinha Vigilantes (glossário). F58: nenhuma divergência com Jubileus. Os 10 casos que o teste de ge'ez sem nome achou são falsos ou escolhas registradas.
- Correspondência: 108 Markdown remontados; enoque-41.md estava velho na lista de termos. Dados, Markdown, estudo e leitor com os mesmos 1060 versículos; 68 versículos com [?], todos em REVISAO-PENDENTE; âncoras e links completos.
- Leitores HTML e estante gerados de novo. Lições L131 a L133.
- Pendências: etapa 13 (balanço) e aprovação de Walber.

## 15/12/2026: 1 Enoque em ge'ez, etapa 13 (balanço)

- balanco.md escrito em 05-traducao/enoque/01-geez-dillmann, pela relação de LICOES.md: tabela por parte do livro (1060 versículos, 323 notas, 72 marcas [?] em 68 versículos, 178 trocas F37, 650 propostas do leitor e 564 aceitas), contadas por script sobre os dados.
- Achado ao levantar as fontes das notas: o aparato de Charles 1906 e os fragmentos grego e latino que ele imprime não entraram em nenhuma nota; o plano os previa (pronto quando, item 3). As notas usam o aparato de Dillmann. Fica registrado no balanço como pendência, para Walber decidir.
- LICOES.md (materiais concluídos), PROGRESSO.md, CATALOGO.md (seção 11) e o plano atualizados. Próxima: etapa 14, aprovação de Walber.

## 15/12/2026: 1 Enoque em ge'ez, variantes de Charles 1906 (F106), piloto do capítulo 1

- Walber decidiu abrir uma etapa para as variantes de Charles 1906 antes da aprovação (F106).
- Estrutura de Charles (01-fontes/geez-enoque; página impressa = PDF − 38): páginas pares com o texto etíope dele e o aparato dos manuscritos (g, m, q, t, u antigos; β, o grupo mais novo, que é o tipo de Dillmann); nas páginas ímpares dos capítulos 1 a 32, o grego de Gizé com notas; do 33 em diante, cerca de 155 páginas só etíopes; o latim de 106 no fim. Sem camada de texto útil.
- Piloto do capítulo 1 (PDF 40 a 43, imagens ampliadas; formas citadas conferidas a 5x a 7x): sete pontos que mudam o sentido, três deles ligados a dúvidas abertas (geez-1-2, 1-3, 1-8). Proposta em _trabalho/charles/piloto-cap01.md; nada mudou no texto. Aguarda Walber aprovar o formato e o alcance.

## 15/12/2026: 1 Enoque em ge'ez, etapa 13b concluída (variantes de Charles 1906 nos 108 capítulos)

- Walber escolheu "Livro todo" depois do piloto do capítulo 1 (F107): o formato do piloto vale para o livro, uma nota por capítulo, só o que muda o sentido, com página, número da nota de Charles e manuscritos. Pediu também que os agentes rodem um de cada vez, depois de duas paradas por limite de uso com agentes em paralelo.
- Método por lote: um leitor (Fable 5.2, brief em _trabalho/charles/brief.md) leu as páginas de Charles nas imagens e escreveu propostas com página e nota; um conferente independente (Opus 5.5, brief-conferente.md) reabriu cada ponto na imagem, conferiu as formas de Dillmann contra a fonte por script e escreveu a verificação e as notas; o coordenador conferiu ao menos um ponto por lote na imagem e aplicou com charles/aplicar.py.
- Lotes e commits: 1 (2 a 12) 9d754cb; 2 (13 a 22) 8d0d3de; 3 (23 a 36) e41e03c; 4 (37 a 50) 2437bb7; 5 (51 a 63) 8d98ff7; 6 (64 a 72) 03ccdf5; 7 (73 a 82) fd05873; 8 (83 a 93) e204ce7; 9 (94 a 104) 09e0828; 10 (105 a 108) b009ffe. Piloto e decisões: b405af0, b1a9c80.
- Resultado: 563 propostas; 336 aceitas, 220 corrigidas, 7 recusadas. 107 notas ENN-C01 (o capítulo 88 ficou sem nota), ligadas a 552 versículos. Fontes lidas: texto etíope e aparato de Charles (PDF 40 a 264), grego de Gizé, de Sincelo e do fragmento vaticano (89:42-49), latim de 106 e de Tertuliano (99:6-7).
- Amostras do coordenador, todas conferidas na imagem: 26:5; 40:9 (Rufael em g, m, h¹, acrescentado); 9:6; 14:7 (Charles remete à nota 10 por engano); 62:2; 69:27; 73:4; 90:11; 101:5 (notas 18 e 19, acrescentadas); 108:7 (nota 2, p. 225). Verbetes do Leslau que o conferente do lote 8 tinha tirado do OCR (maṭṭana, p. 372; ṭoma, p. 599) conferidos na imagem.
- 90:11: o conferente do lote 8 viu que Charles imprime ወይሰርሩ. O impresso de Dillmann (PDF 91, linha 15 do corpo) traz ወይሠርሩ, com o mesmo ሩ de ሠረሩ em 90:8; a transcrição recebida tinha ወይሠርፉ. Quatro passos da F37 em cap90/retificacoes-transcricao.json; troca X179; Leslau śarara, fly, leap upon, rush upon, assault (p. 514 / PDF 566, imagem). O [?] saiu do versículo; geez-90-11 resolvida.
- Ajustes do coordenador: em 108:7 e 108:9 saiu um sentido sem verbete aberto e a citação do Leslau ficou só com a página conferida. As 53 entradas de REVISAO-PENDENTE que as notas tocam remetem agora à nota ENN-C01 do capítulo.
- Problemas: o caminho dos dicionários no brief estava errado (04-dicionarios não existe; Leslau em 01-fontes/jubileus-diversos, Lexicon em 03-dicionarios), corrigido nas retomadas; dois conferentes puseram arquivos temporários em tmp dentro do projeto, movidos para a pasta temporária da sessão; gravações de alguns recortes foram recusadas pelas permissões e ficaram na pasta temporária.
- Conferência final por script: 107 capítulos com nota, âncoras presentes nos 107 Markdown e no HTML de estudo, nenhum travessão longo, os 53 identificadores de dúvida citados existem em REVISAO-PENDENTE. HTML de estudo: 108 capítulos, 1060 versículos, 71 marcas [?].
- Balanço atualizado (balanco.md, seções 1, 2, 5, 8 e 9). Lições L134 e L135.
- Pendente: aprovação de Walber (etapa 14).

## 15/12/2026: 1 Enoque em ge'ez, etapa 14 (aprovação)

- Walber leu e respondeu "Aprovo o livro" (F108). A aprovação cobre o texto dos 108 capítulos, os termos das seções de 1 Enoque em ge'ez do GLOSSARIO.md e os nomes de ferramentas/leitura-fluida/nomes/enoque-geez.tsv.
- Estado dos 108 capítulos trocado nos dados para "aprovado por Walber (F108, 15/12/2026); dúvidas [?] pendentes (F28)"; Markdown remontado, versão de estudo e leitor gerados de novo (108 capítulos, 1060 versículos, 71 marcas [?]). O título da versão de estudo deixou de dizer rascunho.
- Registros: DECISOES (F108), GLOSSARIO (nota de aprovação), balanço, CATALOGO (seção 11), PROGRESSO, plano (etapa 14 feita).
- As 71 marcas [?] e as entradas abertas de REVISAO-PENDENTE continuam abertas para a revisão futura (F28).

## 15/12/2026: envio ao GitHub, site e documentação no vault

- Envio: com a ordem de Walber ("Pode enviar"), os 24 commits locais (capítulos 83 a 108, notas de Charles 1906, balanço e F108) foram para o GitHub, walbercarvalho/escrituras, branch master (5d5d57a..8cd65ac). Antes do envio: o remoto não tinha mudado desde 12/12 e só havia arquivos de texto; os arquivos de outras sessões (01-fontes/copta-nag-hammadi, cq9.txt, achar-leslau.txt) ficaram fora.
- Site: escrituras-alpha.vercel.app atualizou sozinho; a leitura corrida de 1 Enoque vai ao capítulo 108 e traz 90:11 sem [?]. A versão de estudo não sobe ao site (F100, F102).
- Vault: nota nova Claude Code/23 - Projeto Escrituras.md no vault Walber Watanabe - Pessoal, com linhas nos índices 00 - Leia primeiro e 07 - Projetos. O CLI do Obsidian estava desligado; gravação direta autorizada por Walber e conferida (F110).
- Inventário de dicionários e referências: usados por material, com arquivo, língua e conversão de página impressa para PDF, e os que estão na pasta sem uso (grego: Abbott-Smith, Strong; copta: Azevedo, Takla, índices Brill; hebraico: DCH IV, La Sor, Biblical Lexicology, Groom). Gravado no vault e na seção 12 do CATALOGO.md. As conversões vieram dos balanços e das notas; conferir no cabeçalho da imagem antes de citar (L069).
- Decisões registradas: F109 (agentes em série) e F110 (documentação no vault).

## 24/12/2026: Pistis Sophia, busca da edição digital, download e amostra (F114, F115)

- Pedido de Walber: "sim, passe a Pistis Sophia como candidata em um novo chat". Ponto de partida: 01-fontes/copta-outros/Pistis Sophia.pdf (Schmidt e MacDermot, Brill, 1978, 826 páginas) tem o copta só em imagem; a camada de texto é o inglês.
- Busca (F14). Achado: Coptic SCRIPTORIUM, corpus pistis.sophia, texto republicado do Projeto Marcion, que segue Petermann (1851); livros 1 a 4 e pós-escrito, saídico, CC-BY 4.0. Vistos e não propostos: o arquivo do próprio Projeto Marcion no SourceForge (mesmo texto, formato de banco de dados, licença não conferida); Petermann 1851 e Schmidt 1925 no Archive.org (676 e 510 imagens, leitura automática de caracteres não conferida). No Thesaurus Linguae Aegyptiae a busca não trouxe a Pistis Sophia; o site não foi aberto.
- Decisão de Walber: "Pode baixar (Recomendado)" (F114). Baixados 28 arquivos TEI XML (7.293.480 bytes, tamanhos iguais aos do repositório) para 01-fontes/copta-outros/coptic-scriptorium-pistis-sophia/, do commit 6fb51458 do repositório CopticScriptorium/corpora. Origem, licença, SHA-256 de cada arquivo e limites em FONTE.md, na mesma pasta.
- Medido por script: 148 capítulos (div1), 119.506 palavras, 55.792 grupos, 2.323 frases, 676.773 letras coptas, 715 marcas de quebra numeradas de AQ1 a AQ693, sem quebra de linha.
- Amostra contra a imagem da Brill, duas páginas. Capítulo 1, frases 1 a 14, contra Schmidt p. 1, linhas 1 a 16 (página 2 da Brill, PDF 22): palavras todas presentes e na ordem; 1 diferença de letra (linha 4), 5 traços supralineares ausentes, 1 divisão de palavra. Capítulo 136, frases 1 a 9, contra Schmidt p. 353, linhas 1 a 25 (página 706 da Brill, PDF 726): 3 diferenças (o sinal da cruz ausente no verbo da linha 1, uma letra a menos na linha 2, dois ⲓ̈ⲁⲱ onde a Brill imprime três, linha 22). Detalhe em FONTE.md. Não verificado: se cada diferença vem de Petermann, do Marcion ou de emenda de Schmidt.
- Achado da amostra: a marca AQ do corpus é a coluna do códice (AQ2 cai na coluna b da página 1 do manuscrito), posta no começo da frase e não no ponto exato. A página copta da Brill fica uma página do PDF antes da inglesa correspondente.
- Decisão de Walber: "Traduzir agora" (F115); a recomendação do agente era esperar o Evangelho de Tomé. Segue o plano em etapas e a primeira unidade (capítulo 1), com parada para ajuste de estilo.
- CATALOGO.md atualizado (seções 3.3, 4, 6 e lista de 01-fontes/copta-outros).
- Pendências: escolher a unidade de trabalho dos lotes; conferir cada unidade contra a imagem (F37); alinhar os termos coptas com o glossário do Evangelho de Tomé, que outra sessão está traduzindo.

## 24/12/2026: Evangelho de Tomé, escolha, fonte e página 32 (F111 a F113)

- Pedido de Walber pela sessão principal: abrir um chat para escolher um livro de Nag Hammadi e traduzir. Os onze PDFs de 01-fontes/copta-nag-hammadi e os dicionários Azevedo e Takla têm 0 caracteres coptas na camada de texto (contagem por script). No Coptic Scriptorium, só o corpus thomas-gospel é de Nag Hammadi; para Filipe, Verdade e Apócrifo de João não se achou edição digital livre.
- Escolha de Walber: Evangelho de Tomé (F111). Download autorizado (F112): thomas_gospel.xml, commit e624efd do repositório CopticScriptorium/corpora, SHA-256 1bf29e47...2149, com FONTE.md. O thomas_gospel.tt, baixado por engano, foi apagado. Unidade: a página do códice (F113).
- Extração: _trabalho/extrair.py gera fonte/linhas.tsv (670 linhas) e fonte/palavras.tsv (6.521 palavras, 116 divisões: prólogo, ditos 1 a 114 e subtítulo). Na página 32 o arquivo numera as linhas de 1 a 18, que são 32,10 a 32,27 no códice (Layton p. 52 / PDF 57; a p. 33 começa em ⲧⲏⲛⲉ, p. 54 / PDF 59). Nas páginas 33 a 51 o número do arquivo é o do códice.
- Página 32 contra a imagem de Layton: nenhuma letra diferente; oito diferenças de sinal e de quebra de linha, listadas no estudo. Correção da F112 e do FONTE.md: o arquivo marca, sim, parte das restaurações (89 linhas, páginas 33 a 51; nenhuma na 32).
- Consultas em imagem: Azevedo (página impressa = PDF − 46) em 28 verbetes; Abbott-Smith (página impressa = PDF − 14) em Δίδυμος p. 114, ἑρμηνεία p. 180, θάλασσα p. 201-202, Θωμᾶς p. 211, Ἰησοῦς p. 215, Ἰούδας p. 218; introdução de Layton, itens 9, 10, 13 e 17 (p. 10-11 / PDF 15-16); grego de Attridge, p. 113-114 / PDF 118-119.
- Tradução: _trabalho/tome-32-dados.json (análise por linha, português, notas T32-N01 a N14); _trabalho/gerar_md.py gera tome-32.md e tome-32-analise.md. Conferência palavra por palavra em tome-32-conferencia.md: seis ⲁⲩⲱ, seis "e"; colchetes só em [está] (quatro vezes) e [mesmos]. Apoio inglês (Lambdin, p. 126 / PDF 142) sem omissão; diferença anotada na passiva de 32,27.
- Leitor independente (Fable 5.2): 14 propostas, todas conferidas na fonte; 13 aceitas (omissão do grego na linha certa, variantes gregas faltantes, ele [está] em 32,26, fontes erradas em três notas, análise de 32,19 e 32,21) e uma para Walber (o vivente ou que vive em 32,10). Lição L136.
- Nomes novos (F13): Iesous, Didymos, Ioudas, Thomas; no leitor Jesus, Dídimo, Judas, Tomé (nomes/tome.tsv). Termos no glossário: palavras, interpretação, reino, o Todo, céu e outros.
- Leitor: ficha nova em livros.json (formato rolo, unidade página); gerar.py aceita página em algarismos além de coluna romana e põe o nome da unidade no título; os leitores dos outros cinco livros saíram idênticos (L104). ferramentas/gerar-html-tome.py gera a versão de estudo tome-leitura.html.
- Pendências: ajuste de estilo de Walber na página 32, com a escolha de 32,10 e as perguntas da F45 sobre os nomes de Deus e de Jesus em copta; decidir se 01-fontes/copta-nag-hammadi/coptic-scriptorium-tome/ entra no git; corrigir em extrair.py a palavra partida pela quebra de linha em palavras.tsv antes do lote 33-37.

## 24/12/2026: Evangelho de Tomé, lote 1, páginas 33 a 37

- Unidades: 33,1 a 37,35, do fim do dito 3 ao dito 22; 175 linhas, 66 notas. Arquivos: tome-33.md a tome-37.md e, em _trabalho, dados, análise e ficha de conferência de cada página.
- Fonte: texto digital de Dilley, conferido em imagem com Layton, p. 54 a 62 / PDF 59 a 67. Nenhuma troca F37. As diferenças de sinal, de letra (34,15, 34,24-25, 35,2 e 36,15) e de quebra de linha estão listadas em cada página, e o português não muda por causa delas. Letras restauradas entre colchetes no português: [bai]xo (33,35), esta[rão] (35,36) e [rei]no (37,35).
- Grego: P. Oxy. 654, só as letras conservadas (Attridge, p. 114-116 / PDF 119-121), em nota na página 33; o fragmento termina no dito 7.
- Consultas em imagem: Azevedo e Abbott-Smith, com página em cada linha da análise e no glossário. Sem verbete para o que o texto pede: ⲥⲟⲧⲉ, medida (34,13, com [?]), e μοναχός no Abbott-Smith (36,4-5).
- Conferência palavra por palavra: 13, 11, 7, 9 e 6 ⲁⲩⲱ, cada um com o seu "e"; os outros "e" estão explicados nas fichas. Apoio inglês lido sem achar omissão.
- Leitor independente (Fable 5.2): 20 propostas em tome-33-37-leitor-independente.md, conferidas uma a uma na fonte. Entraram, entre outras: por causa de quem (34,29-30), encheu a sua mão (34,4), aves e homem sem artigo (36,33 e 36,9), cair (36,31), as duas leituras de eles (37,15) e não tardará no lugar de não hesitará (33,5), porque hesitar vem do grego e não do Azevedo. Não entraram: tirar ali de 36,22 e trocar Eu vos darei em 36,5; o motivo está na ficha da página 36.
- Nomes novos: Iakobos, Simon Petros, Matthaios e Mariham; no leitor, Tiago, Simão Pedro, Mateus e Maria (nomes/tome.tsv). Termos novos no GLOSSARIO.md.
- Leitores: tome-leitura.html e tome-leitura-fluida.html gerados; os dos outros seis livros saíram idênticos (L104). Na releitura do leitor apareceram dois defeitos, corrigidos: o nome composto e o hífen no fim da linha (L137).
- gerar_md.py: a frase que fecha a lista de diferenças passa a vir dos dados da página; tome-32.md saiu idêntico.
- Pendências para Walber: maiúscula em Pai (33,2; 35,31); solitários para ⲙⲟⲛⲁⲭⲟⲥ (36,4-5); qual forma do copta mostrar em 34,15, 34,24-25, 35,2 e 36,15, a de Dilley ou a de Layton; mostrar ou não o artigo de ⲡⲓⲟⲩⲁ ⲟⲩⲱⲧ, o um só (37,29-30). Em REVISAO-PENDENTE: 34,13 e 35,14.
- Resposta de Walber no mesmo dia: solitários em 36,4-5 (F117) e Pai com maiúscula em 33,2 e 35,31 (F119). Copta de Layton em 34,15, 34,24-25, 35,2 e 36,15 (F121), com a forma recebida de Dilley na lista de diferenças e no campo original_recebido dos dados; os arquivos de 01-fontes não mudaram. Um só em 37,29-30, com o artigo em nota (F122). As quatro perguntas do lote estão respondidas.

## 24/12/2026: Pistis Sophia, plano e capítulo 1 (parada para o estilo)

- Plano em etapas (skill plano-em-etapas): plano/pistis-sophia/dados.js e plano.html, PLANO-PISTIS-SOPHIA.md, artefato https://claude.ai/artifact/7TqBGdPtkJ5b8cdLwPrhxZ. Unidade: capítulo dos editores, 148 no total, em lotes de até cinco; referência capítulo:frase da fonte digital.
- Ferramentas do livro, em 05-traducao/codice-askew/01-pistis-sophia/_trabalho/: extrair.py (capítulo do TEI para um arquivo por frase, com lema e classe de cada palavra e o inglês antigo que vem na fonte, guardado à parte), recorte.py (faixa de página da Brill a 400 dpi), dic.py (página do Azevedo ou do Abbott-Smith em imagem), strong_achar.py (verbete do Strong pela camada de texto), montar.py (junta fonte, rascunho e cabeçalho; gera dados, versão de estudo e análise; confere ⲁⲩⲱ, ⲟⲩⲇⲉ e ⲁⲗⲗⲁ contra e, nem e mas). ferramentas/gerar-html-pistis-sophia.py gera a versão de estudo em HTML.
- Fonte e páginas: capítulo 1 = frases 1:1 a 1:51 do corpus = Schmidt p. 1, l. 1, a p. 4, l. 11 = PDF 22, 24, 26 e 28 da Brill (copta em imagem); inglês de MacDermot nas páginas PDF 23, 25, 27 e 29.
- Texto: a fonte digital foi lida contra o impresso palavra por palavra. Todas as palavras presentes e na ordem. 10 trocas registradas depois de ampliar a linha (F37): artigo singular em 1:3 e 1:16 (duas), ⲙⲁⲑⲏⲧⲏⲥ em 1:18, ⲙ̅ⲡⲛⲟϭ ⲛ̅ⲁϩⲟⲣⲁⲧⲟⲥ em 1:18 (duas palavras; tira colchetes e um ⲛ̅ que faria plural), traço em vez de ponto em 1:26, ϩⲛ̅ⲁϣ em 1:34, artigo em 1:42, ϩⲙ̅ em 1:45. Formas do manuscrito mantidas contra emenda de Schmidt em 1:5, 1:30, 1:31 e 1:48, com nota. Os arquivos de 01-fontes não mudaram.
- Dicionários abertos: Azevedo em imagem (39 páginas; lista na análise e no glossário); Abbott-Smith em imagem (p. 47, 237, 439, 479); Strong pela camada de texto (43 verbetes). O Azevedo quase não traz o vocabulário grego técnico; o Strong e o Abbott-Smith só cobrem o Novo Testamento. Sem verbete próprio na pasta: χώρημα, παραστάτης, προβολή, δεκανός, τριδύναμις, χαραγμή, ἀγέννητος, αὐτογενής, σφαῖρα.
- Tradução: 51 frases; convenções nas notas PS1-N11 (ϫⲱ ⲙ̅ⲙⲟⲥ ... ϫⲉ), N12 (tempo segundo como foi ... que), N16 (ⲙⲛ̅ como e; ⲁⲩⲱ ⲙⲛ̅ como e mais), N36 (minúsculas, fora o Todo). Palavras gregas comuns traduzidas, como no Evangelho de Tomé (F116); éons e arcontes como termos preservados (F11). Análise frase a frase em _trabalho/pistis-sophia-001-analise.md.
- Conferências (registro em _trabalho/pistis-sophia-001-conferencia.md): contagens por script sem aviso (ⲁⲩⲱ 26, ⲟⲩⲇⲉ 8, ⲁⲗⲗⲁ 4); comparação com as duas traduções de apoio depois do português pronto, sem omissão, com uma correção minha (em que lugar, 1:37, 1:38, 1:40); leitor independente (um agente, L088) com 32 propostas, cada uma conferida na imagem, no dicionário ou por script antes de entrar. As mais pesadas: ἁπλῶς está no Abbott-Smith e no Azevedo, e a nota dizia que não; a nota do aparato sobre ⲛ̅ⲁϣ tem o número da linha de 1:35, não de 1:34; a troca de 1:18 tira um ⲛ̅ e muda o sentido possível; ⲡⲕⲉⲥⲁϣϥ̅ pode ser também os sete. O leitor não achou palavra pulada nem forma verbal errada.
- Dúvidas: 5 marcas [?] no texto (espaço, assistentes, emissões, decanos, De que lugar) e uma dúvida de análise (o ⲉ antes do hábito e do pretérito), todas no REVISAO-PENDENTE.md.
- Registros: GLOSSARIO.md (seção do capítulo 1, 43 linhas), REVISAO-PENDENTE.md (6 linhas), PROGRESSO.md, LICOES.md (L138 e L139), CATALOGO.md (fila). Leitor (F45): ficha pistis-sophia em ferramentas/leitura-fluida/livros.json, tabela nomes/pistis-sophia.tsv (Iesous, Jesus), leitor e estante gerados; a geração refez também o leitor do Evangelho de Tomé com as páginas que a outra sessão já tinha em disco, e esse arquivo ficou fora do commit.
- Entregue: 05-traducao/codice-askew/01-pistis-sophia/pistis-sophia-001.md, pistis-sophia-leitura.html, pistis-sophia-leitura-fluida.html.
- Pendências: ajuste de estilo de Walber no capítulo 1 (maiúsculas dos nomes das realidades; termos gregos traduzidos ou preservados; améns e decanos com ou sem parênteses; e mais; d[o]); decisão sobre baixar um léxico grego fora do Novo Testamento e uma gramática copta (F14); Petermann não aberto; nota 23 do vault a atualizar no fim da etapa (F110).

## 24/12/2026: Pistis Sophia, estilo do capítulo 1 aprovado (F118)

- Walber respondeu "Estilo aprovado" à pergunta sobre o estilo do capítulo 1, sem pedir ajuste. Registrado como F118 em DECISOES.md, com a lista das escolhas mostradas a ele.
- Atualizados: estado do capítulo (cabeçalho, versão de estudo, leitor), notas PS1-N36 e PS1-N38, seção do capítulo no GLOSSARIO.md, fila do CATALOGO.md, PROGRESSO.md e o plano (etapa 5 feita).
- Pendências: as cinco dúvidas [?] e a dúvida de análise do REVISAO-PENDENTE.md; pergunta a Walber sobre o léxico grego e a gramática copta (F14); lote dos capítulos 2 a 6.

## 24/12/2026: léxico grego Liddell-Scott-Jones (F120) e revisão dos termos gregos do capítulo 1 da Pistis Sophia

- Busca (F14): o Liddell-Scott-Jones, 9ª edição (Oxford, 1940), existe em texto digital do Perseus Digital Library, no repositório PerseusDL/lexica do GitHub, 27 arquivos TEI XML, CC BY-SA 4.0. Mostrado a Walber em pergunta de múltipla escolha; resposta: "Pode baixar (Recomendado)", registrada como F120.
- Download para 03-dicionarios/lsj-perseus/, do commit b1f73c0867 do repositório; tamanho de cada arquivo conferido contra a lista do repositório (283.628.944 bytes no total); SHA-256 de cada um no FONTE.md da pasta. Os XML ficam fora do git (regra nova no .gitignore); o FONTE.md entra.
- Ferramenta nova: ferramentas/lsj_achar.py acha o verbete pelo lema em letras gregas, sem depender dos acentos, e grava o texto do verbete num arquivo (L140).
- Consulta dos dez termos gregos do capítulo 1 que não tinham verbete próprio na pasta ou tinham nota de sentido: χώρημα, παραστάτης, προβολή, δεκανός, τριδύναμις, χαραγμή, ἀγέννητος, αὐτογενής, σφαῖρα, ἁπλῶς. Tabela com arquivo, identificador e efeito em 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-001-conferencia.md, seção 6.
- Resultado: três marcas [?] retiradas (1:7 espaço, 1:17 assistentes, 1:26 decanos), porque o verbete dá o sentido usado. A marca de 1:21 (emissões) fica: o verbete de προβολή não registra o uso do texto. Achado novo: para a forma χαραγμή o LSJ só registra pão, num papiro tardio; marcas vem de χάραγμα, e o ponto entrou no REVISAO-PENDENTE.md (ps-1-16), sem marca no texto. Nenhuma palavra da tradução mudou.
- Atualizados: notas PS1-N09, N16, N17, N19, N21, N23 e N29, análises das frases, cabeçalho, seção do capítulo no GLOSSARIO.md (dez linhas), REVISAO-PENDENTE.md, CATALOGO.md, PROGRESSO.md, LICOES.md (L140), plano. Capítulo remontado (51 frases, 10 trocas, 39 notas, 0 avisos); estudo, leitor e estante gerados de novo.
- Não conferido: o LSJ foi lido pelo texto digital, não pela imagem do impresso; as citações de autores dentro dos verbetes não foram abertas.
- Pendências: pergunta a Walber sobre uma gramática copta de uso livre (F14); lote dos capítulos 2 a 6; nota 23 do vault (F110).

## 24/12/2026: gramática copta de Steindorff (F123) e formas verbais do capítulo 1 da Pistis Sophia

- Busca (F14): Georg Steindorff, Koptische Grammatik, 2ª edição, Berlim, 1904, exemplar de Princeton no Archive.org (koptischegrammat00stei_1), em alemão, domínio público. Mostrada a Walber em pergunta de múltipla escolha; resposta: "Pode baixar (Recomendado)", registrada como F123.
- Download para 03-dicionarios/steindorff-koptische-grammatik-1904/: PDF de 21.980.747 bytes, 376 páginas, e o texto extraído do Archive.org; SHA-256 no FONTE.md. Folha de rosto vista em imagem (PDF 9). Página impressa = PDF menos 26.
- Parágrafos abertos em imagem, a 130 dpi: fim do § 95 e § 96 e 97 (p. 46 e 47), § 298 a 302 (p. 143 e 144), § 318 a 328 (p. 150 a 154, menos a p. 152). Tabela com o efeito de cada um em 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-001-conferencia.md, seção 7.
- Resultado no capítulo 1: a gramática cita a própria frase 1:18 (ⲉⲛⲉⲙ̅ⲡⲉⲓ̅ⲥ̅ ϫⲱ ⲉⲛⲉϥⲙⲁⲑⲏⲧⲏⲥ, Jesus não tinha dito aos seus discípulos; § 320) e dá ⲉⲛⲉ como variante de ⲛⲉ; dá ⲉϣⲁⲣⲉ- como hábito em oração de circunstância e em frase independente (§ 326 e 328). A dúvida de análise ps-1-45 foi fechada, sem mudança de tradução. ⲁϣ só aparece como interrogativo (§ 97): o [?] de 1:44 fica.
- Divergência registrada: Steindorff dá ao perfeito II o sentido de perfeito simples (§ 300); a tradução usa foi ... que (PS1-N12), pela descrição posterior dos tempos segundos, que não está em nenhum livro da pasta. Texto mantido, por ser o estilo aprovado (F118); ponto aberto ps-1-10 no REVISAO-PENDENTE.md, para a revisão de Walber (F28).
- Atualizados: notas PS1-N09, N12, N18, N32 e N33, análises das frases, cabeçalho, linha de convenções do capítulo no GLOSSARIO.md, REVISAO-PENDENTE.md, CATALOGO.md, PROGRESSO.md, LICOES.md (L141), plano. Capítulo remontado (51 frases, 10 trocas, 39 notas, 0 avisos); estudo e leitor gerados de novo.
- Não conferido: os demais parágrafos da gramática; o § 469 e os § 505 e seguintes, a que os parágrafos lidos remetem; ⲙ̅ⲡⲩⲗⲏ e ⲛ̅ⲛ̅ⲁϩⲟⲣⲁⲧⲟⲥ.
- Pendências: lote dos capítulos 2 a 6; nota 23 do vault (F110).

## 24/12/2026: Pistis Sophia, tempo segundo com foi ... que no livro inteiro (F124)

- Walber leu o relato da consulta a Steindorff e respondeu: "mantenha \"foi ... que\" no livro inteiro". Registrado como F124 em DECISOES.md.
- Atualizados: nota PS1-N12, seção 7 da conferência do capítulo 1, pendência ps-1-10 do REVISAO-PENDENTE.md (decidida), linha de convenções do capítulo no GLOSSARIO.md, FONTE.md da gramática, PROGRESSO.md, plano e nota de passagem. A sessão do lote 2 a 6 foi avisada.
- Capítulo 1 remontado (51 frases, 10 trocas, 39 notas, 0 avisos). Nenhuma palavra da tradução mudou.

## 24/12/2026: Evangelho de Tomé, lote 2, páginas 38 a 42

- Unidades: 38,1 a 42,35, do dito 23 ao começo do 57; 172 linhas, 76 notas. Arquivos: tome-38.md a tome-42.md e, em _trabalho, dados, análise e ficha de conferência de cada página.
- Fonte: texto digital de Dilley, conferido em imagem com Layton, p. 64 a 74 / PDF 69 a 79. Cinco diferenças de letra (38,13, 41,13, 41,19, 41,21 e 41,23): o copta mostrado é o de Layton (F121), a forma recebida fica em original_recebido, e o português não muda. Em 41,13 o arquivo recebido tem um o latino no lugar do copta; há outra letra latina em 46,20, para o lote 3.
- Grego: P. Oxy. 1 e 655, só as letras conservadas (Attridge, p. 117-124 / PDF 122-129), em nota: ditos 24 e 26 a 39. Diferenças de sentido anotadas: jejuar ao mundo, sem Deus no dito 30, pátria no 31, um ouvido só no 33 e o dito 36 mais longo.
- Consultas em imagem: Azevedo, Abbott-Smith e Steindorff, com página nas notas e na análise; LSJ para πτῶμα e πάλιν; Takla só como apoio, para ϫⲟⲡϫⲡ.
- Conferência palavra por palavra: 6, 4, 8, 9 e 7 ⲁⲩⲱ, cada um com o seu "e"; os outros "e" estão explicados nas fichas. Apoio inglês lido sem achar omissão.
- Leitor independente (Fable 5.2): 21 propostas em tome-38-42-leitor-independente.md, conferidas uma a uma na fonte. No texto entraram: que está em vós (42,5-6), não se tornará digno (42,29), traz para fora (41,5) e lançam vinho (41,19 e 41,21). Não entraram: elevar-se em 41,12 e o peso no complemento em 39,15; o motivo está nas fichas das páginas 41 e 39. O § 328 do Steindorff (p. 154 / PDF 180) traz quase a mesma frase de 39,15 e a lê como habitual simples.
- Tempo segundo: no Tomé fica traduzido como passado, presente ou futuro simples, com nota (T38-N12); a F124 vale só para a Pistis Sophia.
- Nomes novos: Iohannes, o Batista, Adam e Israel; no leitor, João, Adão e Israel. Nos dois lugares em que aparece, o nome Iohannes o Batista é cortado pelo fim da linha do códice, e por isso a tabela do leitor tem só Iohannes. Termos novos no GLOSSARIO.md.
- Leitores: tome-leitura.html e tome-leitura-fluida.html gerados; os dos outros seis livros saíram idênticos (L104). A estante passou de 6 para 11 páginas.
- Pendências para Walber: maiúscula em filho (40,1 e 40,28) e em espírito santo (40,29), que a F119 não cobre. Em REVISAO-PENDENTE: 39,34 e 41,9.
- Resposta de Walber no mesmo dia: Filho com maiúscula em 40,1 e 40,28 (F125) e Espírito Santo com maiúsculas em 40,29 (F126).

## 24/12/2026: Pistis Sophia, lote 2, capítulos 2 a 6

- Unidades: 2:1 a 6:13; 27, 13, 18, 2 e 13 frases (73), 745 palavras, 52 notas. Arquivos: pistis-sophia-002.md a pistis-sophia-006.md e, em _trabalho, rascunho, cabeçalho, dados, análise, avisos e ficha de conferência de cada capítulo. O montar.py termina com 0 avisos nos cinco.
- Fonte: texto digital do Coptic Scriptorium, conferido antes da tradução na imagem de Schmidt (Brill), p. 4, l. 12, a p. 9, l. 22 / PDF 28 a 38, com o aparato. Cinco trocas de leitura (F37), cada uma com página e linha: 2:13 (p. 5, l. 3), 3:9 (p. 6, l. 11), 4:2 (p. 6, l. 25), 6:5 (p. 8, l. 20 e 21) e 6:11 (p. 9, l. 12). Nenhuma muda o sentido. As demais diferenças (pontos, traços, marcas de página do códice) estão listadas em cada capítulo.
- Consultas em imagem: Azevedo, com a página de cada verbete na análise e nas notas; Strong pela camada de texto e LSJ por arquivo e identificador para os termos gregos; Steindorff para o conjuntivo, o infinitivo causativo, o finalis, o ainda não e a oração de tempo (§ 280-281, 307, 308-309, 315-316, 496-497). O dicionário boáirico da pasta entrou só como apoio, em 4:16. Verbetes vindos da sessão do Evangelho de Tomé e não reabertos estão ditos no glossário.
- Conferência palavra por palavra: 13, 10, 13, 2 e 10 ⲁⲩⲱ (48), cada um com o seu "e"; os outros "e" (ⲙⲛ̅ entre nomes, conjuntivo) estão explicados nas fichas. Constância com o capítulo 1 conferida pela lista de lemas (L142).
- Apoio inglês (MacDermot pela camada de texto e o inglês da fonte digital), lido depois do português: nenhuma omissão. Mudaram com o apoio: deixei em 6:12 (ⲕⲱ também é deixar; Azevedo p. 36 / PDF 82) e por sua vez em 6:5. As diferenças de interpretação mantidas têm nota.
- Leitor independente (um agente, cerca de 23 minutos): 15 propostas em pistis-sophia-002-006-leitor-independente.md, conferidas uma a uma na imagem e nos dicionários. No texto entraram: parêntese de Tobe em 3:7 (F11); pensavam que talvez vão enrolar o mundo (3:10); em que ele existe (4:7); que eles ficaram perturbados (5:2); e ainda (6:2); o que são, por sua vez (6:5); ainda não me enviou a minha vestimenta o último mistério, que é o vigésimo quarto mistério (6:11). Nas notas: a emenda do aparato da p. 7, l. 21, e a ordem de 4:16; as três leituras de 4:17; o dicionário boáirico em 4:16; a segunda coluna da página ⲇ do códice. Não entraram: os paralelos com os evangelhos que a edição de MacDermot indica (não conferidos contra o grego).
- Tempo segundo: foi ... que em 2:11, 2:12, 3:6 e 6:5 (F124).
- Nomes: nenhum nome novo de pessoa. Tobe, rabi e o monte das Oliveiras têm a mesma forma no estudo e no leitor, e a tabela de nomes do leitor não mudou (só Iesous, Jesus). Termos novos no GLOSSARIO.md.
- Leitores: pistis-sophia-leitura.html e pistis-sophia-leitura-fluida.html gerados com os seis capítulos; estante gerada de novo.
- Pendências para Walber: em REVISAO-PENDENTE, 4:16 (arremesso [?]) e, sem marca no texto, 4:17, 2:8, 6:2 e 6:5. Decidir se os paralelos com os evangelhos entram em nota.
- Não conferido: Petermann (1851), a tradução alemã de Schmidt e o dicionário de Crum, que não estão na pasta; a p. 191 do Steindorff citada pelo leitor em 6:5; MacDermot só pela camada de texto.
- Tempo real do lote: cerca de 1 h 30 min (das 14:20 às 15:50), do começo ao commit, com 23 minutos do leitor independente. Plano atualizado (etapa 6 em andamento). Nada enviado ao GitHub.
- Resposta de Walber no mesmo dia: os paralelos com os evangelhos ficam fora das notas (F127).

## 24/12/2026: Evangelho de Tomé, lote 3, páginas 43 a 47

- Unidades: 43,1 a 47,34, do fim do dito 57 ao começo do 86, que segue na página 48; 171 linhas, 72 notas. Arquivos: tome-43.md a tome-47.md e, em _trabalho, dados, análise e ficha de conferência de cada página.
- Fonte: texto digital de Dilley, conferido em imagem com Layton, p. 74 a 84 / PDF 79 a 89. Sete diferenças de letra (43,11, 44,28, 45,32, 45,33, 46,20, 47,2 e 47,10): o copta mostrado é o de Layton (F121), a forma recebida fica em original_recebido, e o português não muda. Em 46,20 o arquivo recebido tem uma letra latina na correção do copista.
- Grego: P. Oxy. 1, linhas 27 a 30 (Attridge, p. 119-120 / PDF 124-125), que traz o fim do dito 77 junto ao dito 30, em nota. Do dito 78 em diante não há fragmento grego conhecido, segundo Layton (p. 82 / PDF 87).
- Consultas em imagem: Azevedo e Abbott-Smith, com página nas notas e na análise; LSJ para ζιζάνιον e χρήστης; Takla para ϫⲱⲧ (PDF 169).
- Conferência palavra por palavra: 3, 4, 2, 3 e 8 ⲁⲩⲱ, cada um com o seu "e"; os outros "e" estão explicados nas fichas. Lista por lema antes do leitor (L142). Apoio inglês lido sem achar omissão.
- Leitor independente (Fable 5.2): 30 propostas em tome-43-47-leitor-independente.md, conferidas uma a uma na fonte; resultado na seção 9 de cada ficha. No texto entraram: bebedouro no lugar de poço (46,10), um "e" para cada verbo em 44,5-6, para dentro de um repouso (43,21), sobre um leito (43,24), farei jantar (44,24), disse-o (45,8), no outro (45,11), para que (46,2 e 46,8), para fora (46,9), não há ninguém (46,10), estão manifestas (47,20), não [provaria] (47,33) e colchetes em 43,12, 45,26, 46,12 e 46,21. Aceita só em parte: o tempo de era um sábio (46,17) fica, com nota.
- 46,10: a primeira versão trazia poço [?], que é a correção de outros editores. Layton explica a palavra do códice pela forma saídica ϭⲱⲧ e pela boáirica ϫⲱⲧ; o Azevedo e o Takla registram as duas como bebedouro. A dúvida saiu do texto, e poço ficou na nota (L144).
- Nomes novos: Salome (Salomé) e Ioudaia (Judeia no leitor). Termos novos no GLOSSARIO.md.
- Leitores: tome-leitura.html e tome-leitura-fluida.html gerados; os dos outros livros saíram idênticos (L104). A estante passou de 11 para 16 páginas.
- Resposta de Walber em 25/12/2026: senhor com minúscula em 46,8 (F128). Em REVISAO-PENDENTE: 43,14, 43,26, 43,32, 45,9, 45,24 e 46,11.

## 24/12/2026: Pistis Sophia, lote 3, capítulos 7 a 11

- Unidades: 7:1 a 11:6; 27, 8, 2, 25 e 6 frases (68), 1.429 palavras, 54 notas. Arquivos: pistis-sophia-007.md a pistis-sophia-011.md e, em _trabalho, rascunho, cabeçalho, dados, análise, avisos e ficha de conferência de cada capítulo. O montar.py termina com 0 avisos nos cinco.
- Fonte: texto digital do Coptic Scriptorium, conferido antes da tradução na imagem de Schmidt (Brill), p. 9, l. 22, a p. 21, l. 11 / PDF 38 a 62, com o aparato. Dezesseis trocas de leitura (F37), com página e linha na tabela de cada capítulo: 7:2, 7:3, 7:11, 7:14, 7:19, 8:4, 8:6, 9:1, 10:2, 10:3, 10:4, 10:7, 10:8, 10:9, 10:11 e 10:15. O leitor independente conferiu as 16 de novo na imagem. As que pesam no sentido: 7:14 (doze forças dos doze salvadores), 8:4 (todos os éons), 9:1 (consumação, não lavagem), 10:3 e 10:4 (tu, não ele).
- Consultas: Azevedo e Abbott-Smith em imagem, com a página de cada verbete na análise e nas notas; Strong pela camada de texto; LSJ por arquivo e identificador; Steindorff § 287 (p. 138 / PDF 164) para o futuro II; dicionário boáirico só como apoio, em 10:5.
- Conferência palavra por palavra: 24, 14, 7, 35 e 13 ⲁⲩⲱ (93), cada um com o seu "e"; os outros "e" estão explicados nas fichas. Lista por lema antes do leitor (L142); frases negativas de dicionário reabertas antes do leitor (L143).
- Apoio inglês (MacDermot pela camada de texto e o inglês da fonte digital), lido depois do português: nenhuma omissão. Mudaram com o apoio: esperamos por ti (10:5 e 10:20) e ainda é mais um pouco de tempo (9:1 e 10:24).
- Leitor independente (um agente, cerca de 17 minutos): 20 propostas em pistis-sophia-007-011-leitor-independente.md, conferidas uma a uma e aceitas. No texto: d[os] doze salvadores (7:6 e 7:14); no ventre (7:7); que os arcontes da altura trarão (7:8); na esfera (8:3); porque é por meio de vós que o mundo será salvo (8:8); um só (10:3); [A] primeira (10:12); não [o] tendo sabido (10:19 e 11:4); a grande luz que existe em mim (11:2). Nas notas: a correção do copista em 11:1, que estava descrita ao contrário; a citação do LSJ em 7:22; e acréscimos nas listas de diferenças.
- Lote anterior: 6:2 passou de a grande luz que és para a grande luz que existe em ti, porque tem a mesma construção de 11:2. A outra leitura fica em PS6-N02.
- Erros meus achados antes do leitor: remissões a frases e notas dos capítulos 1 a 6 escritas de memória e erradas, corrigidas por script; uma cópia errada em 7:19 que passou pela primeira conferência de imagem (L145).
- Nomes novos: Gabriel, Elisabet (Isabel), Iohannes (João), Iao, Helias (Elias), Christos (Cristo), Maria, Barbelo e Sabaoth, com as formas do leitor na tabela pistis-sophia.tsv. Termos novos no GLOSSARIO.md.
- Leitores: pistis-sophia-leitura.html e pistis-sophia-leitura-fluida.html gerados com os onze capítulos; estante gerada de novo; os leitores dos outros livros saíram idênticos.
- Ferramenta: montar.py aceita troca de mais de uma palavra, escreve [...] onde a fonte marca falta de texto e diz quando não há troca.
- Pendências para Walber: em REVISAO-PENDENTE, 10:2 (cinco [?]) e, sem marca no texto, 7:19, 10:4 e 11:1.
- Não conferido: Petermann (1851), a tradução alemã de Schmidt e o dicionário de Crum, que não estão na pasta; a imagem do códice; MacDermot só pela camada de texto.
- Tempo real do lote: cerca de 1 h 5 min de trabalho (das 16:04 às 16:17 e das 18:47 às 19:40), com 17 minutos do leitor independente. Plano atualizado. Nada enviado ao GitHub.

## 25/12/2026: Pistis Sophia, lote 4, capítulos 12 a 16

- Unidades: 12:1 a 16:3; 8, 6, 8, 12 e 3 frases (37), 643 palavras, 33 notas. Arquivos: pistis-sophia-012.md a pistis-sophia-016.md e, em _trabalho, rascunho, cabeçalho, dados, análise, avisos e ficha de conferência de cada capítulo. O montar.py termina com 0 avisos nos cinco.
- Fonte: texto digital do Coptic Scriptorium, conferido antes da tradução na imagem de Schmidt (Brill), p. 21, l. 11, a p. 26, l. 9 / PDF 62 a 72, com o aparato. Sete trocas de leitura (F37): 12:6; 14:3 (duas); 14:4 (duas); 15:4 e 15:9. A que pesa no sentido: 14:4, os anjos dos éons, e não os anjos e os éons. O leitor independente conferiu as sete de novo na imagem e não achou outra diferença.
- Consultas: Azevedo em imagem, com a página de cada verbete na análise e nas notas; Strong pela camada de texto; LSJ por arquivo e identificador; Steindorff § 312, 408 e 485 (futuro III negativo, para que, condicional), § 95 e 150 (artigo) e § 319 e 320 (mais-que-perfeito).
- Conferência palavra por palavra: 10, 9, 16, 13 e 4 ⲁⲩⲱ (52), cada um com o seu "e". Lista por lema dos capítulos 1 a 16 e remissões tiradas por script antes do leitor (L142, L145): nenhuma remissão quebrada.
- Apoio inglês (MacDermot pela camada de texto e o inglês da fonte digital), lido depois do português: nenhuma omissão e nenhuma mudança.
- Leitor independente (um agente, cerca de 8 minutos): 14 propostas em pistis-sophia-012-016-leitor-independente.md, conferidas uma a uma e aceitas. No texto: uma terça parte da força de todos eles (15:5) e o sujeito Ieou antes do verbo (15:12). Nas notas e na análise: duas páginas do Azevedo e um parágrafo do Steindorff citados errado, e leituras alternativas que faltavam.
- Nomes novos: Adamas e Ieou, na tabela pistis-sophia.tsv. Termos novos no GLOSSARIO.md.
- Leitores: pistis-sophia-leitura.html e pistis-sophia-leitura-fluida.html gerados com os dezesseis capítulos; estante gerada de novo.
- Pendências para Walber: em REVISAO-PENDENTE, sem marca no texto, 14:8, 15:3, 15:5 a 15:8 e 15:9.
- Não conferido: Petermann (1851), a tradução alemã de Schmidt e o dicionário de Crum, que não estão na pasta; a imagem do códice; MacDermot só pela camada de texto.
- Tempo real do lote: cerca de 25 minutos (das 0:46 às 1:11). Plano atualizado. Nada enviado ao GitHub.

## 25/12/2026: Evangelho de Tomé, lote 4, páginas 48 a 51 e título final

- Unidades: 48,1 a 51,28, do fim do dito 86 ao 114, com o título (51,27-28); 134 linhas, 53 notas. Arquivos: tome-48.md a tome-51.md e, em _trabalho, dados, análise e ficha de conferência de cada página. O texto inteiro do tratado, 32,10 a 51,28, está em rascunho.
- Fonte: texto digital de Dilley, conferido em imagem com Layton, p. 84 a 92 / PDF 89 a 97. Seis diferenças de letra (48,30, 49,3, 49,20, 50,3, 50,8 e 51,3) em que o copta mostrado é o de Layton (F121); a de 51,3 muda o sentido: aqueles que ele quer. Em 50,9 Dilley tem ⲁⲩⲱ, e, e Layton não; resta dúvida, e fica a forma de Dilley (F37). Os acréscimos de editor em 48,30, 49,32 e 51,14 não entram no texto.
- Consultas em imagem: Azevedo e Abbott-Smith, com página nas notas e na análise. Coptic Dictionary Online para três palavras: ϭⲗⲙⲉⲉⲓ, jarro (C7662), que não está no Azevedo nem no Takla; ⲥⲁⲉⲓⲣ (C3685); ⲉϣⲱ (C767).
- Conferência palavra por palavra: 10, 3, 6 e 4 ⲁⲩⲱ, cada um com o seu "e"; os outros "e" estão explicados nas fichas. Lista por lema antes do leitor (L142). Apoio inglês lido depois do português, sem achar omissão.
- Leitor independente (Fable 5.2): 20 propostas em tome-48-51-leitor-independente.md, conferidas uma a uma na fonte; resultado na seção 9 de cada ficha. No texto entraram: porcas no lugar de porcos (48,32), não os lancem (48,31), na vossa mão (48,10), [oc]ultou-o (49,4), fez disso (49,5), dei[xa] (50,5), eis[-o] (51,15-16) e o lugar do [?] em 51,8. Nas notas: o aparato de 49,13 e de 50,1, que eu tinha lido mal, e a diferença de 50,9, que eu não tinha visto. Não aceita: tirar no chão de 49,14, porque o Azevedo dá esse sentido (p. 20 / PDF 66).
- Nome novo: Kaisar (César no leitor). Termos novos no GLOSSARIO.md.
- Leitores: tome-leitura.html e tome-leitura-fluida.html gerados; os dos outros livros saíram idênticos (L104). A estante passou de 16 para 20 páginas.
- Resposta de Walber em 25/12/2026: Deus em 49,30 (F129) e filho do homem com minúscula em 48,2 (F130), pai e mãe com minúscula em 49,32-50,1 e 50,17 (F131). Em REVISAO-PENDENTE: 49,4, 50,9, 51,4-5 e 51,8.

## 25/12/2026: Pistis Sophia, lote 5, capítulos 17 a 21

- Unidades: 17:1 a 21:22; 5, 22, 7, 5 e 22 frases (61), 701 palavras, 41 notas. Arquivos: pistis-sophia-017.md a pistis-sophia-021.md e, em _trabalho, rascunho, cabeçalho, dados, análise, avisos e ficha de conferência de cada capítulo. O montar.py termina com 0 avisos nos cinco.
- Fonte: texto digital do Coptic Scriptorium, conferido antes da tradução na imagem de Schmidt (Brill), p. 26, l. 10, a p. 32, l. 4 / PDF 72 a 84, com o aparato. Três trocas de leitura (F37): 17:5 (falta porque na fonte), 18:1 (ⲛⲁⲛ por extenso) e 18:16 (Sabaoth com a letra certa). O leitor independente conferiu as três de novo na imagem e não achou outra diferença no texto.
- Consultas: Azevedo e Abbott-Smith em imagem, com a página de cada verbete na análise e nas notas; Strong pela camada de texto; LSJ por arquivo e identificador.
- Conferência palavra por palavra: 0, 6, 3, 2 e 19 ⲁⲩⲱ (30), cada um com o seu "e". Remissões, números do LSJ e os casos da L146 tirados por script antes do leitor. O script mostra se a remissão existe; três remissões que existiam mas apontavam a frase errada foram achadas pelo leitor (P15).
- Apoio inglês (MacDermot pela camada de texto e o inglês da fonte digital), lido depois do português: nenhuma omissão. Mudaram com o apoio, depois de reler o verbete: do seu ventre (18:15), cumprir-se (21:3) e completar-se [?] (21:19).
- Leitor independente (um agente, cerca de 8 minutos): 18 propostas em pistis-sophia-017-021-leitor-independente.md, conferidas uma a uma e aceitas. No texto: tu o dizes para que compreendamos (18:2); a raça dos homens antes do verbo (18:6) e os anjos também (18:6 e 20:3); sobre esta palavra (18:14); foi a teu respeito que profetizou (18:17); eles que são Keme (18:20); adorou os seus pés (19:4); fiz voltarem-se (21:4); o cálculo, os efeitos e o percurso deles (21:7, 21:8 e 21:13); ficarão em um grande engano (21:15); o seu próprio percurso (21:22). Nos registros: o lugar de uma mudança de coluna e os números dos cadernos, que o aparato informa e não estão na margem do impresso.
- Nomes novos: Mariham (Maria), Esaias (Isaías) e Keme (Egito), na tabela pistis-sophia.tsv. Termos novos no GLOSSARIO.md.
- Leitores: pistis-sophia-leitura.html e pistis-sophia-leitura-fluida.html gerados com os vinte e um capítulos; estante gerada de novo.
- Pendências para Walber: em REVISAO-PENDENTE, 18:22, 20:4 e 21:19, com marca no texto; 18:15 e 18:21, sem marca.
- Não conferido: o texto de Isaías a que o capítulo 18 se refere; Petermann (1851), a tradução alemã de Schmidt e o dicionário de Crum, que não estão na pasta; a imagem do códice; MacDermot só pela camada de texto.
- Tempo real do lote: cerca de 30 minutos (das 1:11 às 1:40). Plano atualizado. Nada enviado ao GitHub.

## 25/12/2026: Evangelho de Tomé, conferência final das 20 páginas (etapa 10)

- Unidades: 32,10 a 51,28 inteiro; 670 linhas, 281 notas, 114 ditos. Relatório em 05-traducao/nag-hammadi/01-evangelho-de-tome/_trabalho/conferencia-final/RELATORIO.md, com o script conferir-forma.py e o resultado dele, 0 erros.
- Conferências: forma por script; Dilley contra a imagem de Layton, palavra por palavra, nas páginas 32 a 47 (PDF 57 a 89), sem palavra a mais ou a menos fora dos registros; português contra a glosa da análise nas mesmas páginas; concordância de 707 lemas no tratado inteiro; cabeçalhos dos 20 arquivos.
- Texto mudado em quatro linhas: Disse-lhes (36,28) e Disse (36,35), como nas outras ocorrências; recolhem no lugar de apanham (40,32), o verbo de 34,6, com o Azevedo p. 38 / PDF 84 aberto em imagem; ponto final em 42,35. Nota T41-N09 completada; estado da página 32 atualizado.
- Glossário: 16 linhas novas, com 18 termos; dezessete estavam nas listas das páginas e não tinham chegado ao glossário.
- Leitores: tome-leitura.html e tome-leitura-fluida.html gerados. O gerador tocou também no leitor da Pistis Sophia e na estante, por causa dos capítulos novos da outra sessão; esses dois arquivos ficaram fora deste commit.
- Não refeito: os verbetes já citados nas análises. Os 11 [?] continuam em REVISAO-PENDENTE.
- Tempo real: cerca de 15 minutos, contra 45 previstos. Plano atualizado. Nada enviado ao GitHub.

## 25/12/2026: Pistis Sophia, lote 6, capítulos 22 a 26

- Unidades: 22:1 a 26:6; 8, 11, 5, 21 e 6 frases (51), 658 palavras, 39 notas. Arquivos: pistis-sophia-022.md a pistis-sophia-026.md e, em _trabalho, rascunho, cabeçalho, dados, análise, avisos e ficha de conferência de cada capítulo. O montar.py termina com 0 avisos nos cinco.
- Fonte: texto digital do Coptic Scriptorium, conferido antes da tradução na imagem de Schmidt (Brill), p. 32, l. 5, a p. 37, l. 5 / PDF 84 a 94, com o aparato. Duas trocas de leitura (F37): 25:2 (divisão das palavras: ir em busca, e não luz) e 26:5 (Melchisedek com a letra do impresso). O leitor independente conferiu as duas de novo na imagem.
- Consultas: Azevedo e Abbott-Smith em imagem, com a página de cada verbete na análise e nas notas; Strong pela camada de texto; LSJ por arquivo e identificador.
- Conferência palavra por palavra: 3, 9, 3, 31 e 20 ⲁⲩⲱ (66), cada um com o seu "e". Remissões, números do LSJ e os casos da L146 tirados por script antes do leitor.
- Apoio inglês (MacDermot pela camada de texto e o inglês da fonte digital), lido depois do português: nenhuma omissão e nenhuma mudança no texto; três notas ganharam uma leitura alternativa (23:4, 25:13 e 26:5).
- Leitor independente (um agente, cerca de 6 minutos): 15 propostas em pistis-sophia-022-026-leitor-independente.md, conferidas uma a uma e aceitas; três entraram com outra redação (25:10; 26:1 e 26:6; 26:5). No texto: sejam recolhidos (23:11); estavam sem colchetes (25:6); a ordem de 25:10; costumam lançá-las (25:21); permanecendo [nisso] (26:1 e 26:6); os círculos deles e de dentro do sopro (26:5); a negação repetida nos quatro verbos (26:6), a mais importante, porque sem ela o português dizia o contrário.
- Nomes novos: Filippos (Filipe) e Melchisedek (Melquisedeque), na tabela pistis-sophia.tsv. Termos novos no GLOSSARIO.md.
- Leitores: pistis-sophia-leitura.html e pistis-sophia-leitura-fluida.html gerados com os vinte e seis capítulos; estante gerada de novo.
- Pendências para Walber: em REVISAO-PENDENTE, 25:12 e 26:6, com marca no texto; 23:11, 25:18 e 26:5, sem marca.
- Não conferido: Petermann (1851), a tradução alemã de Schmidt e o dicionário de Crum, que não estão na pasta; a imagem do códice; MacDermot só pela camada de texto.
- Tempo real do lote: cerca de 25 minutos (das 1:51 às 2:16). Plano atualizado. Nada enviado ao GitHub.

## 25/12/2026: Evangelho de Tomé, balanço (etapa 11)

- Entrega: 05-traducao/nag-hammadi/01-evangelho-de-tome/balanco.md, com as nove partes pedidas em LICOES.md. Estado: rascunho conferido; aprovação de Walber pendente (etapa 12).
- Conferência do balanço: contagens por script nos dados das páginas; as notas citadas existem e dizem o que o balanço afirma; os commits existem; as 14 dúvidas do Tomé seguem abertas em REVISAO-PENDENTE; o português das 670 linhas é igual nos dados e no leitor corrido, fora a forma dos nomes e as reticências das lacunas. Resultado das 105 propostas refeito pela seção 9 das vinte fichas: 90 aceitas, 8 em parte, 3 decididas por Walber e 4 não aceitas.
- Corrigido no caminho: T32-N02 e T32-N07 e duas linhas do glossário, que ainda tratavam o vivente, o Todo e a forma do nome Jesus como escolhas em aberto (F116); o registro das diferenças da página 49, porque em 49,20 só a letra de Layton dá matar. Azevedo p. 165 e 166 / PDF 211 e 212 abertos em imagem: não há verbete para a forma de Dilley. O texto português não mudou.
- Registros: L151 e o parágrafo do Tomé em LICOES.md; CATALOGO.md com o estado do livro e o uso do Azevedo, do Abbott-Smith e do Takla; plano atualizado. conferir-forma.py acusa agora nota com pergunta já respondida; resultado, 0 erros.
- Tempo real: cerca de 5 minutos, contra 45 previstos. Nada enviado ao GitHub.

## 25/12/2026: Evangelho de Tomé, aprovação de Walber (etapa 12)

- Resposta de Walber à pergunta "Você aprova o Evangelho de Tomé como está?": "Aprovo o texto" (F132). O plano do livro está encerrado.
- Registrado: estado das páginas 32 a 51, cinco títulos do glossário, balanço, lições, catálogo, progresso, plano e os textos de apresentação da versão de estudo e do leitor corrido. O texto português não mudou.
- Continuam abertas as 14 dúvidas do Tomé em REVISAO-PENDENTE (F28). Continuam sem decisão a entrada do texto copta digital no git e a nota 23 do vault pessoal.
- Nada enviado ao GitHub.

## 25/12/2026: nota 23 do vault pessoal, Evangelho de Tomé

- Com a resposta de Walber "Pode atualizar", a nota Claude Code/23 - Projeto Escrituras.md recebeu o estado do Tomé, seis lições do livro em cinco itens, os dicionários e as edições usados e o script de conferência. A linha da Pistis Sophia não foi tocada. A interface de linha de comando do Obsidian está desligada; a gravação foi direta no arquivo, com cópia antes e comparação depois.
- CATALOGO.md, seção 12.4: índices do Codex II,2-7 no fim do volume I (PDF 265 em diante).

## 25/12/2026: Evangelho de Tomé, texto copta no git (F133)

- Entraram no git thomas_gospel.xml e FONTE.md, sem alteração; o SHA-256 do arquivo guardado no git é o do FONTE.md.

## 25/12/2026: envio do Tomé e da Pistis Sophia ao GitHub (F134)

- Antes do envio: nenhuma senha ou chave conhecida achada nos commits a enviar; a montagem do site foi testada numa cópia do commit, com a estante e os sete leitores.

## 25/12/2026: Pistis Sophia, lote 7, capítulos 27 a 31

- Unidades: 27:1 a 31:6; 13, 8, 8, 10 e 6 frases (45), 1.224 palavras, 63 notas. Arquivos: pistis-sophia-027.md a pistis-sophia-031.md e, em _trabalho, rascunho, cabeçalho, dados, análise, avisos e ficha de conferência de cada capítulo. O montar.py termina com 0 avisos nos cinco.
- Fonte: texto digital do Coptic Scriptorium, conferido na imagem de Schmidt (Brill), p. 37, l. 5, a p. 46, l. 22 / PDF 94 a 112, com o aparato. Doze trocas de leitura (F37): 27:8 (duas); 28:4; 28:7; 30:3; 30:6; 30:8; 30:9 (três); 31:2 e 31:4. As que pesam no sentido: 30:6, querendo ser senhor, e não quis; 31:2, não tinha sabido; 31:4, o décimo segundo éon, e não os doze. A de 31:4 escapou da primeira conferência e só apareceu na comparação com a página inglesa, que tem nota sobre o ordinal; a linha foi ampliada, e a troca segue o copta do impresso. O leitor independente conferiu as doze de novo.
- Os capítulos 30 e 31 foram lidos inteiros contra o impresso duas vezes: pelo agente, antes da tradução, e pelo leitor.
- Consultas: Azevedo em imagem, com a página de cada verbete na análise e nas notas; Strong pela camada de texto; LSJ por arquivo e identificador.
- Conferência palavra por palavra: 28, 14, 6, 17 e 11 ⲁⲩⲱ (76), cada um com o seu "e". Remissões, números do LSJ e os casos da L146 tirados por script antes do leitor, e as remissões lidas pelo sentido.
- Apoio inglês (MacDermot pela camada de texto e o inglês da fonte digital), lido depois do português: nenhuma omissão. Diferenças mantidas nas fichas de conferência de 27, 30 e 31.
- Leitor independente (um agente, cerca de 9 minutos): 21 propostas em pistis-sophia-027-031-leitor-independente.md, conferidas uma a uma e aceitas; três entraram com outra redação (27:8, 31:3 e a nota de 31:4). O que mais mudou: o ela e o ele escritos onde o verbo copta marca o gênero e o português deixava ler outro sujeito (29:5, 30:6, 30:8, 30:9); dentro do lugar, no lugar de no lugar de, que se lia em vez de (30:2, 30:3); abandonou os mistérios deles (30:4); tirar da Sophia (31:6).
- Nomes novos: Pistis Sophia e Sophia, Authades e Ialdabaoth, na tabela pistis-sophia.tsv. A forma Authades, como nome, é proposta do agente, à espera de Walber. Termos novos no GLOSSARIO.md.
- Leitores: pistis-sophia-leitura.html e pistis-sophia-leitura-fluida.html gerados com os trinta e um capítulos; estante gerada de novo.
- Pendências para Walber: em REVISAO-PENDENTE, 31:3, com marca no texto; 27:6, 29:3, 29:4 e 31:4, sem marca.
- Não conferido: Petermann (1851), a tradução alemã de Schmidt e o dicionário de Crum, que não estão na pasta; a imagem do códice; MacDermot só pela camada de texto.
- Tempo real do lote: cerca de 35 minutos (das 8:41 às 9:15). Plano atualizado. Nada enviado ao GitHub: a ordem da F134 valeu só para o envio até o capítulo 26.

## 25/12/2026: Pistis Sophia, lote 8, capítulos 32 a 36

- Unidades: 32:1 a 36:16; 16, 18, 2, 7 e 16 frases (59), 1.512 palavras, 78 notas. Arquivos: pistis-sophia-032.md a pistis-sophia-036.md e, em _trabalho, rascunho, cabeçalho, dados, análise, avisos e ficha de conferência de cada capítulo. O montar.py termina com 0 avisos nos cinco.
- Fonte: texto digital do Coptic Scriptorium, conferido na imagem de Schmidt (Brill), p. 46, l. 22, a p. 60, l. 4 / PDF 112 a 140, com o aparato. Dezesseis trocas de leitura (F37): seis no capítulo 32, cinco no 33, uma no 34 e quatro no 35. Os cinco capítulos foram lidos inteiros contra o impresso, palavra por palavra, antes da tradução.
- Consultas: Azevedo em imagem, com a página de cada verbete na análise e nas notas; Abbott-Smith em imagem para Davi, Pedro, Sião, Judeia e Israel; Strong pela camada de texto; LSJ por arquivo e identificador (fonte/lsj-032-036.txt).
- Salmos: os capítulos 33 e 36 trazem em copta os salmos 68 e 70 da Bíblia grega (69 e 71 nas Bíblias que seguem o hebraico). A tradução segue o copta do manuscrito e não foi acertada com a Septuaginta nem com Almeida; algumas notas apontam onde o copta se afasta da forma conhecida, sem comparação sistemática.
- Conferência palavra por palavra: 56, 17, 0, 16 e 7 ⲁⲩⲱ (96), cada um com o seu "e". As remissões foram tiradas por script e lidas pelo sentido: cerca de quinze apontavam para a frase errada e foram corrigidas (L153).
- Apoio inglês (MacDermot pela camada de texto e o inglês da fonte digital), lido depois do português: nenhuma omissão.
- Leitor independente (um agente, cerca de 9 minutos): 22 propostas em pistis-sophia-032-036-leitor-independente.md, todas conferidas e aceitas, uma com outra redação. No texto mudaram catorze frases; as que pesam no sentido: 35:4, tirar toda a minha luz de mim (e não a luz que está em mim) e ela abandonou o seu mistério; 33:13, és tu que conheces; 33:7, senhor das forças passa a abrir o pedido seguinte; 36:9, profetizou a respeito dela. O leitor conferiu de novo na imagem as 16 trocas e não achou outra diferença; das páginas do Azevedo citadas, abriu 14, e as glosas conferem.
- Nomes novos: Daueid, Petros, Israel, Sion e Ioudaia, na tabela pistis-sophia.tsv. Termos novos no GLOSSARIO.md.
- Leitores: pistis-sophia-leitura.html e pistis-sophia-leitura-fluida.html gerados com os trinta e seis capítulos; estante gerada de novo.
- Pendências para Walber: Deus com maiúscula ou minúscula na Pistis Sophia (PS32-N27; a F129 decidiu só o Evangelho de Tomé); e, em REVISAO-PENDENTE, 32:10, 33:4, 33:8 e 35:4, com marca no texto; sem marca, 33:17 e 36:9.
- Não conferido: Petermann (1851), a tradução alemã de Schmidt, o dicionário de Crum e a edição da Septuaginta para os dois salmos; a imagem do códice; MacDermot só pela camada de texto.
- Tempo real do lote: cerca de 45 minutos (das 9:20 às 10:05). Plano atualizado. Nada enviado ao GitHub: a ordem da F134 valeu só para o envio até o capítulo 26.

## 25/12/2026: Pistis Sophia, Deus com maiúscula (F135)

- Walber escolheu a maiúscula para Deus nos salmos e em 32:16. O texto já estava assim, provisoriamente, e não mudou. Fecha a pendência do lote 8 sobre a PS32-N27.
- Atualizados: DECISOES.md, a nota PS32-N27, a linha do GLOSSARIO.md e os leitores gerados de novo. As dúvidas do REVISAO-PENDENTE.md continuam abertas. Nada enviado ao GitHub.

## 25/12/2026: Dictionary of Qumran Aramaic (Cook) integrado

- Walber pediu para integrar ao projeto o PDF Dictionary of Qumran Aramaic, de Edward M. Cook (Eisenbrauns, 2015). Cópia feita da pasta Downloads para 03-dicionarios/, com o nome recebido, como os demais arquivos desse tipo. O original continua em Downloads.
- Conferido: 290 páginas PDF; folha de rosto e dados editoriais nas páginas PDF 5-6; página impressa = PDF menos 24 (PDF 101 = p. 77, PDF 201 = p. 177); camada de texto com hebraico quadrado nos verbetes; SHA-256 registrado no CATALOGO.md, seção 3.5.
- O PDF fica fora do git pela regra do .gitignore. A obra tem direitos reservados: consultar e citar página, sem copiar verbetes para o texto final.
- Uso: léxico próprio do aramaico de Qumran, para 1QapGen, 4Q201 e os próximos textos aramaicos, ao lado do Jastrow. Nenhum verbete foi consultado nesta inspeção.

## 24/12/2026: exportação dos livros para o portal (F138)

- gerar.py ganhou o modo --exportar <pasta>. Ele para se houver texto, tabela de nomes ou leitor alterado sem commit, porque o arquivo exportado leva o número do commit.
- Conferência: o gerador antigo e o novo, rodados numa cópia da pasta, produziram a estante e os cinco leitores iguais byte a byte. A exportação trouxe 3.081 unidades.
- Nada mudou em 05-traducao.

## 25/12/2026: Regra da Comunidade, correções das auditorias do portal (F139)

- Fonte dos achados: auditorias independentes do Codex (24/12) e do Antigravity (25/12) no projeto do portal, avaliadas contra o hebraico de cada linha. Walber aprovou as 13 correções, com antes e depois.
- Mudaram 19 linhas: I,10; III,4.9.18.19; IV,15.21.22; V,12.18; VI,27; VII,16; VIII,17.22; IX,1; X,21.22; XI,1.6. O original não mudou.
- As notas dessas passagens dizem o que mudou e guardam a forma literal. O campo de análise dos dados, anterior à tradução, e os registros de conferência de 05 e 06/12 ficaram como foram escritos.
- Saíram quatro marcas [?]: VIII,17, VIII,22 e IX,1 (mão elevada) e XI,6 (sabedoria oculta). A de VI,27 continua. REVISAO-PENDENTE.md e GLOSSARIO.md atualizados.
- Nenhum dicionário foi aberto de novo. Em VI,27, o apoio é o paralelo de 1 Samuel 25:26.33; em III,4, o uso de מי נדה como água que purifica.
- Leitura de estudo, leitor e estante gerados de novo. Nada foi publicado.

## 25/12/2026: junção com o GitHub (F138 e F139)

- A pasta local estava 41 commits atrás do GitHub, que já tinha o Evangelho de Tomé e a Pistis Sophia. Os dois históricos foram juntados sem descartar nada.
- As decisões do portal tinham recebido os números F111 e F112, já usados no GitHub para o Evangelho de Tomé. Passaram a F138 e F139. As mensagens dos commits 37097b9 e c04676d ainda citam os números antigos.
- gerar.py --exportar pula os livros em copta, com aviso: o formato do portal ainda não os recebe.

## 25/12/2026: exportação do modelo do leitor para o portal (F140)

- gerar.py --exportar <pasta> passou a gravar também modelo/modelo.html, modelo/leitor.css e modelo/leitor.js, cópias das três peças do leitor. A exportação para se uma delas estiver alterada sem commit.
- Conferência: os cinco leitores exportados saíram iguais, byte a byte, aos que o portal já tinha; as três peças exportadas são iguais às desta pasta, com quebra de linha simples. Rodar gerar.py sem o modo de exportação não foi alterado.
- Nenhum texto mudou. Nada foi enviado ao GitHub.

## 26/12/2026: desvio do leitor da Vercel para o portal (F141)

- vercel.json ganhou nove regras de desvio: uma para cada um dos cinco livros que estão no portal, três para a estante e uma para todo o resto, que cobre Tomé e Pistis Sophia.
- As oito primeiras são definitivas. A última é temporária, porque o navegador guarda o desvio definitivo, e Tomé e Pistis Sophia devem ganhar página própria no portal.
- Conferência no computador, com o interpretador de regras da própria Vercel: os 13 endereços testados foram para o lugar esperado, e os seis destinos existem no portal. O link que aponta para um capítulo continua abrindo o mesmo capítulo.
- Marcadores e posição de leitura guardados no endereço da Vercel não passam para o portal.
- Nada mudou em 05-traducao. Walber autorizou o envio ao GitHub no mesmo dia ("Pode enviar").
