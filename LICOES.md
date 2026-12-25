# Lições para traduções futuras

Consultar este arquivo antes de iniciar outro material e ao retomar trabalho relacionado. Cada lição deve indicar o fato observado, sua evidência, como aplicá-la e seus limites. Uma preferência editorial só vira regra geral depois de aprovada por Walber e registrada em DECISOES.md.

## Lições já verificadas na preparação

### L001: preservar os arquivos antes de reorganizar

Data: 05/12/2026. Origem: Etapa 0.

Antes de excluir uma redundância, localizar o exemplar mantido. Antes de mover, registrar origem, destino, tamanho e SHA-256; depois comparar cada destino com seu registro. Na Etapa 0, os 52 arquivos movidos conservaram seu SHA-256.

Evidência: _arquivo-chatgpt/etapa-0-manifesto.json e a conferência registrada em PROGRESSO.md. Essa comparação prova a preservação dos bytes, não a correção editorial ou a qualidade da edição.

### L002: preservar também o conteúdo guardado no histórico

Data: 05/12/2026. Origem: Etapa 0.

A conversão automática de quebras de linha do git pode alterar o conteúdo registrado mesmo quando o arquivo local permanece intacto. Aplicar as regras de preservação de .gitattributes antes de incluir as fontes no histórico. Se já tiverem sido incluídas, atualizar o registro segundo essas regras e conferir os bytes armazenados.

Evidência: na conferência intermediária, o texto de Amos.txt guardado no histórico diferia do ZIP. Após o ajuste, os 45 arquivos do pacote coincidiram byte a byte também no commit de8fec2. Não reformatar originais para eliminar avisos de espaços ou fins de linha.

### L003: texto extraível de PDF ainda exige conferência de ordem e numeração

Data: 05/12/2026. Origem: preparação de 1QS, coluna I.

Conseguir extrair caracteres não comprova que linhas, números e colchetes saíram na ordem correta. Conferir a extração contra a imagem e reconstruir as unidades da fonte no arquivo de trabalho antes da análise linguística.

Evidência: amostra de 1QS na página impressa 70, página 95 do PDF da Study Edition. A imagem contém as linhas 1 a 26 da coluna I; a extração mistura a posição dos números com trechos de texto. Esta observação é de uma amostra, sem conclusão sobre a qualidade de toda a edição.

### L004: identificar a língua e o dialeto do dicionário

Data: 05/12/2026. Origem: catálogo e correção do método anterior.

O catálogo registra que os prompts antigos indicavam o Klein do inglês para validar hebraico. A decisão F7 fixa o Klein do hebraico. O catálogo também distingue o Azevedo saídico do Takla boáirico. Antes de uma consulta, confirmar que o dicionário corresponde à língua e, quando relevante, ao dialeto do texto.

Evidência: CATALOGO.md, seções 1 e 3.5; DECISOES.md, F7; AGENTS.md, método. São identificações e regras herdadas do levantamento, não consultas de verbetes realizadas nesta etapa. Ainda é obrigatório abrir cada verbete necessário e registrar a página.

### L005: índice de manuscritos não comprova disponibilidade do original

Data: 05/12/2026. Origem: consulta do índice da Study Edition.

A edição lista rolos bíblicos no índice, mas fornece para eles referências, sem transcrever seus textos originais. Antes de marcar um item como pronto, abrir sua entrada e confirmar que o original necessário está efetivamente disponível e legível.

Evidência: catálogo, seção 5; prefácio da edição, páginas impressas ix e xii; índice iniciado na página impressa 1311. A presença de uma entrada no índice, ou de uma tradução inglesa, não substitui o texto-base.

### L006: separar decisão, proposta e trabalho realizado

Data: 05/12/2026. Origem: escolha de 1QS e proposta de HTML.

Associar cada resposta à pergunta que a originou. A resposta A escolheu 1QS. A escolha entre as duas organizações de HTML permanece pendente. Manter essa diferença nos registros evita tratar uma proposta como aprovação e uma preparação como tradução concluída.

Evidência: DECISOES.md, F20 e solicitação de apresentação; DIARIO.md, escolha de 1QS. O HTML ainda não foi criado, e a coluna I ainda não foi traduzida. Estado histórico de 05/12/2026: em 06/12/2026 o pedido foi reiterado e a cópia HTML I-IX foi entregue, conforme L028; isso não transforma retroativamente aquela resposta A em aprovação de outra pergunta.


## Lições da primeira unidade de 1QS

As observações abaixo foram verificadas na coluna I em rascunho; não representam um balanço do material completo.

### L007: inventário de palavras ajuda a detectar letras acrescentadas

Data: 05/12/2026. A comparação entre o original recomposto e a extração de 1QS I detectou dois ו a mais em levitas. Conferir a imagem e comparar as palavras ajudou a retirar a normalização involuntária. Esse inventário não prova a ordem nem a tradução; as duas coisas precisam de revisão própria. Evidência: _trabalho/1qs-coluna-I-conferencia.md, na pasta da Regra da Comunidade.

### L008: registrar página impressa e página do PDF

Data: 05/12/2026. Nesta edição do Klein, a p. 28 corresponde ao PDF 44; na Study Edition, a p. 70 corresponde ao PDF 95. Registrar os dois números permitiu reencontrar os verbetes sem confundir os volumes. Não transferir esses deslocamentos a outras edições ou a todas as partes de um PDF. Evidência: arquivo de consultas da coluna I.

### L009: separar acepções antigas das modernas

Data: 05/12/2026. O Klein identifica algumas acepções como posteriores ou modernas. Em תכן, p. 702, aferir mantém o campo antigo de pesar e medir. Para תעודה, p. 710, as acepções modernas não bastam para decidir o uso técnico de Qumran. Esse trecho ficou como dúvida visível, sem decidir por semelhança com o apoio. Evidência: notas N6-N7 da entrega.

### L010: conservar o cancelamento sem pronunciá-lo

Data: 05/12/2026. A chave da edição distingue letras canceladas pelo copista, entre chaves, de restaurações do editor, entre colchetes. Em I,16 e I,25, foram preservadas as marcas do original e traduzida a leitura sem as letras canceladas. Antes de usar os sinais de outra edição, ler sua chave: uma mesma forma gráfica pode ter outra função. Evidência: nota N9 e chave da Study Edition, p. xxii, PDF 23.

### L011: a comparação não apaga a imagem nem o plural

Data: 05/12/2026. O rascunho direto foi preservado antes da comparação. מצרף continuou crisol, conforme Klein, p. 377, embora o apoio apresente a prova de forma mais abstrata. ישועות continuou no plural salvações, conforme o campo registrado na p. 265, sem restringi-lo automaticamente a vitórias. Divergência do apoio exige justificativa de língua e contexto; não é, por si, prova de erro nem de superioridade. Evidência: notas N9 e N11 e rascunho inicial.

### L012: colchetes portugueses não correspondem letra por letra aos hebraicos

Data: 05/12/2026. Em I,26, o ו restaurado integra um sufixo possessivo. Marcar pai[s] no português sugeria incorretamente uma restauração de plural. A forma foi corrigida para [nossos] pais. Quando uma palavra está parcialmente restaurada, explicar a convenção e assinalar no português a unidade de sentido correspondente. Evidência: rascunho inicial, versão conferida e nota N2.

## Balanço obrigatório ao fim de cada material

Material significa o livro ou tratado no testemunho escolhido. Capítulos, colunas e fragmentos são unidades de trabalho; suas ocorrências são registradas durante a tradução e reunidas no balanço do material.

Ao terminar a tradução e a revisão do material, criar balanco.md em sua pasta dentro de 05-traducao/[corpus]/[NN-livro]/. Registrar separadamente se a aprovação de Walber ainda estiver pendente. O balanço deve conter:

1. Identificação do texto, testemunho, edição, língua ou dialeto, unidades cobertas, datas e estado editorial.
2. Fontes e dicionários usados, com páginas, locais dos arquivos e referências às notas que sustentam as conclusões.
3. Escolhas difíceis e motivos, ambiguidades preservadas, variantes relevantes e limites das leituras.
4. Termos e nomes acrescentados ou alterados no glossário, com as ocorrências e os motivos de variação.
5. Erros encontrados e corrigidos, sua causa, alcance e a conferência que confirmou a correção.
6. Ajustes pedidos por Walber, com a decisão correspondente; separar preferências aprovadas de propostas ainda em discussão.
7. Lições reaproveitáveis, condições em que se aplicam e limites que impedem generalizá-las para outra língua, época ou manuscrito.
8. Dúvidas que continuam abertas e o que falta consultar. Uma dúvida permanece visível mesmo no encerramento de uma etapa.
9. Arquivos entregues e identificação do registro final no histórico; conferir a correspondência entre Markdown e HTML quando o HTML existir.

Depois, acrescentar aqui um resumo das novas lições com um identificador, data e link para o balanço. Atualizar PROGRESSO.md, GLOSSARIO.md e DECISOES.md quando houver conteúdo pertinente e registrar as alterações no histórico. Consultar essas lições no começo do material seguinte. Não transformar automaticamente uma escolha específica de um texto em regra para todos os demais.

## Materiais concluídos

Regra da Comunidade, 1QS: rascunho integral I-XI traduzido e conferido em 06/12/2026, 283 linhas textuais e dois espaços adicionais, 250 notas e 123 marcadores de dúvida em 106 linhas. Estilo de I aprovado na F26; revisão filológica e aprovação integral pendentes. [Balanço do rascunho](05-traducao/mar-morto/01-regra-da-comunidade/balanco.md). O encerramento não valida as dúvidas de F28.

Jubileus, texto crítico etíope de VanderKam (CSCO510), pela transcrição de Ran HaCohen conferida contra o impresso: rascunho integral do prólogo e dos capítulos 1 a 50 traduzido e conferido entre 07 e 09/12/2026, 1307 versículos, 1308 notas e 244 marcas [?] em 208 unidades. Estilo do capítulo 1 aprovado na F36; revisão filológica, nomes e aprovação integral pendentes. Lições L042 a L086. Revisão F49 de 09 a 10/12/2026: estado rascunho revisto, 185 marcas [?] em 165 unidades, regra e formas dos nomes aprovadas (F58), lições L087 a L095, L097 e L098. [Balanço atualizado](05-traducao/jubileus/01-edicao-comparada/balanco.md). O encerramento não valida as dúvidas de F28.

1 Enoque aramaico, testemunho 4Q201 (4QEna ar), Study Edition conferida em Milik 1976: rascunho conferido das colunas i a vi (1 Enoque 1:1-11:1) em 10/12/2026, 78 registros de linha (64 com letras aramaicas), 50 notas e 6 marcas [?]; paralelos 4Q202 e 4Q204 só em nota. Estilo da coluna i aprovado na F86 e rascunho aprovado na F87; nomes e dúvidas pendentes. Lições L100 a L104. [Balanço](05-traducao/mar-morto/03-enoque-aramaico/balanco.md). O encerramento não valida as dúvidas de F28.

Evangelho de Tomé, copta, Nag Hammadi II,2, pela edição digital de Dilley conferida na imagem de Layton: rascunho conferido das páginas 32 a 51 em 24 e 25/12/2026, 670 linhas, 114 ditos, 281 notas e 11 marcas [?]; 22 trocas de letra (F121); leitor independente em todos os lotes (105 propostas, 90 aceitas, 8 em parte). Estilo da página 32 aprovado na F116; texto, termos e nomes aprovados na F132. Lições L136, L137, L142, L144, L147, L149 e L151. [Balanço](05-traducao/nag-hammadi/01-evangelho-de-tome/balanco.md). O encerramento não valida as dúvidas de F28.


## Lições verificadas no lote 1QS II-III

Data: 05/12/2026. São lições de um lote em rascunho; o balanço final do material ainda não foi feito.

1. Nas páginas da Study Edition, o número interno pode aparecer no meio da linha impressa, precedido pela continuação da linha anterior do rolo. Reconstituir a ordem pelos caracteres posicionados e conferir na imagem. O inventário de letras não detecta uma palavra atribuída à linha errada. Evidência: II,1-6 e III,1-12, páginas PDF 95, 97 e 99.
2. Registrar uma busca que não confirmou o sentido. Klein רוח, p. 610 / PDF 626, sustenta campo semântico e plurais; Klein דכי/דכא, p. 124 / PDF 140, não demonstra sozinho o sentido de דוכי em III,9. Uma hipótese em texto de Qumran continua [?] até confirmação adequada.
3. Uma grafia semelhante não autoriza substituir a palavra da fonte. סאון em III,2 não foi trocado por שאון para obter tumulto, nem por outra forma para obter lodo. A divergência com o inglês gerou uma dúvida explícita e a necessidade de léxico especializado.
4. Guardar o rascunho antes do apoio permite distinguir tradução direta de correção posterior. A revisão pode mudar uma escolha, como em III,9, ou pontuação, como em III,16-17; registrar a razão e o limite, sem dizer que o apoio estabeleceu o original.
5. Distinguir repetição do copista de proposta editorial de exclusão. Em III,26, a repetição sobre seus caminhos, todo serviço ficou no corpo; a sugestão do apoio de eliminar a segunda ocorrência ficou em nota. Em III,15, uma correção ה / ח recebeu colchetes e explicação.
6. Flexões de um termo preservado precisam de registro próprio. O Klein registra רוחות e רוחים como plurais de רוח; em 1QS aparece a forma construta רוחי. A proposta simples ruchot registra o plural sem inventar um nome de entidade novo.
7. A aprovação de estilo não resolve leitura, morfologia ou sentido. A resposta A foi ligada à pergunta de avaliação de I e registrada em F26; as cinco dúvidas antigas continuaram abertas. A aprovação tampouco foi aplicada à proposta de HTML.


## L013: referência lexical e validação são etapas distintas

Data: 05/12/2026. Origem: orientação explícita de Walber, F28 de DECISOES.md; não é a comprovação de um erro específico do Klein.

Uma consulta documenta o que o verbete diz; o sentido contextual e a leitura do manuscrito continuam sujeitos a exame. Dicionários podem ter erros, lacunas e limites de época ou corpus. A dúvida deve conservar sua marca [?], as alternativas e as páginas efetivamente consultadas, sem depender de uma certeza inventada para a tradução provisória continuar.

Aplicação: REVISAO-PENDENTE.md reúne as 16 ocorrências atuais para outro projeto de tradução e revisão de Walber. O sistema de validação será criado depois. Registrar uma pendência não significa validar o trecho nem dispensar as análises e conferências já exigidas.


## L014: confirmar volume e função pela página interna

Data: 05/12/2026. Origem: recebimento de referências.

Um título genérico no nome do arquivo não demonstra que a coleção esteja completa. O PDF The dictionary of classical Hebrew recebido é o volume II, conforme folha de rosto e dados editoriais nas páginas PDF 7-8; o arquivo Yodh-Lamedh é o volume IV, conforme página PDF 5. Naquela primeira inspeção, o VI solicitado ainda estava pendente; foi recebido depois e identificado pelas páginas PDF 4-6. Hebrew reference.pdf é uma tese de Susan Anne Groom, não um dicionário.

Aplicação: registrar título interno, volume, edição e função antes de indicar um livro como disponível para uma consulta específica. Abertura das páginas iniciais não equivale a consulta de verbetes ou conferência integral do arquivo. O DjVu recebido foi registrado apenas pelo nome porque seu conteúdo não foi aberto.

## L015: consultar a ocorrência, distinguir homônimos e registrar a correção

Data: 05/12/2026. Origem: reconsulta de 1QS III,2 e III,9; evidência em 05-traducao/mar-morto/01-regra-da-comunidade/_trabalho/1qs-consultas-novas-fontes.md, notas III N2 e N10. O material ainda não terminou; o balanço final permanece a fazer.

DCH II p. 437 / PDF 441 registra דוכי no campo de pureza e cita III,9. Isso permitiu corrigir a proposta de quebrantamento, que se apoiava insuficientemente na aproximação etimológica do Klein. DCH VI p. 103 / PDF 104 cita III,2 sob a hipótese de propósito e admite outra análise; a entrada vizinha de sujeira cita outro texto. Consultar a página não dispensa distinguir qual referência pertence a qual verbete.

Aplicação: quando o léxico geral não documentar um uso do corpus, procurar a ocorrência em fonte especializada, comparar sintaxe e contexto e registrar antes/depois com páginas. A ausência no primeiro dicionário não autoriza escolher por etimologia nem copiar o apoio. Limite: uma citação lexical localizada ainda pode ser uma análise discutível; manter alternativas e [?] quando exigido pela evidência e pela F28.

## L016: letras acima da linha exigem conferência própria

Data: 05/12/2026. Evidência: 1QS IV,2.17; V,2.14-15.24, imagens da Study Edition p. 76, 78, 80 e 82 / PDF 101, 103, 105 e 107; arquivos de conferência de IV e V.

A extração por posição deslocou letras acima da linha para palavras ou linhas vizinhas. O ו de IV,2 pertence a במשפטיו; o ם de IV,17 a מפלגותם; letras inseridas em V completam conjunção, bens, homens de e repreender. O inventário total de 3.416 letras do lote coincide com o PDF, mas essa igualdade não demonstra onde cada letra deve ficar.

Aplicação: ler cada inserção no recorte ampliado, registrar a palavra e conferir sua linha. Limite: é uma lição da extração desta edição, não uma regra para corrigir o manuscrito. O balanço do material ainda está pendente.

## L017: o contexto pode exigir duas traduções do mesmo radical

Data: 05/12/2026. Evidência: ערמה em IV,6 e IV,11; Klein p. 486 / PDF 502 e DCH VI p. 564 / PDF 565, que cita as duas ocorrências; IV N5.

Prudência acerca de tudo e astúcia de maldade pertencem a contextos opostos. A consistência exige registrar essa diferença sem forçar uma palavra portuguesa a todos os contextos. Aplica-se quando a construção e o campo do trecho sustentam a variação; não permite trocar sinônimos por estilo.

## L018: um nome em verbete de construção não ganha etimologia

Data: 05/12/2026. Evidência: Aharon em DCH II בן p. 198 / PDF 202, com citação de 1QS V,21; Tsadoq citado em Klein צדוקי p. 541 / PDF 557; V N3 e N6.

Essas consultas documentam nomes e construções, mas não estabelecem o sentido etimológico dos nomes pessoais. Registrar o alcance real e também a busca negativa no Klein. Não converter menção de nome em consulta de um verbete próprio que não foi localizado.

## L019: o paralelo ajuda a reconhecer uma frase, sem substituir o testemunho

Data: 05/12/2026. Evidência: 4Q258 II,6, p. 520 / PDF 545, frente a 1QS V,25; nota V N17. 4Q258 registra um homem ao seu próximo onde 1QS tem a sequência difícil e a proposta editorial a seu irmão.

A comparação sustenta o tipo de destinatário da proibição, mas não demonstra automaticamente a correção gráfica de 1QS. Conservar o original, marcar a emenda em português e manter [?] quando a leitura escolhida continua dependente da proposta. Também não tratar lacunas de outro fragmento como omissão deliberada. O balanço final do tratado permanece a fazer.

## L020: conferir a numeração de cada coluna antes de contar traduções

Data: 06/12/2026. Evidência: 1QS VI,1-27 e VII,1-25, com 7a e 7b como vacat; Study Edition p. 82-88 / PDF 107-113, entregas VI e VII.

As cinco primeiras colunas tinham 26 linhas cada; isso não se repetiu. O lote VI-VII tem 52 linhas textuais e dois espaços registrados. Aplicação: conferir a numeração da fonte e separar texto de branco antes de apresentar progresso. Limite: as etiquetas 7a/7b pertencem à edição consultada; não são versículos novos nem conteúdo perdido que deva ser reconstruído.

## L021: exclusão proposta pelo editor difere de correção do copista

Data: 06/12/2026. Evidência: VI,5-6 N4; VII,8 N8 e VII,20 N18; páginas PDF 107,111.

A frase repetida entre sinais angulares em VI foi mantida porque o editor propõe excluí-la, mas o testemunho a conserva. Já os cancelamentos e acréscimos do copista em VII alteram o estado legível: seis meses passa a um ano, pureza passa a bebida. Aplicação: identificar a convenção dos sinais e registrar cada camada. Limite: não generalizar a função de um sinal para outra edição sem consultar suas convenções.

## L022: contar letras ajuda a encontrar perdas, mas não localiza as palavras

Data: 06/12/2026. Evidência: VII,5-6 e VII,8; -conferencia.md e -verificacao.json de VII.

O inventário detectou a falta de um waw dentro de חודשים, palavra cancelada em VII,8. A contagem sozinha não detectava a atribuição errada de יתרמה a VII,5: a palavra estava presente, mas pertencia a VII,6. Uma palavra supralinear de cinco letras tinha sido confundida com linha principal pela extração. Aplicação: usar inventário como verificação auxiliar e ler inserções na imagem; não inferir a linha apenas pela altura do texto. Limite: inventário igual não prova posição, interpretação nem ausência de erros compensatórios.

## L023: consultar o verbete certo pode mudar o referente da frase

Data: 06/12/2026. Evidência: פוח em VII,13-14 N12-N13; Klein p. 496 / PDF 512; rascunho inicial e consultas de VII.

As primeiras buscas em páginas próximas não resolveram o termo. A p. 496 distingue respirar/soprar do adjetivo para pessoa com roupas esfarrapadas. A consulta corrigiu a hipótese esvoaçando e o referente ela para ele. Aplicação: verificar homógrafos e a classe da palavra antes de escolher um sentido por associação. Limite: o registro pós-bíblico do Klein não demonstra sozinho o uso histórico em 1QS; a proposta contextual permanece assinalada.

## L024: penas diferentes nos paralelos não se conciliam no corpo do texto

Data: 06/12/2026. Evidência: 1QS VII N19; 4Q259 I,6-7.12-13, p. 528 / PDF 553; 4Q261 fragmento 5,2-3, p. 540 / PDF 565.

Para dormir na sessão, os testemunhos consultados registram 30 dias, seis me[ses] e 60 dias. A palavra meses é parcialmente restaurada em 4Q259 e deve ser apresentada assim. Aplicação: manter a pena do testemunho escolhido e registrar a variante com referência e grau de preservação. Limite: não concluir por uma única comparação qual pena é mais antiga ou correta. Nenhuma regra editorial geral foi alterada.

O balanço final de 1QS continua pendente até o encerramento do material; estas são lições do lote, com evidência e limites próprios.

## L025: a mesma grafia pode pedir exceção contextual explícita

Data: 06/12/2026. Evidência: 1QS VIII N7; DCH VI סוד I-II, p. 125-128 / PDF 126-129; consultas de VIII.

סוד admite conselho e fundamento, com a própria passagem citada nas duas discussões. A sequência casa e muralha favorece fundamento, ainda com [?]. Aplicação: registrar a variação no glossário e preservar a grafia; não uniformizar por automatismo. Limite: a consulta não resolve todas as ocorrências nem autoriza alterar as colunas anteriores. Balanço final de 1QS ainda pendente.

## L026: conservar o número e a construção do termo preservado

Data: 06/12/2026. Evidência: 1QS IX,11 N11; Klein p. 391 / PDF 407; entrada meshiche no glossário.

משיחי é plural construto, ungidos de; o exemplo editorial mashiach não autoriza trocar essa forma pelo singular. Aplicação: analisar a flexão antes de transliterar e registrar lema e forma da ocorrência separadamente. Limite: o plural não determina sozinho o número exato de figuras nem uma leitura doutrinária. Balanço final pendente.

## L027: diferença de extensão exige uma junção legível

Data: 06/12/2026. Evidência: 1QS VIII N28 e IX N12; 4Q259 III,6-7, p. 530 / PDF 555.

No paralelo, Mosheh é seguido pelos estatutos do maskil, sem o trecho equivalente a VIII,16-IX,11 nesse encaixe. Aplicação: conferir a continuidade preservada antes de falar em ausência de um trecho; distinguir de lacuna editorial. Limite: isso não determina anterioridade, não vale automaticamente para todos os testemunhos e não altera o corpo de 1QS. Balanço final pendente.

## L028: a cópia de leitura deve reproduzir as entregas

Data: 06/12/2026. Evidência: 1qs-leitura.html e ferramentas/gerar-html-1qs.py; verificação HTML registrada na pasta _trabalho/.

O HTML foi gerado dos mesmos dados do original, português e notas, com direção hebraica e portuguesa separadas. Aplicação: regenerar e conferir a cópia ao alterar uma unidade, mantendo as dúvidas e o estado editorial visíveis. A primeira geração revelou diferença de estrutura das notas de I; o gerador aceita o título já existente sem reescrever seus dados. Limite: igualdade de texto verifica a cópia, não valida a tradução. Não é o sistema de validação filológica reservado para outro projeto.

## L029: uma haste pode atravessar o limite do recorte de PDF

Data: 06/12/2026. Evidência: conferência do inventário VIII-IX, PDF 113,115,117; arquivos -verificacao.json.

O recorte geométrico de VIII capturou três lamed da primeira linha de IX, cujas hastes ultrapassam a borda escolhida, produzindo 1.304 em vez de 1.301 letras. A seleção pela linha de base do segmento excluiu os três sinais da unidade seguinte. Aplicação: investigar diferenças de contagem no limite de página antes de emendar o original salvo. Limite: inventários iguais ainda não provam ordem, posição de inserções ou sentido. Balanço final pendente.

## L030: Caixa de palavra não é limite seguro de linha

Data: 06/12/2026. Origem: lote final X-XI de 1QS.

Na extração de X-XI, número e pontuação distante entraram numa caixa única de palavra. A reconstrução por caracteres com origem e a imagem corrigiram a atribuição, especialmente do número 7. Usar posição dos caracteres quando a caixa agrega regiões remotas; conferir inserções visualmente. Igualdade de inventário não prova posição. Evidência: PDF 119,121,123; arquivos de extração temporários e conferências das duas unidades.

Referência e estado editorial: [balanço de 1QS](05-traducao/mar-morto/01-regra-da-comunidade/balanco.md), rascunho integral com revisão futura pendente.

## L031: Não emendar he inicial só por esperar aleph

Data: 06/12/2026. Origem: lote final X-XI de 1QS.

DCH II p. 137 / PDF 141 lista הבחרה na primeira pessoa Qal; p. 268 / PDF 272 lista הברכנו entre formas de primeira pessoa Piel. Isso sustenta X,12 e X,6 sem mudar letras. Consultar paradigmas do corpus antes de corrigir grafias inesperadas. Não transferir automaticamente o fenômeno para outra língua, época ou forma que o paradigma não ateste. Evidência: X N7,N14.

Referência e estado editorial: [balanço de 1QS](05-traducao/mar-morto/01-regra-da-comunidade/balanco.md), rascunho integral com revisão futura pendente.

## L032: Palavra rara não recebe tradução do apoio por falta de verbete

Data: 06/12/2026. Origem: lote final X-XI de 1QS.

צירוק, XI,21, não foi localizado como entrada nas páginas efetivamente abertas do Klein. A entrega preserva tsiruq [?], com a interpretação do inglês apenas como alternativa em nota. Registrar a busca negativa, manter o original e indicar a lacuna bibliográfica. Não concluir que a palavra é intraduzível ou que o sentido do apoio é errado. DCH VI não cobre Tsade; outro volume será pertinente. Evidência: XI N26.

Referência e estado editorial: [balanço de 1QS](05-traducao/mar-morto/01-regra-da-comunidade/balanco.md), rascunho integral com revisão futura pendente.

## L033: Conferir também os limites portugueses de cada unidade

Data: 06/12/2026. Origem: lote final X-XI de 1QS.

No rascunho, com passou de X,10 para X,9; meu juízo de XI,14 para XI,13; a bênção de XI,15 para XI,16. A releitura corrigiu essas posições sem alterar o hebraico. Comparar começos e finais do original com o português, mesmo quando a frase corre bem entre linhas. Contagem e texto concatenado iguais não detectam todos esses deslocamentos. Evidência: X N10; XI N18,N21; rascunhos iniciais preservados.

Referência e estado editorial: [balanço de 1QS](05-traducao/mar-morto/01-regra-da-comunidade/balanco.md), rascunho integral com revisão futura pendente.

## L034: A ordem da negação pode mudar seu alcance em português

Data: 06/12/2026. Origem: lote final X-XI de 1QS.

XI,17, não se fará tudo, podia indicar só parte não realizada; nada se fará exprime a dependência de toda realização nesse período. Conferir a relação entre negativa e quantificador, além de equivalência palavra por palavra. Não transformar isso em regra universal para כל com negativa: contexto, construção e alternativas de cada passagem continuam necessários. Evidência: XI N23.

Referência e estado editorial: [balanço de 1QS](05-traducao/mar-morto/01-regra-da-comunidade/balanco.md), rascunho integral com revisão futura pendente.


### L035: inserções elevadas exigem posição dentro da palavra

Data: 06/12/2026. Evidência: 1QapGen II N13-N14 e VI N3,N8-N9,N14; DIARIO.md, correção das inserções. Balanço: [1QapGen](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md), encerrado em rascunho em 07/12/2026, revisão futura e aprovação pendentes.

O agrupamento por altura de linha atribuiu letras menores à linha anterior. Em II, רטת foi primeiro lido como tremer em 17; a ampliação mostrou primeira pessoa corri em 19. Em VI, ת completa ואחואת de 11; ע integra o segundo עלי de 13; עד די ק segue וקוית em 19. Só ordenar grupos verticais ou conferir a concordância com o inglês não basta. Para cada inserção, ler a imagem ampliada e registrar seu encaixe horizontal antes de finalizar o original de trabalho; retirar a cópia da linha anterior para evitar duplicação.

Condição de uso: PDFs com transcrição e caracteres elevados/interlineares. Limite: a posição tipográfica não decide sozinha a análise linguística nem a origem material da inserção no rolo. Preserve o primeiro rascunho, corrija as entregas e o índice, e documente o erro sem o tratar como validação. A lição não muda convenções editoriais gerais sem decisão de Walber.


## Lições do encerramento de 1QapGen, 07/12/2026

Todas provêm de um rascunho conferido, com revisão filológica e aprovação pendentes. [Balanço e evidências](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md).

### L036: Título divino e adjetivo comum dependem do contexto

Data: 07/12/2026. XX,7 usa עליא da beleza; XIX,8 usa קדישא da montanha; XX,12-15 usa títulos divinos; XX,25 e XXII,18 tratam um senhor humano. Aplicar F10 pelo referente e pela função, não por substituir toda ocorrência de uma sequência. Limite: a distinção exige análise contextual; não fixa uma lista universal de títulos. Evidência: XIX N1; XX N2,N6; XXII N7.

Referência: [balanço de 1QapGen](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md). Não altera regras gerais sem decisão de Walber.

### L037: Busca negativa e cognato não confirmam a forma rara

Data: 07/12/2026. O verbete עדב foi encontrado em imagem apesar de falha no OCR; nomes próprios e אספרך não receberam confirmação exata. Registrar páginas abertas, resultado positivo/negativo e alcance do corpus do dicionário. Limite: não achar no OCR não prova ausência; não achar em poucas páginas não encerra pesquisa. Uma hipótese marcada não se torna tradução validada. Evidência: XVI N4; XXII N11; apêndice N7.

Referência: [balanço de 1QapGen](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md). Não altera regras gerais sem decisão de Walber.

### L038: Grafia de outro testemunho não corrige automaticamente um nome

Data: 07/12/2026. דרמשק, שמיאבד e זומזמיא motivaram Darmesheq, Shamiavd e Zumzamia, sem normalizar por nomes conhecidos de Gênesis. Preservar consoantes e separar forma simples, identificação tradicional e etimologia. Limite: vogais propostas e identidade histórica continuam revisáveis; repetição do referente permite uma forma portuguesa com nota das variantes. Evidência: XXI N10-N12; XXII N2-N5 e glossário.

Referência: [balanço de 1QapGen](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md). Não altera regras gerais sem decisão de Walber.

### L039: Exposição incidental ao apoio deve ficar registrada

Data: 07/12/2026. Ao terminar XX, a página inglesa 68 também mostrou XXI,1-3. Esses três registros não foram chamados de rascunho independente; o restante foi preparado antes do apoio. Aplicar cortes por cabeçalho em páginas compartilhadas e registrar qualquer exposição ocorrida. Limite: o registro torna o processo verificável, não elimina a influência recebida. Evidência: XXI N1,N14 e primeiro rascunho.

Referência: [balanço de 1QapGen](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md). Não altera regras gerais sem decisão de Walber.

### L040: Elipse sintática e sujeito implícito não são lacunas materiais

Data: 07/12/2026. XXII,21-22 contém fórmula de juramento com condicionais e consequência omitida, não um buraco a representar com [...]. XXII,17 diz deu-lhe sem sujeito expresso; o apoio explicita Avram. Explicar suplementos e conservar ambiguidade do sujeito. Limite: não generalizar a tradução negativa para toda condicional nem proibir toda explicitação exigida pelo português. Evidência: XXII N6,N8.

Referência: [balanço de 1QapGen](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md). Não altera regras gerais sem decisão de Walber.

### L041: Conservar uma palavra não exige ignorar sua função no período

Data: 07/12/2026. נכסין foi bens em geral e propriedade apascentada no contexto; שביתא foi cativeiro ou os cativos; רוח foi espírito/vento/lados. A repetição lexical deve respeitar a igualdade de sentido, com motivo de variação no glossário. Limite: não usar a polissemia para variar por gosto estilístico nem restringir bens a gado só porque o apoio o faz. Evidência: XXI N1; XXII N3-N4 e glossário.

Referência: [balanço de 1QapGen](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md). Não altera regras gerais sem decisão de Walber.

## Lições da revisão de Jubileus 1-4, 08/12/2026

Origem comum: revisão pedida por Walber, F37. Livro em andamento; estas lições saem antes do balanço final porque servem já para os capítulos seguintes.

### L042: Não trocar uma letra da transcrição antes de procurar a forma recebida

Data: 08/12/2026. Em 07/12, sete formas recebidas que estavam certas foram trocadas por formas mais conhecidas, depois de uma leitura apressada da imagem ampliada. Todas as sete existem: estão no Leslau ou seguem uma regra de escrita. Ordem a seguir antes de qualquer troca: primeiro, ampliar a página do impresso e comparar a letra com outras ocorrências da mesma letra na mesma página; segundo, ver se a palavra aparece como lema no aparato ao pé da página, que é um segundo testemunho da forma impressa; terceiro, procurar a forma recebida no dicionário; quarto, só então registrar a troca, com página e linha. Se restar dúvida, fica a forma recebida, com nota. Evidência: 1:6, 1:12, 1:13, 1:29, 2:2, 4:11 e 4:18, nas retificações anuladas. Limite: o aparato só traz lema onde há variante; o dicionário mostra que a palavra existe, não que é ela que está impressa.

### L043: Forma rara ou de escrita incomum não é erro de cópia

Data: 08/12/2026. ጸደቁ parecia terceira pessoa do plural e é primeira do singular: a terminação se junta ao ቀ da raiz, Dillmann §102, p.206/PDF243. ያፀርዑ e አሴስሎሙ são verbos raros com verbete próprio, Leslau p.152/PDF204 e p.516/PDF568. መርቄ é palavra rara para calor, p.473/PDF525. Estranhar a forma é motivo para consultar, não para corrigir. Limite: a regra de gramática explica a escrita; a escolha do sentido continua dependendo do contexto.

### L044: Semelhança com um verso vizinho não autoriza trocar a palavra

Data: 08/12/2026. Em 1:13, አሴስሎሙ foi trocado por አፈልሶሙ por causa de 1:16. Em 4:18, ትዝምደ foi trocado por ትውልደ por causa de 4:19. Em 2:2, መርቄ foi trocado por uma forma da palavra comum para calor. O autor pode usar duas palavras diferentes em lugares parecidos, e a tradução precisa mostrar as duas. O paralelo serve de pista para olhar de novo a imagem; não serve de prova. Evidência: N14, J02-N02 e J04-N18. Limite: quando a imagem de fato mostra a palavra do paralelo, a troca é registrada pela imagem, não pelo paralelo.

### L045: Nome com letra danificada se restaura pela imagem, não por outro nome parecido

Data: 08/12/2026. A transcrição recebida trazia ኡኖኅ em 4:9 e ኡኖስ em 4:13, com a primeira letra estragada. Em 07/12 os nomes foram refeitos como ሄኖኅ e ሄኖስ, por semelhança com ሄኖስ de 4:11 e ሄኖክ de 4:16. O impresso e o lema do aparato trazem ኤኖኅ e ኤኖስ. Quando o impresso escreve o mesmo nome de duas maneiras, como Henos em 4:11 e Enos em 4:13, as duas ficam; a diferença vai para a nota e para o glossário. Limite: a forma em português continua proposta, sem aprovação de Walber.

### L046: Dúvida que não fecha pode ser sinal de letra errada

Data: 08/12/2026. As dúvidas de 1:6 e de 4:7 não eram de interpretação. Em 1:6 a letra tinha sido trocada em 07/12; em 4:7 a transcrição recebida trazia ሳ no lugar de ላ, e a tradução consumindo-se [de pesar] [?] foi montada sobre a palavra errada, com um sentido forçado do dicionário. Quando o verbete só dá um sentido que entra à força, ou quando a frase não fecha, reabrir a imagem do impresso antes de propor sentido ou marcar [?]. Limite: a maior parte das dúvidas é mesmo de interpretação; esta lição pede só a conferência da letra primeiro.

### L047: Capítulo com transcrição estragada pede releitura inteira, não amostra

Data: 08/12/2026. O capítulo 4 teve dezoito ajustes em 07/12 e ainda assim passaram oito registros de falha, dez palavras, só achados na releitura palavra por palavra contra CSCO510 p.21-28/PDF38-45. Trocas que se repetem nesta transcrição: ላ por ሳ, ኤ por ኡ, ኵ por ዙ, e vogal trocada na mesma consoante. Regra prática: quando um capítulo mostrar três ou mais falhas do mesmo tipo, reler o capítulo inteiro contra o impresso antes de traduzir e procurar no texto todas as trocas já conhecidas. Limite: os capítulos 1 a 3 foram relidos inteiros depois, ver L052; os capítulos 5 e 6 recebidos não foram conferidos.

### L048: Conferir número e pessoa do verbo antes de suprir palavra entre colchetes

Data: 08/12/2026. Em 1:9 o português trazia [isso] como sujeito de um verbo que é plural, e lhes serão; o sujeito são os deuses da oração anterior. Em 1:6 a pessoa do verbo decide a frase inteira. Em 4:2, já em 07/12, tinha faltado a terminação de nós em dois verbos. Antes de pôr um sujeito ou complemento entre colchetes, ler a terminação do verbo e procurar o sujeito no próprio texto. Evidência: N07, N10, J04-N02. Limite: quando o verbo não decide, as leituras possíveis vão para a nota, sem escolha silenciosa.

### L049: Ler a construção ge’ez antes de montar a frase portuguesa

Data: 08/12/2026. Em 4:1, o verbo com sufixo seguido de ለ mais o nome marca o objeto direto; não existe ali um para ele. Em 1:3, በማእከለ é no meio de; a preposição በ não indica de onde, e o primeiro português do meio coincidia com Êxodo 24:16. Em 1:29, ተዓይኒሆሙ é acampamentos, Leslau p.80/PDF132, e tinha sido lido como olhos por semelhança com outra palavra. Plural de forma estranha e partícula pequena se procuram no dicionário ou na gramática antes de ligar à palavra parecida ou à frase bíblica conhecida. Limite: três casos; não é uma descrição completa da sintaxe ge’ez.

### L050: Contar as palavras do verso e manter a mesma raiz com a mesma palavra

Data: 08/12/2026. Em 1:8, ለስምዕ, para testemunho, tinha ficado sem tradução: a frase tem três palavras da mesma família e o português mostrava duas. Em 1:20 e 1:21 a mesma raiz aparecia como desviar e como tropeçar. Na releitura do capítulo, conferir palavra por palavra se cada termo da fonte tem correspondente, e se a mesma raiz, com o mesmo sentido, recebeu a mesma palavra. Quando duas raízes diferentes recebem a mesma palavra portuguesa, como em 1:9 e 1:20, registrar no glossário. Limite: a regra vale quando o sentido é o mesmo; variação por contexto continua permitida, com motivo anotado.

### L051: Uma regra só para escrever os nomes ge’ez

Data: 08/12/2026. A mesma vogal da primeira ordem aparecia ora como a, ora como e: Qayen, Melalel, Betenos, Qetr e Iyerusalem, ao lado de Baraka e Barakel, onde a mesma ordem já estava como a. A regra aplicada está no início da seção de Jubileus 1 do GLOSSARIO.md: cada letra é lida pela sua ordem. Ao propor um nome novo, escrever primeiro a transliteração letra por letra e tirar dela a forma do texto. Limite: a regra uniformiza a escrita e não afirma a pronúncia antiga; os nomes seguem propostas até a aprovação de Walber.

### L052: Amostra limpa não prova capítulo limpo; o aparato pega o que a vista perde

Data: 08/12/2026. A conferência por amostra dava os capítulos 1 a 3 como melhores. A releitura inteira contra CSCO510 p.1-21/PDF18-38 achou nove falhas da transcrição nos capítulos 2 e 3 e nenhuma no 1: uma palavra pulada em 2:29, ወለአውፅኦ, e oito letras trocadas, em 2:21, 3:13 duas vezes, 3:14, 3:18, 3:25, 3:26 e 3:28. A palavra pulada tinha produzido uma nota errada, que afirmava a ausência do verbo em 2:29. O lema do aparato confirmou cinco formas e mostrou um erro tipográfico do próprio impresso em 3:12, ውለተ por ውስተ; ali ficou a forma recebida. Troca que se repete: primeira e sexta ordem da mesma consoante, como ግ por ገ, እ por አ, ሰ por ስ, መ por ም e ተ por ት; e uma vez ቦ por በ. Antes de escrever numa nota que uma palavra não está no verso, conferir a linha do impresso. Evidência: J02-N21, J02-N29, J03-N12 a J03-N28. Limite: o escaneado não distingue ኦ de አ nem ጎ de ኅ; nesses pontos ficou a forma recebida. Os capítulos 5 e 6 recebidos não foram conferidos.

### L053: A transcrição pula palavra em repetição e em fórmula paralela

Data: 08/12/2026. Na conferência de 5 e 6 antes da tradução, das dezessete falhas, cinco eram palavras puladas, quase todas em trecho que se repete: o segundo አሐዱ de አሐዱ ፡ አሐዱ em 5:9; o terceiro de quatro ወበሠርቀ ፡ ወርኅ em 6:23; ወርኅ na fórmula በዝ ፡ ወርኅ em 6:20; ኵሎ antes de መዋዕለ em 6:13; እስመ no início de 6:35. A falta de 6:23 tira o sétimo mês da lista dos quatro dias de memória e mudaria o sentido da tradução. Nova troca de letra nesta transcrição: ኩ e ኵ, nos dois sentidos. Antes de traduzir um verso com lista, repetição ou fórmula, contar os membros contra o impresso. Evidência: [conferência dos capítulos 5-6](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-05-06-conferencia.md). Limite: o aparato não trata de quatro das cinco faltas; a prova é a linha impressa.

### L054: Dicionário sem verbete para a forma recebida manda voltar ao impresso

Data: 08/12/2026. Em 6:31, a forma recebida ተቈርዐ não aparecia no Leslau. Em vez de forçar um sentido, a imagem do impresso foi reaberta: a letra é ፀ, ተቈርፀ, gravado, com lema no aparato. A conferência integral feita horas antes não tinha visto a troca, nem a pontuação ። de 5:31. Novo par de letras confundidas: ዐ e ፀ, que se distinguem pelo traço interno. A regra da F37 funcionou na tradução: quando o dicionário falha, o impresso decide. Evidência: J06-N31, J05-N31 e o acréscimo na [conferência dos capítulos 5-6](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-05-06-conferencia.md). Limite: não houve nova varredura do capítulo inteiro só para ዐ/ፀ; a pontuação continua sem comparação sistemática.

### L055: Antes de fixar uma palavra, procurar a mesma palavra ge’ez nos capítulos já traduzidos

Data: 08/12/2026. Ao traduzir 5-6, uma busca nos dados de 1-4 pelas mesmas palavras ge’ez mostrou três divergências: ዘያንሶሱ era se arrastam em 3:28 e ficou andam em 5:2; ሠርቀ ፡ ወርኅ era nascer do mês em 3:32 e início do mês em 1:14; አበሳ era pecado em 4:26, mas transgressão é a palavra que o distingue de ኀጢአት. A busca é rápida nos arquivos de dados e evita a variação silenciosa. Fazer antes de fixar cada termo novo e registrar no glossário a variação que o contexto exigir, como destruir para ʾamāsana e remitir para ḫadaga. Evidência: J03-N28, J03-N32, J04-N26 e a seção de Jubileus 5-6 do GLOSSARIO.md. Limite: a busca acha a mesma grafia; formas com outro prefixo ou sufixo precisam de busca pela raiz.

### L056: Número de linha dado por leitor auxiliar precisa ser conferido na faixa

Data: 08/12/2026. Na conferência de 7-11, os leitores auxiliares acertaram a letra, mas vários erraram a linha do impresso. Antes de registrar página e linha, a faixa ampliada foi aberta e a linha contada. Usar leitor auxiliar para achar a falha; a citação só entra depois de vista na imagem. Evidência: [conferência dos capítulos 7-11](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-07-11-conferencia.md). Limite: a contagem de linhas num impresso com aparato no pé da página ainda pode errar por uma.

### L057: No Leslau, procurar pela glosa inglesa e só então abrir a imagem

Data: 08/12/2026. A camada de texto do Leslau tem OCR ruim no ge’ez e na transliteração, mas as glosas inglesas saem legíveis. Procurar a glosa provável numa faixa de páginas acha o verbete; o recorte da coluna a partir da glosa, e não do cabeçalho da página, mostra o verbete certo. A consulta só vale depois que a imagem foi aberta. Página PDF = impressa + 52. Evidência: os 57 registros dos arquivos jubileus-07-consultas.json a jubileus-11-consultas.json e a entrada de 08/12/2026 do DIARIO.md. Limite: dez palavras não foram localizadas assim e ficaram com [?]; glosa rara ou forma derivada exige folhear pela raiz.

### L058: O primeiro rascunho não pode seguir emenda

Data: 08/12/2026. Ao comparar 7-11 com CSCO511, quatro versículos do primeiro português já traziam a emenda que o apoio faz: nasceu em 7:18, faça[-se] em 10:9, [ano] em 11:1 e um objeto acrescentado em 11:24. O texto voltou à letra impressa, com [?] e a leitura possível em nota. Quando a frase ge’ez não fecha, traduzir o que está escrito e marcar a dúvida; não completar com o que se espera ler. Evidência: J07-N18, J10-N09, J11-N01 e J11-N24. Limite: a lista vem da comparação; emendas que o apoio também não faz não aparecem por esse meio.

### L059: Regra fixada vale para trás; nomes e direções se conferem por script

Data: 08/12/2026. Mesmo com a regra única dos nomes (L051) e com ደቡብ = norte já fixado no capítulo 8, o primeiro português de 7-11 trazia 7:17 norte para ሰሜን e onze nomes fora da regra, como Indeke, Gihon e Megog, além de Senhor em 10:8, onde 1:19 tem Egzio. Ao fixar uma regra, varrer os capítulos já feitos pelas palavras que ela cobre; conferir cada nome contra a transliteração automática pela ordem das letras antes de fechar o lote. Evidência: J07-N17, J10-N08 e a seção Jubileus 7-11 do GLOSSARIO.md. Limite: 10:28 ምድረ ደቡብ fica como exceção marcada, porque ali o contexto pede sul.

Referência: [conferência da revisão de 08/12/2026](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-01-04-revisao-0812-conferencia.md). O procedimento de L042, L044, L045, L046 e L047 virou regra geral em 08/12/2026, por decisão de Walber: seção Correção de transcrição recebida do AGENTS.md, F37. As demais lições não alteram regras gerais sem decisão dele.

### L060: Construto e sufixo se marcam na análise, palavra por palavra

Data: 08/12/2026. A comparação de 12-16 achou nove erros do primeiro português da mesma família: construto não lido (13:15 altar de Age, 13:25 dízimo das primícias, 15:34 erro desta), construto suposto onde não há (14:18, ኪዳን sem -e, Egziabher sujeito), sufixo que antecipa o objeto lido como predicativo (14:20), sufixo esquecido ou com pessoa errada (13:13, 14:14, 14:19, 16:19). Na análise, anotar para cada nome se está em construto e para cada sufixo a pessoa, o gênero e o número, e só então escrever o português. Evidência: [conferência da tradução 12-16](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-12-16-traducao-conferencia.md). Limite: a construção ለ- mais sufixo ainda admite leituras diferentes; nesses casos vai [?] e nota.

### L061: Palavra parecida com uma comum precisa ser conferida letra a letra

Data: 08/12/2026. Em 15:26 ነፍስቱ foi lido como alma, mas alma com sufixo seria ነፍሱ; a forma é ነፍስት, corpo, genitais (Leslau p.389/PDF441). Em 14:9 o impresso tem ጠሌ, não ጠሊ de 6:2. Antes de traduzir pela palavra conhecida, conferir se a forma impressa é a dela com o sufixo; se sobra ou falta letra, procurar outro lema. Evidência: J15-N26 e J14-N09. Limite: o Leslau nem sempre imprime a forma flexionada; a decisão fica no paradigma e no contexto.

### L062: Palavras pequenas somem: conjunção, negação total, pronome

Data: 08/12/2026. Ainda em 12-16, o primeiro português perdeu um ወ em 16:13 e outro em 16:18, o ኵሎ que com a negação dá nenhuma em 16:9, e acrescentou ainda sem colchetes em 14:16. Na releitura contra a fonte, contar os ወ e as negações de cada versículo, como se contam as palavras. Evidência: J16-N09, J16-N13, J16-N18 e J14-N16. Limite: a contagem não acha erro de sentido; ela só garante que nada pequeno sumiu.

### L063: Forma impressa que parece errada vai ao dicionário antes da suspeita

Data: 08/12/2026. Na conferência de 17-21, ይመብሉ (19:28) foi descrito como verbo desconhecido, provável erro por ይመልኩ, e o primeiro português marcou dominem[?]. O Leslau tem mabbala, rule, domineer (p.328/PDF380): a forma impressa estava certa. Antes de escrever que uma forma não dá palavra, procurá-la no dicionário pela raiz, como manda o terceiro passo da seção Correção de transcrição recebida. Evidência: J19-N28 e a [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-17-21-conferencia.md). Limite: o Leslau não registra todas as formas; ሬዋ (21:13) segue sem verbete.

### L064: O glossário se consulta também para grafias vizinhas

Data: 08/12/2026. Em 20:5 o primeiro português pôs pastores[?] para ረዐይት, quando o glossário já tinha ረዓይት = gigantes desde 5:1; a diferença é só ዐ/ዓ. Antes de traduzir um substantivo, procurar no glossário a raiz e as grafias com as guturais trocadas (ዐ/ዓ, አ/ኣ, ሀ/ሐ/ኀ, ሰ/ሠ, ጸ/ፀ). Evidência: J20-N05. Limite: troca de gutural às vezes separa palavras distintas; o contexto decide.

### L065: L058 voltou a falhar; a concordância não autoriza trocar a palavra

Data: 08/12/2026. Em 17-21 o primeiro português ainda trouxe sentidos de outro testemunho: 21:19 a terra, emenda de Dillmann, porque ኢትክል é feminino; 21:8 separado, do latim separa; 17:16 prefere, que o verbete não dá. O texto voltou ao ge’ez com [?]. Quando a gramática da frase parece pedir outra palavra, traduzir a que está escrita, marcar a dúvida e pôr na nota a emenda possível. Evidência: J21-N19, J21-N08 e J17-N16. Limite: em 21:19 a leitura do ge’ez é difícil, e a emenda continua defensável; a nota a registra.

### L066: Uma raiz, uma palavra; duas raízes, duas palavras

Data: 08/12/2026. O primeiro português de 17-21 pôs fiel para መሀይምን e para ምእመን, de raízes distintas, e lenha e madeiras para o mesmo ዕፀው em versículos seguidos (21:12-14). Ficou crente e fiel, e madeiras em toda a passagem. Ao fechar cada capítulo, listar as palavras portuguesas de termos-chave com o ge’ez de cada ocorrência e ver se duas raízes caíram na mesma palavra ou uma raiz ficou com duas. Evidência: J17-N15 e J21-N12. Limite: variação por contexto continua possível, com registro no glossário (ዘርእ, ትምክሕት).

### L067: Forma sem verbete leva à imagem, não à troca de letra

Data: 08/12/2026. Em 24:33 (ወተቈርዐ) e 25:19 a forma recebida não fechava no Leslau, e a troca por letra vizinha (ፀ por ዐ, ወ por መ) daria palavra conhecida. A página do CSCO510, ampliada e comparada com outras ocorrências das mesmas letras, confirmou ዐ e መ. As formas ficaram, com [?] e nota. Antes de propor uma letra vizinha, reabrir a imagem; a falta do verbete não basta. Evidência: J24-N33, J25-N19 e a [conferência da transcrição](05-traducao/jubileus/01-edicao-comparada/_trabalho/jubileus-22-26-conferencia.md). Limite: a imagem decide a letra, não o sentido; os dois pontos continuam em REVISAO-PENDENTE.md.

### L068: Conferir a contagem de versículos pelos números do impresso

Data: 08/12/2026. A transcrição recebida do capítulo 26 tem 34 registros e o impresso 35 versículos: o texto de 26:33 estava no fim de 26:32, sem número. A conferência palavra por palavra não acusa isso, porque nenhuma palavra falta. No início de cada capítulo, comparar a lista de números da transcrição com os números da margem do impresso. A divisão do impresso vale no texto de trabalho, e a forma recebida fica guardada no dado do versículo separado. Evidência: J26-N32, jubileus-26-dados.json e a conferência da transcrição. Limite: a divisão de versículos é do editor, não do manuscrito.

### L069: Página do dicionário se confere no cabeçalho da imagem

Data: 08/12/2026. No Leslau, duas páginas do PDF trazem duas páginas impressas, e a conversão automática do número do PDF deu 637 por 636 e 132 por 131 nas consultas do capítulo 23. As páginas foram corrigidas antes da publicação. Ao registrar uma consulta, ler o número impresso no cabeçalho da imagem aberta, e não só calcular pelo deslocamento. Evidência: jubileus-23-consultas.json. Limite: o deslocamento PDF = impressa + 52 continua certo nas páginas simples.

### L070: Palavra comum com segundo sentido no verbete

Data: 08/12/2026. O primeiro português deu oração para ጸሎት em 31:1, 31:26 e 31:29, onde a fórmula ጸለየ ፡ ጸሎተ retoma o voto de Betel (27:27). O Leslau dá prayer e vow (p.557/PDF609), e o contexto escolhe o segundo. Quando a palavra conhecida aparece em fórmula que retoma outro passo, abrir o verbete inteiro e ler o passo retomado antes de fixar. A variação fica no glossário, como em 31:31, onde ጸሎት é a bênção. Evidência: J31-N01, J31-N26, J31-N29 e GLOSSARIO.md. Limite: o sentido vem do contexto; o verbete só mostra que ele existe.

### L071: Conferir o tronco verbal antes de dar sentido causativo

Data: 08/12/2026. ጸዐነ, tronco básico, é carregar; fazer montar é o causativo አጽዐነ (Leslau p.543/PDF595). O primeiro português deu o sentido causativo à forma básica em 29:4, 31:26 e 31:27. No Leslau, ler a forma exata do tronco, e não só o sentido geral da raiz. Evidência: J29-N04, J31-N26, J31-N27. Limite: em formas que o Leslau não imprime, o tronco fica deduzido, e a nota diz isso.

### L072: Data com números se lê pelo par número e substantivo

Data: 08/12/2026. Em 28:23 o primeiro português ligou os números às palavras erradas e marcou [?]. Lida a sequência como número seguido do seu substantivo (no sétimo [dia] do sétimo mês, no sexto ano da quarta semana), a data fecha com o ano de 28:22 e 28:24. Em datas de Jubileus, conferir o resultado com os versículos vizinhos antes de marcar dúvida. Evidência: J28-N23 e CSCO511 p.183/PDF220. Limite: a divisão continua uma leitura; a nota guarda a ordem palavra por palavra.

### L073: Nome se procura no glossário pela grafia ge’ez

Data: 08/12/2026. O primeiro português escreveu Mesopotamia e Meelet, formas conhecidas, em vez da leitura das letras: መስጴጦምያ é Maspetomya, diferente de ሜስጴጦምያ, Mespetomya (9:5), e መኤሌት é Maelet. O lote também tem grafias duplas do mesmo nome (Balan e Bala, Siir e Sir, Sawima, Saqima e Saqimon). Procurar o nome no glossário pela grafia ge’ez exata, letra por letra, e não pelo nome que se conhece; grafia diferente ganha entrada própria. Evidência: J27-N10, J29-N18 e GLOSSARIO.md. Limite: a escolha entre grafias do mesmo nome cabe a Walber na aprovação onomástica.

### L074: Colchete fecha a frase; não escolhe leitura

Data: 08/12/2026. O primeiro português pôs entre colchetes palavras que escolhiam uma interpretação: [e afastada] em 33:7, [convém][?] em 33:20 e [no juramento] em 35:15. Este último coincide com a leitura de um só manuscrito (38), posta no texto por Dillmann e Charles. Antes de abrir colchete, perguntar se a frase portuguesa fica de pé sem ele; se fica, a palavra vai para a nota com as leituras possíveis. Evidência: J33-N07, J33-N20, J35-N15 e CSCO511 p.220/PDF257, p.224/PDF261, p.235/PDF272. Limite: quando o português não fecha sem a palavra, o colchete continua necessário.

### L075: A preposição do texto fica, mesmo quando o sentido esperado é outro

Data: 08/12/2026. Em 33:17 o ge’ez tem በማእከለ, no meio, onde se esperaria እማእከለ, do meio; em 35:10 o primeiro português perdeu o እም de እምቅድመ. Nos dois casos o primeiro rascunho traduziu o sentido esperado sem dizer. A preposição escrita vai para o texto; o sentido esperado e quem o adotou vão para a nota. Evidência: J33-N17, J35-N10 e CSCO511 p.222/PDF259. Limite: lapso evidente do impresso segue a regra de transcrição da F37, e não esta.

### L076: Antes de marcar dúvida na pessoa do verbo, lembrar ኢይ-

Data: 08/12/2026. A análise marcou [?] na pessoa de ኢይገብር (35:4), ኢይትኀሠሥ (35:24) e ኢይቀድም (35:26). A negação ኢ com o prefixo da primeira pessoa እ se escreve ኢይ-, igual à terceira pessoa masculina. Nesses casos a forma não decide, e o contexto (quem fala, o que promete) decide; marcar [?] só quando o contexto também deixa as duas leituras. Evidência: J35-N04, J35-N24, J35-N26 e CSCO511 p.231/PDF268, p.237/PDF274. Limite: vale para o imperfeito; no perfeito a pessoa vem no sufixo.

### L077: Gentílico segue o glossário também no feminino e na grafia variante

Data: 08/12/2026. O primeiro português escreveu esmaelitas em 34:11, kananawit e gebtsawit em minúscula em 34:20 e keteu em 36:2, quando o glossário já fixara gentílicos transliterados com maiúscula (Esmaelawiyan em 20:13, Kananawiyan em 14:7, Soryawi em 27:12). Procurar o gentílico pela raiz no glossário, inclusive quando a grafia muda uma letra (እስማኤላዊያን, com ኤ, e እስማዔላዊያን, com ዔ) e quando a forma é feminina. Evidência: J34-N11, J34-N20, J36-N02 e GLOSSARIO.md. Limite: a forma portuguesa corrente desses gentílicos entra só na versão de leitura (F44).

### L078: Glosa no primeiro português só a que o dicionário dá à forma

Data: 09/12/2026. O primeiro português deu sentidos que o Leslau não registra para a forma do texto: aptos para ይዳለጉ (37:6), que é da raiz de ousar e não da de estar pronto; derrubou para ገደሎ (38:2), que é matar, abater; abraçou para ዐጠቀ (39:9), que é cingir, prender; pô-lo à frente para አመበለ (40:7), que é fazer governar; tramava para አእከየ (37:24), que é fazer mal. Em todos o contexto bíblico sugeria a glosa. Antes de escrever o primeiro português, separar o sentido que o contexto sugere do sentido que a forma tem; quando não se sabe a forma, marcar [?] e deixar a consulta decidir. Evidência: J37-N06, J37-N24, J38-N02, J39-N09, J40-N07 e os arquivos jubileus-37-consultas.json a jubileus-40-consultas.json. Limite: o dicionário também erra e não fecha o sentido contextual (F28).

### L079: A palavra de Gênesis não substitui a do ge’ez

Data: 09/12/2026. Jubileus 37-41 recontam Gn 36-41, e o primeiro português puxou palavras do relato bíblico: gerações (Gn 37:2) por ትዝምድ, linhagem (39:2); anel de selo (Gn 41:42) por ማዕተብ, selo (40:7); de cidade em cidade por ለሀገር ፡ ውስተ ፡ ሀገር, para a cidade na cidade (40:4, 40:13); cervo por ሀየል, cabra-montês (37:20). Quando o texto reconta a Bíblia, ler a palavra do ge’ez como se o paralelo não existisse; o paralelo vai para a nota. Evidência: J39-N02, J40-N04, J40-N07, J37-N20. Limite: o paralelo continua útil para identificar nomes e para explicar emendas dos editores.

### L080: Nome com ው ou ዎ: procurar no glossário um precedente da mesma terminação

Data: 09/12/2026. O primeiro rascunho escreveu Koreus (ኮሬውስ) e Koreon (ኮሬዎን), mas o glossário já tinha Qenews, Ferezews e Amorews (14:18) para a terminação -ēwəs, e a sétima ordem ዎ dá wo. Também escreveu Metebedzaab, quando ተ é de primeira ordem (Metabedzaab). Antes de propor um nome, procurar no glossário um nome com a mesma terminação ou a mesma letra e seguir a leitura registrada. Evidência: J37-N10, J38-N08, J38-N23 e GLOSSARIO.md, linhas de 14:18. Limite: a regra uniformiza a escrita e não afirma a pronúncia antiga.

### L081: Conferir as contas do próprio texto antes de juntar dois números

Data: 09/12/2026. Em 44:33 o primeiro português leu ሰብዓ ፡ ወኀምስቱ como setenta e cinco e fez todos morrerem solteiros no Gebts. As somas do capítulo (44 de Leya, 26 de Rahel) dão setenta, e os cinco mortos sem filhos estão nomeados em 44:28-31. Em listas e genealogias, somar os números parciais do próprio capítulo antes de fixar um total; quando a forma admite as duas leituras, ficar com a que o texto sustenta e marcar [?] com nota. Evidência: J44-N33 e cmp-44 nas notas do apoio. Limite: a soma não autoriza emendar um número do ge’ez; em 44:21 o texto diz cinco e o total pede seis, e o português mantém cinco, com nota.

### L082: Ler o tema do verbo e a classe do numeral, não só a raiz

Data: 09/12/2026. O primeiro português deu a ተጋአዘ (43:2) o sentido de repreender, que o Leslau dá ao radical simples; a forma tagāʾaza é recíproca, contender. Em 45:12 leu ራብዕተ, ordinal, como quatro, cardinal (አርባዕተ). Antes de traduzir, identificar o tema derivado (ta-, ʾa-, ʾasta-, tā-) e a classe do numeral, e procurar no dicionário o sentido daquela forma. Evidência: J43-N02, J45-N12, 05-traducao/jubileus/01-edicao-comparada/_trabalho/leslau-relatorios/les4246-rel-43.md. Limite: o dicionário nem sempre separa os temas; quando não separa, a dúvida fica marcada.

### L083: Na releitura, contar as palavras pequenas

Data: 09/12/2026. A comparação achou palavras do ge’ez que o primeiro português deixou cair: o dativo ሊተ em 42:11, o segundo ወእምከመ em 43:12, በከመ em 43:15, o verbo አቅደመ em 43:18, a preposição እም de እምቅድመ ፡ ገጸ em 45:8. Nenhuma foi achada na releitura do próprio tradutor. Na releitura contra a fonte, percorrer o versículo palavra por palavra e conferir conjunções, preposições e verbos auxiliares, que são os que mais caem. Evidência: J42-N11, J43-N12, J43-N15, J43-N18, J45-N08. Limite: idiomatismo pode justificar a forma portuguesa, desde que o literal fique em nota.

### L084: O primeiro português tem de levar ao texto tudo o que a análise marcou

Data: 09/12/2026. Em 49:10, 49:18 e 50:13 a análise tinha a perífrase de continuidade (ይኩኑ ... እለ, ይኩኑ ... እንዘ: sejam os que vêm, estejam guardando); o primeiro português a trocou por um verbo simples. Em 50:3 a análise tinha o subjuntivo, em 50:11 o advérbio ወትረ, em 50:12 o primeiro እመሂ; o primeiro português não seguiu nenhum dos três. Depois de escrever o versículo, conferir item por item a análise contra o português, e não só o português contra o ge’ez. Evidência: cmp-50, itens A1, A4, A5, A6, e J49-N10, J49-N18, J50-N13 nas notas. Limite: a análise também pode errar (50:8 ዘይጸውር foi lido como finalidade nos dois), e a conferência com a fonte continua necessária.

### L085: A leitura dos tradutores anteriores não substitui a forma do texto de trabalho

Data: 09/12/2026. Em 50:4 o texto de trabalho tem ያዐድው, causativo singular, faça atravessar, com Egziabher como sujeito; o primeiro português deu atravessem, a leitura de Dillmann, Charles e todos os tradutores anteriores, que vem de outros manuscritos. Em 49:12 e 49:19 o modo do verbo (indicativo, subjuntivo) também tinha sido trocado. Antes de traduzir, ler prefixo e desinência do verbo na forma impressa; a leitura corrente entra em nota como variante. Evidência: cmp-50 A2; J50-N04; J49-N12; J49-N19. Limite: quando a forma é ambígua no próprio ge’ez, ela fica marcada, sem escolha silenciosa.

### L086: Palavra que não se encaixa pode ser empréstimo grego

Data: 09/12/2026. Em 48:2 o primeiro português leu አላቴ como preposição, junto a; o Leslau a registra como o grego ἐλάτη, abeto (p.21/PDF73), com grafia ligeiramente diferente. No mesmo lote, ፒሳ (pez), አስፋሊጦ (asfalto) e ጳስካ (Paska) também vêm do grego. Quando uma palavra não tem raiz semítica visível ou não cabe na frase, procurar no Leslau a origem grega antes de forçar um sentido. Evidência: J48-N02, J47-N04, J49-N02, 05-traducao/jubileus/01-edicao-comparada/_trabalho/leslau-relatorios/les4750-rel-48.md. Limite: a origem grega explica a forma; o sentido no contexto continua decidido pelo texto, e a identificação fica com [?] quando o verbete diverge na grafia.

### L087: Varredura por raiz acha a deriva de termos entre lotes

Data: 09/12/2026. Na revisão F49, a comparação forma por forma deu 245 casos, quase todos flexão. Reduzir cada palavra ge’ez ao esqueleto de consoantes e cruzar com a família da palavra portuguesa deu 115 pares legíveis e achou deriva real: ተምዐ fixado como indignar-se no capítulo 3 e traduzido irar-se depois; ፈነወ enviar até o lote 37 e mandar a partir dele; ሠረወ extirpar, arrancar e desarraigar em lotes diferentes. A causa foi consultar o glossário pela palavra portuguesa e não pela grafia ge’ez (L055). Rodar a varredura ao fim de cada livro, antes do balanço, e consultar o glossário pela grafia original durante a tradução. Evidência: 05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/revisao-b-termos.md, varredura-pares.md, termos-aplicados.json. Limite: o script liga palavras pelo som; homônimos de consoantes (ሰምዐ e ስምዕ) e sentidos distintos da mesma raiz pedem leitura humana, e nada substitui a releitura contra a fonte.

### L088: Leitor independente acha o que a releitura do próprio tradutor não acha

Data: 09/12/2026. No lote 1-5 da revisão F49, cinco leitores sem a conversa da tradução, com roteiro comum e imagens das fontes, acharam erro de texto em 90 de 163 versículos que já tinham passado por comparação com o apoio e por releitura integral da transcrição em 08/12, além de três erros de transcrição. O padrão é o de L083: palavras pequenas, sobretudo o ወ entre orações, e formas verbais trocadas pela leitura de Gênesis ou do inglês (3:6, 4:23, 4:24, 5:23). Funcionou: o leitor só escreve propostas com página e linha; quem aplica confere cada uma contra o ge’ez e reabre a imagem antes de tocar no texto de trabalho. Evidência: 05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-01-05/RELATORIO.md, aceitas.json, aplicadas.json. Limite: os leitores também erram (1:7, 2:29, 3:19 recusadas); a proposta não entra sem conferência. Custo alto (cerca de 290 mil tokens e 15 minutos por capítulo).

### L089: Marca [?] por verbete não localizado se fecha abrindo o verbete

Data: 09/12/2026. Na frente C dos lotes 6-10 e 11-15 da revisão F49, 21 das 67 marcas [?] fecharam. Quase todas tinham sido postas com a nota "verbete não localizado no Leslau nesta sessão" (8:15, 8:30, 9:8, 10:3, 10:6, 10:20, 10:21, 10:30, 11:23, 11:24, 14:9). O leitor achou o verbete pela raiz certa: o ወ inicial de ወፈጡ é da raiz wafaṭa, ትሤሮ é de śarrawa, ይመብሉ é de mabbala. As marcas de dúvida real, de leitura ou de texto corrompido, ficaram. Evidência: 05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-06-10/propostas-C.md e 05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-11-15/propostas-C.md. Condição de uso: antes de pôr [?] por falta de verbete, procure a raiz sem prefixos e sufixos e com as letras fracas (ወ, የ, አ) dentro da raiz; anote a página aberta. Limite: o verbete confirma o sentido da palavra, não a construção; 6:17 (nova aliança) e 6:7 (em vossas almas) mudaram o texto e mantiveram a marca.

### L090: Varredura de termo pela raiz inclui as grafias da mesma letra; nota de transcrição também se confere

Data: 09/12/2026. Na revisão dos lotes 16-25 de Jubileus, três ocorrências de ሠረወ (20:4, 24:31, 24:33) tinham ficado arrancar depois da frente B, que fixou extirpar: estavam escritas ይሤሮ e ይሠሮ, e a busca não pegou a variação ሠ/ሤ. Em 24:33 a nota dizia que o impresso reaberto confirmava ዐ; a imagem ampliada e o lema do aparato mostraram ፀ, e a palavra fechou como gravado (Leslau p.444/PDF496). Evidência: 05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-21-25/RELATORIO.md, propostas-24-A.json e propostas-24-C.json. Condição de uso: na varredura de um termo, procure a raiz com todas as ordens das letras (no ge’ez, as sete vogais de cada consoante e as consoantes de mesmo som, como ሠ e ሰ, ጸ e ፀ); uma nota que afirma a leitura do impresso não substitui reabrir a imagem quando o sentido não fecha (F37). A contagem automática de ወ e e (contar_e.py) ajuda a checar se um leitor deixou passar palavra caída, mas só aponta; o julgamento é versículo a versículo. Limite: a contagem confunde ወ da raiz e números compostos.

### L091: Depois de corrigir a tradução, conferir se a análise ainda descreve a leitura antiga

Data: 09/12/2026. A revisão independente de 1QapGen I-II encontrou a correção nominal de II,1 já na nota, mas a análise ainda chamava concepção/gravidez de verbos. A transcrição e o português já tinham רטת em II,19; a análise continuava atribuindo tremor a II,17. Havia também deslocamento de על em II,9 e do vacat de II,11. Foram corrigidos dezoito campos de análise, sem nova troca das letras recebidas. Evidência: [relatório](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-I-II/RELATORIO.md), propostas e aplicadas.json; impresso p.28,30/PDF53,55. Condição de uso: ao revisar uma unidade retificada, confrontar dados, análise corrente, notas e cópias de leitura; preservar o registro inicial como histórico, mas identificar claramente qual análise vale agora. Limite: sincronizar arquivos não demonstra a interpretação; I,26, II,13 e II,20 continuam marcados, e o dicionário não resolve a sintaxe perdida. É uma lição da revisão parcial; o balanço final do livro só será atualizado como concluído depois de todos os lotes.

### L092: Depois de aplicar as trocas, conferir os títulos de nota e repassar o contador de "e"

Data: 09/12/2026. Na revisão dos lotes 26-35 de Jubileus, cinco títulos de nota continuaram com a palavra trocada no texto: 26:8 (escarnece), 27:6 (deixar), 30:13, 32:6 (cada manhã) e 32:12 (colheita). Os leitores A, que liam palavra por palavra, deixaram passar dois "e" que `contar_e.py` achou depois da aplicação: 30:22, ወእመሰ vertido "Mas se", e 33:16, o primeiro membro de uma lista de três. Evidência: [lote 26-30](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-26-30/RELATORIO.md) e [lote 31-35](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-31-35/RELATORIO.md).

Uso: depois de `aplicar_lote.py`, procurar nos títulos de nota as palavras que saíram do português, e abrir no ge’ez cada aviso de `contar_e.py`. A maioria dos avisos é falso alarme (ወ da raiz, números), mas o contador pega o "e" que o leitor deixou passar. Limite: o contador não acha "e" sobrando nem a partícula trocada por outra; isso continua com o leitor.

### L093: Procure também a forma de dicionário e suas remissões, além da raiz provável

Data: 09/12/2026. Em V,8 de 1QapGen, a primeira consulta só tinha a família אמן, I p.77-78/PDF93-94, e deixava fiel [?]. A forma מהימן está em I p.347/PDF363, sob a família הימן, com o sentido fiel/confiável; a imagem foi aberta e a marca lexical fechou. Condição de uso: depois da busca pela raiz sem afixos, pesquisar também a forma recebida e os lemas alternativos/remissões do dicionário, sobretudo em verbos fracos ou formas causativas lexicalizadas. Limite: encontrar a entrada fecha o léxico neste contexto, sem recuperar o referente da frase cortada nem resolver construções de outras passagens. Evidência: [relatório](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-V-VI-VII/RELATORIO.md). Revisão integral ainda em andamento.

### L094: Uma letra restaurada pode exigir colchetes em toda a palavra portuguesa

Data: 09/12/2026. Em XIX,12,18,23,24 e XX,31, o rascunho marcava só a conjunção ou a palavra anterior, deixando passei, temo, muito, Mitsrayin ou ouro como se estivessem integralmente conservados. As imagens p.38-42/PDF63-67 mostram que a restauração alcança letras dessas palavras. Uso: conferir os limites dos colchetes letra por letra antes de marcar a palavra portuguesa inteira, sobretudo quando o colchete cruza espaço. Limite: os colchetes portugueses indicam dependência de restauração parcial, não perda total do vocábulo; a fonte original preserva o alcance exato. Evidência: [relatório](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-XIX-XX/RELATORIO.md). Revisão integral ainda em andamento.

### L095: Capítulo sem releitura palavra por palavra guarda quedas reais, mesmo depois da frente C

Data: 10/12/2026. Os capítulos 47 a 50 de Jubileus passaram só pela frente C (marcas [?]) no lote 46-50. A releitura A feita depois (F55) trocou o texto em 22 de 67 versículos, quase todos por "e", preposição ou pronome caídos (48:4, 49:9, 50:5, 50:9). Também mostrou que um ሰ final pode ser do próprio nome: em 48:10, ፈውሰ é o acusativo de ፈውስ, e a partícula -ሰ estava em outra palavra. Uso: não dispensar a frente A num capítulo só porque a frente C passou ou porque o contador de "e" dá poucos avisos; antes de ler um ሰ final como porém, conferir se ele pertence ao radical. Limite: a taxa vale para este livro e este rascunho; o contador não separa sozinho numeral, raiz e jussivo. Evidência: [relatório](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-47-50-A/RELATORIO.md).

### L096: Confira a segmentação antes de afirmar que uma palavra não está no original

Data: 10/12/2026. Em XX,7 de 1QapGen, a nota antiga dizia que mãos não estava escrito. ודלידיהא admite ו + ד + ל + ידיהא: e o que [é] de suas mãos. A revisão retirou tudo, que não corresponde a כול nessa expressão, e não acrescentou fazem. Evidência: Study Edition p.40/PDF65; Jastrow I p.563-564/PDF579-580, imagens abertas; [balanço](05-traducao/mar-morto/02-genesis-apocrifo/balanco.md), [lote XIX-XX](05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/lote-XIX-XX/RELATORIO.md).

Uso: em formas com prefixos e sufixos, confrontar a palavra recebida inteira com segmentações gramaticalmente possíveis antes de declarar um conteúdo ausente ou não encontrar sua entrada. Limite: segmentar não autoriza mudar letras, resolver toda flexão rara ou escolher uma variante sem os quatro passos da F37. A revisão deste rascunho está concluída; dúvidas e aprovação de Walber continuam pendentes.

### L097: Regra de apresentação fixada no início precisa ser conferida no livro inteiro

Data: 10/12/2026. A F13 (nome tradicional entre parênteses na primeira ocorrência do livro) foi seguida nos capítulos 1 a 5 de Jubileus e esquecida depois: 35 nomes tinham a glosa e 272 não. Nenhuma conferência por lote olhava isso, porque cada lote só via os próprios nomes. Uso: ao fechar um livro, rodar por script cada regra de forma (F11, F13) contra a tabela de nomes, do primeiro ao último capítulo, e corrigir antes do balanço. Limite: o script acha a primeira ocorrência pela tabela do leitor; nome fora da tabela não entra. Evidência: [relatório](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/frente-D/RELATORIO.md).

### L098: Revisor sem a conversa acha o que três frentes deixaram passar

Data: 10/12/2026. Depois das frentes A, B, C e D de Jubileus, dois revisores sem a conversa leram 50 unidades sorteadas e acharam algo a trocar no texto em 14. Os tipos: sufixo escrito numa letra só (ያልህቀ, ያውድቀ), gênero do verbo que o português apagou (ወጸውዐ, e ele chamou), preposição repetida (ማእከሌየ ፡ ወማእከሌከ), termo que variou longe do resto (ክብር, ዐስብ) e nota que não acompanhou o texto. Uso: em cada livro, fechar com uma amostra sorteada lida por outro modelo, e estender cada achado ao livro inteiro por busca antes de aplicar. Também: o Markdown do capítulo 1 de Jubileus não sai do gerador e precisa de acerto à mão. Limite: amostra de uma unidade por capítulo; a taxa estimada vale para este livro. Evidência: [relatório](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/revisor/RELATORIO.md).

### L099: Pontos de lote acumulados pedem triagem antes das perguntas, e varredura de pronome precisa de conferência

Data: 10/12/2026. Os pontos "para Walber" de oito lotes de Jubileus somavam mais de quarenta itens; a triagem resolveu 19 sem pergunta (conferência no original ou regra já fechada) e reduziu as perguntas a 15 e uma extra. A varredura da F70 foi proposta por um subagente com o ge’ez de cada unidade e o trecho antigo único: 239 propostas, todas casaram, porque o subagente reconferiu os dados que mudaram durante o trabalho. Na conferência mudaram 5 propostas e entraram 5 colchetes: o subjuntivo de primeira pessoa é igual ao de terceira em português (para que [eu] seja, depois que [eu] morrer), e ወጸውዐ masculino pede [ele] chamou depois de ela deu à luz em todas as ocorrências, não só nas propostas. Uso: triar antes de perguntar; contar os pontos antes de anunciar o número; varredura de pronome com trecho antigo único, conferência das leituras ambíguas e extensão do padrão às unidades sem proposta. Limite: os critérios de pronome valem para prosa narrativa com diálogo. Evidência: [triagem](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/pontos-lotes/triagem.md), [registro](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/pontos-lotes/aplicadas.json).

### L100: A extração caractere a caractere desloca o que está acima da linha e o vacat

Data: 10/12/2026. Em 4Q201 a extração da Study Edition pôs em outra posição ou em outra linha cinco letras ou palavras escritas acima da linha (ii,1; ii,5; iii,13; iii,21; iv,3) e o vacat da coluna v, que foi do fim de v,4 para o começo de v,5. Todos foram achados na imagem da Study Edition (p. 400-402 / PDF 425-427) e na transcrição diplomática de Milik (p. 340-343 / PDF 355-358). Confirma L016 em outra parte da mesma edição e a estende ao vacat. Uso: antes de traduzir, abrir na imagem cada inserção acima da linha e cada vacat e conferir linha e posição. Limite: é defeito da camada de texto desta edição, não do manuscrito; não autoriza mudar a fonte recebida. [balanço](05-traducao/mar-morto/03-enoque-aramaico/balanco.md)

### L101: O Jastrow dividido entre consulentes, com imagem obrigatória, muda escolhas

Data: 10/12/2026. No lote 4Q201 ii-vi, três consulentes em paralelo, com roteiro comum e a página aberta em imagem, cobriram 107 verbetes em cerca de 20 minutos. Nove escolhas do primeiro português mudaram: אדיק é examinar, não olhar para baixo; o Ithpeel de רמי é lançar-se; o de חטא é ser tentado; המס é outra palavra. Uso: ler o verbete antes de fechar a linha; quando ele não sustenta o sentido do contexto, [?] e REVISAO-PENDENTE (F28). Limite: o corpus do Jastrow é posterior a Qumran; o verbete orienta, não decide. As páginas citadas pelos consulentes foram conferidas pelo tradutor antes de entrar. [balanço](05-traducao/mar-morto/03-enoque-aramaico/balanco.md)

### L102: Num paralelo, só a letra conservada é evidência

Data: 10/12/2026. Em 4Q202 e 4Q204 muitas palavras estão restauradas pelo editor a partir do próprio 4Q201; usá-las para confirmar 4Q201 seria circular. Contando só as letras fora de colchetes nos dois testemunhos, saíram treze diferenças e vinte e quatro restaurações confirmadas; nenhuma das dúvidas abertas fechou, porque as palavras duvidosas estão restauradas também nos paralelos. A faixa de versos de cada paralelo vem do cabeçalho da edição: 4Q202 iv, previsto no plano, não cruzava com 4Q201. Uso: conferir cada letra citada na imagem e na transcrição diplomática; deixar o paralelo em nota (F84) e os colchetes no texto. Limite: vale para testemunhos fragmentários editados uns pelos outros; não se aplica a textos completos. Conversa com L019 e L024. [balanço](05-traducao/mar-morto/03-enoque-aramaico/balanco.md)

### L103: Em lote curto, o leitor independente acha sobretudo páginas e desigualdades

Data: 10/12/2026. O leitor sem a conversa (Fable 5.2) fez 18 propostas no lote 4Q201 ii-vi, todas confirmadas: páginas de Milik erradas nas colunas iv-vi, a mesma forma tratada de dois modos (ד[ן, לכן, קלה), uma lacuna inexistente no fim de ii,11 e o sinal de parênteses da edição ausente no português. Sete mudaram o texto. Uso: antes de citar, conferir a página na camada de texto do PDF; antes de fixar colchete ou sentido, procurar no lote a mesma forma. Limite: o leitor confirmou o aramaico contra a Study Edition, mas não reabriu o Jastrow nem as pranchas. Confirma L098 num lote de 69 registros de linha. [balanço](05-traducao/mar-morto/03-enoque-aramaico/balanco.md)

### L104: Ferramentas do material ficam na pasta, e o gerador comum se testa contra os outros livros

Data: 10/12/2026. O script de extração da etapa 3 de 4Q201 não foi guardado e teve de ser refeito na etapa 8 (`_trabalho/scripts/extrair_linhas.py`), com teste contra a coluna ii já conferida. Na etapa 9, o gerador comum do leitor esperava colunas em romano maiúsculo, e 4Q201 numera i a vi; uma linha resolveu, e os leitores de Jubileus, 1QS e 1QapGen saíram idênticos. Uso: guardar em `_trabalho/scripts/` todo script que produz fonte ou dados; ao mudar o gerador comum, gerar de novo todos os livros e conferir que só o novo muda. Limite: técnica de trabalho; não muda texto nem regra editorial. [balanço](05-traducao/mar-morto/03-enoque-aramaico/balanco.md)

### L105: Numerar versículos pela imagem: alinhamento, mosaico e uma prova pelo sinal

Data: 10/12/2026. Na etapa 3 de 1 Enoque em ge'ez, os 1060 versículos foram cortados no texto de HaCohen pelos números da margem de Dillmann: um script mediu as linhas da imagem, alinhou as palavras impressas às digitais pela largura e cortou no :: da linha numerada. Cada corte foi visto num mosaico (linha impressa e palavras de HaCohen embaixo); 28 erros do alinhamento e 4 cabeçalhos de capítulo foram corrigidos à mão. Depois, a lista dos versículos que não terminam em ። apontou um corte uma palavra adiantado (93:13) que o mosaico deixara passar. A contagem de Charles pela camada OCR só serviu de guia: onde ela destoava, a imagem resolveu (páginas de 41 capítulos vistas), e sobraram duas diferenças reais (6 e 28). Uso: em texto digital sem versículos, guardar o mapa de cortes e as correções em arquivo, conferir a junção contra a fonte por script e conferir o sinal final de cada versículo. Limite: vale para impressos com versículo na margem; o PDF de Dillmann tem páginas repetidas e uma coberta pela mão do digitalizador, que precisam de lista própria. [notas](05-traducao/enoque/01-geez-dillmann/_trabalho/notas-numeracao.md)

### L106: No tipo de Dillmann, letras parecidas se decidem por comparação na mesma página, e o que não se decide fica

Data: 11/12/2026. Na etapa 7 de 1 Enoque em ge'ez (capítulos 2 a 36), cada letra duvidosa foi ampliada de 9x a 16x e comparada com a mesma letra em outras palavras da página. A comparação resolveu ኈ e ኍ (33:3, o anel de ኈ em ወኈለቁ contra o ኍ sem anel de በኍልቆሙ, na linha seguinte), ፎ e ፈ (33:4) e ፅ e ፀ no aparato (32:6). Não resolveu ራ e ሬ (32:4 ጽራእ: o ሬ de ፍሬሁ e o ራ de እቤራዊት têm o mesmo desenho a 14x), nem a marca no alto de የኀልፉ (36:3): ficou a forma recebida, com nota, pela F37. Uso: antes de propor troca, achar na mesma página outra ocorrência certa de cada uma das duas letras; se o desenho não as separa, a forma recebida fica, e o dicionário só confirma, não decide. Limite: vale para o tipo da edição de Dillmann 1851 nessas resoluções; outra impressão pede nova comparação. [diário](DIARIO.md)

### L107: A transcrição de HaCohen tem separadores falsos dentro da palavra

Data: 11/12/2026. Nos capítulos 2 a 36 de 1 Enoque em ge'ez, a conferência palavra por palavra contra o impresso achou palavras partidas por ፡ na transcrição de HaCohen que o impresso traz inteiras (X36 a X38, X41 e X46, esta em 32:2, አድባ ፡ ር por አድባር), além de um ። trocado por ፡ (X45). As duas transcrições comparadas na etapa 4 não apontaram esses casos. Uso: ao extrair o versículo, desconfiar de "palavra" de uma ou duas letras que não seja partícula conhecida e conferi-la no impresso; registrar a troca em trocas.py e em retificacoes-transcricao.json. Limite: são erros de digitação da transcrição; o texto de Dillmann não muda. [diário](DIARIO.md)

### L108: Leslau se acha pela camada de texto e se cita pela imagem

Data: 11/12/2026. A camada OCR do Leslau 1987 confunde as letras com diacrítico (ḫ, ṣ, ʾ, ʿ) e as palavras ge'ez, mas acha a página quando a busca é pelo sentido inglês entre aspas ('blow, 'open, 'count) ou pelo cabeçalho da página. Na etapa 7 todos os verbetes citados (mais de cem) foram achados assim e abertos em imagem, duas páginas por vez; a página impressa é a do PDF menos 52. Uso: procurar o sentido inglês na camada de texto, abrir a página em imagem e só então citar página e PDF; quando a busca não acha, abrir as páginas vizinhas pela ordem alfabética do cabeçalho. Limite: a busca falha em formas raras ou sem glosa inglesa comum; nesse caso vale a ordem alfabética. [diário](DIARIO.md)

### L109: O leitor independente acha sobretudo o ወ caído, o sufixo que antecipa o nome e o lema do aparato

Data: 11/12/2026. Nos sete lotes da etapa 7 de 1 Enoque em ge'ez, o leitor independente (Fable 5.2, sem a conversa) apontou "e" faltando (28:2 ወባሕቱ, E, porém, F51), partículas caídas, sufixo que antecipa o nome traduzido sem o pronome, desigualdades com capítulos anteriores (ማእከሎሙ, entre eles) e lemas do aparato mal copiados (ጽ por ፅ, siglas). O aparato de Dillmann escreve às vezes o lema com outra letra que o corpo (ጽ e ፅ; ወጸሐፈ no aparato, ወጸሐፎ no texto em 33:4). Uso: antes de entregar o lote, contar os ወ por versículo, reler cada sufixo antecipado e copiar o lema do aparato ampliado, com a letra que ele traz. Limite: o leitor não abre o Leslau nem o apoio inglês; as escolhas de sentido continuam com quem traduz. [diário](DIARIO.md)

### L110: Margem, aparato e apoio podem numerar diferente; a margem de Dillmann manda

Data: 11/12/2026. No capítulo 28 de 1 Enoque em ge'ez a margem de Dillmann não traz o ፫, mas o aparato fala de V. 3 e Knibb abre um 28:3 no mesmo ponto. A numeração do projeto segue a margem (etapa 3), e a diferença vai em nota no capítulo. Uso: quando aparato ou apoio citarem versículo que a margem não tem, localizar o trecho pela palavra e não pelo número; anotar a diferença. Limite: só a numeração; o texto não muda. [diário](DIARIO.md)

### L111: Pontos cardeais em ge'ez: cada palavra com a sua forma, e ሰሜን em dúvida

Data: 11/12/2026. Os capítulos 18 a 36 de 1 Enoque em ge'ez usam várias palavras para as direções: ጽባሕ e ምሥራቅ (oriente), ዐረብ e ምዕራብ (ocidente), መስዕ (norte), አዜብ (sul) e ሰሜን, que o Leslau dá como sul e norte (p.503/PDF555). As quatro primeiras ficaram fixas; ሰሜን ficou sul [?] em 24:2 e 26:2, com nota e linha em REVISAO-PENDENTE, porque o próprio verbete não decide e o contexto do monte santo não basta. Uso: ao achar ሰሜን nos livros astronômico e dos sonhos, reabrir a dúvida com o contexto do capítulo e manter a mesma escolha enquanto ela não for decidida. Limite: a decisão final é de Walber, na revisão (F28). [diário](DIARIO.md)

### L112: Verbo fixado no glossário também deriva entre lotes

Data: 11/12/2026. Nos capítulos 54, 64 e 67 a 69 de 1 Enoque em ge'ez, አስሐተ saiu como desencaminhar, quando o glossário fixa fazer errar desde 19:1; o mesmo aconteceu com አማሰነ (destruir por corromper, 69:27) e com አምነ sem objeto (crer por confessar, 69:24). Os nomes estavam todos conferidos; os verbos não. Uso: antes do primeiro rascunho de cada lote, procurar no GLOSSARIO.md os verbos da análise, e não só os nomes e títulos. Limite: variação pedida pelo contexto continua possível, com o motivo no glossário. [diário](DIARIO.md)

### L113: O ge'ez citado nas notas se confere contra a fonte por script

Data: 11/12/2026. No lote 7 da etapa 8 (1 Enoque 67 a 71), um script comparou cada palavra ge'ez das notas com a fonte de trabalho do capítulo e achou cerca de 50 citações com ወ faltando ou letra trocada (ይኬይዱ por ይከይዱ, ወሖረ por ወየሐውር). A tradução estava certa; as citações tinham sido escritas de memória. Uso: rodar a conferência das citações antes de chamar o leitor independente; só lemas do aparato e formas de variante podem ficar fora da fonte. Limite: o script confere a letra, não a análise. [diário](DIARIO.md)

### L114: Título com várias formas se pergunta cedo, uma forma por vez

Data: 11/12/2026. O Livro das Parábolas chama a figura de ወልደ ፡ ሰብእ, ወልደ ፡ ብእሲ, ወልደ ፡ እጓለ ፡ እመሕያው e, em 62:5, ወልደ ፡ ብእሲት. Walber decidiu em quatro perguntas (F95 a F98), e cada resposta mudou notas de lotes já prontos (60:10, 62:5, 69:29, 71:14). Uso: num livro novo, levantar no começo todas as formas de cada título e perguntar ao Walber antes do primeiro lote que as use. Limite: a pergunta segue a regra de uma por vez, com recomendação. [diário](DIARIO.md)

### L115: Lema do aparato leva a posição que o aparato dá

Data: 11/12/2026. Nos lotes 6 e 7 da etapa 8, o leitor independente achou lemas que o aparato de Dillmann marca como o primeiro ou o segundo (priore, posterius) e que a nota dava sem posição (62:4, 63:3, 65:6, 70:3), e um numeral lido errado (71:6, A ፩ e não ፸). Uso: copiar para a nota a posição do lema e o versículo sob o qual o aparato o põe; numeral do aparato se lê a 12x ou mais, ao lado do mesmo numeral no texto. Limite: quando o aparato não diz qual ocorrência é (69:23), a nota diz isso. [diário](DIARIO.md)

### L116: Variante do aparato que parece igual ao texto se compara letra a letra na página

Data: 12/12/2026. No lote 3 da etapa 9 (1 Enoque 79 a 82), três leituras do aparato de Dillmann que a nota dava como sem diferença visível fecharam a 8x a 16x quando cada letra foi comparada com outra ocorrência da mesma letra na mesma página: 81:6 ACDE ወታሰምዕ (ሰ, não ስ), 82:19 A ይታልዋ (ል, não ለ), e 82:20, onde as siglas estavam trocadas (AB ጌዳኢያል, com a argola do ጌ; E ጊዳኢያል). Uso: antes de escrever que a diferença não se vê, achar na página uma ocorrência certa de cada letra candidata, como na L106 para o corpo. Limite: acima de 12x a digitalização borra; a comparação vale mais que o zoom. [diário](DIARIO.md)

### L117: Sufixo plural não faz o nome plural

Data: 12/12/2026. O leitor independente do lote 3 da etapa 9 achou cinco nomes singulares com sufixo de 3ª plural vertidos no plural: ሙፋሮሙ (80:2), ሕሊናሆሙ (80:7), እዝኖሙ (82:3), ክበቦሙ (82:8), ፍሬሆሙ (82:19, com os adjetivos ርሱነ e ብሱለ). Uso: na análise, anotar o número do nome separado do número do sufixo, e conferir isso no passo 5 do método. Limite: nome coletivo singular pode pedir plural em português; então a nota diz. [diário](DIARIO.md)

### L118: Afirmação gramatical de uma nota se testa contra outro caso do livro

Data: 12/12/2026. A nota de 78:7 (lote 2 da etapa 9) dava ብርሃነ, antes de ዚአሁ, como acusativo; o leitor do lote 3 mostrou que ወዘርአ ፡ ዚአሆሙ (80:2), sujeito, tem o mesmo -a, o do construto diante de ዚአ. A nota foi refeita um lote depois. Uso: antes de pôr em nota um caso gramatical tirado da terminação, procurar no livro outra ocorrência da mesma construção com função conhecida. Limite: a terminação sozinha não decide o caso diante de ዚአ. [diário](DIARIO.md)

### L119: Consulta casada por pedaço de raiz cita o verbete errado

Data: 12/12/2026. Os scripts de análise da etapa 9 ligam o verbete do Leslau por um pedaço da palavra; ዕለ casou com ላዕለ e መዋዕል, ሐፅ com የሐፅራ e ዐባ com ዐባር, e a coluna Consulta citou ʿəlat, ḥaṣṣa e ʿabya em palavras que não eram essas. O leitor achou três casos no capítulo 80. Uso: manter no script uma lista de exceções e, antes do leitor, ler a coluna Consulta de cada capítulo contra a palavra da linha. Limite: a lista de exceções cresce a cada livro; não prova que as demais ligações estejam certas. [diário](DIARIO.md)

### L120: Leitura do aparato usada contra o corpo também se amplia e se compara

Data: 13/12/2026. Na preparação do lote 2 da etapa 10, o aparato de 88:1 foi lido como D ወዕፁብ, e a troca X131 (corpo ወዕፁብ) foi retirada pela F37, porque uma variante igual ao texto não faria sentido. O leitor independente releu o aparato a 14x, e a 16x ficou claro: D traz ወዕፀብ; o pequeno traço entre o ፀ e o ብ é o do próprio ብ, igual ao de ጸቢብ na mesma linha do corpo, e o corpo tem as duas marcas, o gancho do ፁ e o traço do ብ. A troca foi restaurada. Uso: antes de usar uma forma do aparato para derrubar uma leitura do corpo, ampliar as duas na mesma escala e contar os traços, letra por letra, como na L116. Limite: o ብ deste tipo tem traço à esquerda, e ele se confunde com o gancho do ፁ quando as letras se encostam. [diário](DIARIO.md)

### L121: No gerúndio ge'ez, o sufixo marca o sujeito

Data: 13/12/2026. Em 89:77 (ወነሢኦ ፡ አንበረ ... ኪያሁ ፡ መጽሐፈ) e 90:22 (ወነሢኦሙ), o primeiro rascunho leu o sufixo do gerúndio como objeto (tomando-o, depositou-o), e o objeto saiu duas vezes. O sufixo do gerúndio diz quem faz a ação; o objeto, quando falta, vai entre colchetes: tomando[-o]. Uso: na análise, anotar o sufixo do gerúndio como sujeito e procurar o objeto no verbo principal. Limite: o objeto implícito entre colchetes continua sendo escolha do tradutor. [diário](DIARIO.md)

### L122: Frase ge'ez de uma nota se confere contra o próprio capítulo, não contra o livro

Data: 13/12/2026. A conferência da L113 procura cada palavra ge'ez das notas em qualquer capítulo do livro, e por isso deixou passar frases citadas de memória cujas palavras existem noutros lugares: 89:1 ብእሴ por ሰብአ, 89:15 ወአኀዙ por ወወጠኑ, 89:29 ውስተ ፡ ርእሱ por ዲበ ፡ ድማሑ, 89:33 com a ordem trocada, 89:35 com ወአኀዘ por ወእምዝ ፡ አኀዘ, 88:3 ውስተ ፡ ንቅዐተ por በንቅዐተ. Um segundo teste, frase por frase contra a fonte do capítulo e as variantes dele (chk3.py), achou as seis. Uso: rodar os dois testes antes do leitor; o que sobra deve ser forma de dicionário ou citação marcada de outro capítulo. Limite: o teste não diz se a citação está no versículo certo dentro do capítulo. [diário](DIARIO.md)

### L123: Sufixo antecipado cai mais quando o nome vem antes de ለ

Data: 13/12/2026. O leitor do capítulo 89 achou seis nomes com sufixo de 3ª pessoa seguidos de ለ e do nome que o sufixo antecipa, vertidos sem o pronome: ተክሎሙ ፡ ለእለ (89:39), ሐጕሎሙ ፡ ለለ (89:62), ግብሮሙ ፡ ለኖላውያን (89:63), ሐጕሎሙ ፡ ለኖላውያን (89:64), መብዝኅቶሙ ፡ ለእልኩ (89:66). Nos verbos (enviou-a, à ovelha) a F94 já era seguida; nos nomes, não. Uso: na análise, marcar todo nome com sufixo seguido de ለ e conferir no passo 5 que o português diz a destruição deles, dos pastores. Limite: quando o nome com ለ é dativo e não genitivo, a construção é outra. [diário](DIARIO.md)

### L124: Leitor independente com brief próprio troca de modelo sem perder o lote

Data: 13/12/2026. No lote 2 da etapa 10, os três leitores Fable 5.2 pararam no limite de uso; o capítulo 88 já estava gravado, porque o brief manda gravar cada capítulo ao terminá-lo. O resto foi relido pelo Sonnet 5.5 com o mesmo brief, que traz páginas, linhas e regras, e o leitor continuou independente de quem traduziu. Um dos leitores deixou três rascunhos (mk.sh, f.txt, md39.txt) na pasta do capítulo, e eles entraram no commit do lote; saíram no commit seguinte. Uso: manter o brief completo em arquivo; dizer no brief que rascunhos vão para o scratchpad; antes do commit, listar os arquivos de cada pasta de capítulo. Limite: outro modelo pode achar outro tipo de erro; o diário registra qual modelo leu cada parte. [diário](DIARIO.md)

### L125: Leitor do livro se confere pela contagem de capítulos e versículos

Data: 15/12/2026. Os dois geradores dos leitores de 1 Enoque em ge'ez procuravam pastas cap?? (dois dígitos) e ordenavam como texto. No lote 3 da etapa 11 os capítulos 100 a 104 ficaram de fora dos dois leitores, sem erro, e o diário daquele lote registrou os leitores como gerados; a falta só apareceu no lote 4, quando a contagem não mudou (960 versículos). O padrão passou a cap* com ordem numérica, e os leitores têm 108 capítulos e 1060 versículos. Uso: depois de gerar, comparar a contagem que o gerador imprime com o número de pastas de capítulo e de versículos dos dados. Limite: a contagem certa não prova a ordem; conferir também a sequência dos capítulos no HTML. [diário](DIARIO.md)

### L126: "O dicionário não registra" só depois do verbete inteiro em imagem

Data: 15/12/2026. A nota de 106:5 dizia que o Leslau não registra para እግር outro sentido além de pé. O leitor independente apontou o contrário, e a página 11 aberta em imagem traz no mesmo verbete ʾəgra ḍaḥāy, ray of sunlight, beams of the sun. A camada de texto tinha a linha; a nota tinha sido escrita pela primeira glosa do verbete. Uso: afirmação negativa sobre um dicionário (não registra, só dá) se escreve depois de ler o verbete inteiro, subverbetes incluídos, na imagem. Limite: vale para o Lexicon de Dillmann do mesmo modo. [diário](DIARIO.md)

### L127: Antes do leitor, cada tradução se confere contra o glossário, nomes comuns e verbos

Data: 15/12/2026. No lote 4 da etapa 11 a conferência das traduções contra o GLOSSARIO.md achou cinco formas fora do que o livro já fixara: ultrapassar para ኀለፈ (18:15), lamentos para አውያት (83:6), sofrimento para ፃዕር, cobiçar para ፈተወ e reluzir para ተወኀወኀ, porque resplandecer já é ተለሐየ. Nenhuma era nome próprio. Uso: antes de mandar o lote ao leitor, procurar no glossário o lema de cada palavra de conteúdo do rascunho, e não só os nomes e os verbos marcados (amplia a L112). Limite: palavra que muda de sentido no contexto pode variar, com o motivo registrado. [diário](DIARIO.md)

### L128: Locução fixa também deriva entre lotes

Data: 15/12/2026. ወይእዜኒ é E agora no livro. Nos lotes 2 e 3 da etapa 11 a locução saiu como E agora também em 97:9, 98:1 e 98:10, lendo o -ni como partícula de realce; a conferência do lote 3 voltou os três lugares a E agora. Uso: as locuções fixas do glossário (ወይእዜኒ, ወሶበ, እስመ ናሁ e outras) entram na mesma busca por script das palavras do glossário. Limite: o -ni de realce existe fora da locução, e ali continua a ser traduzido. [diário](DIARIO.md)

### L129: HaCohen lê ቡ como ብ

Data: 15/12/2026. Das 34 trocas F37 da etapa 11 (X145 a X178), 13 trocam ብ por ቡ: a transcrição perde o traço da segunda ordem do ብ no tipo de Dillmann. No capítulo 108 houve oito falhas do mesmo tipo, e a releitura inteira pela F37 não achou outra. Uso: nos capítulos que faltam conferir, listar por script as formas com ብ em que a gramática pede ቡ (3ª pl. do perfeito, -bu em ስቡሕ, አቡ-) e ampliar cada uma na imagem antes da tradução. Limite: a forma recebida fica quando a imagem não decide (F37). [diário](DIARIO.md)

### L130: Identificador de troca se copia do registro

Data: 15/12/2026. No lote 4 da etapa 11 as notas citavam X172 a X177 com um número de deslocamento e três trocas com a letra errada (ዐ e ረ em vez de ቡ); os identificadores tinham sido escritos de memória. A conferência contra o registro de trocas corrigiu as notas antes das retificações. Uso: as notas citam o identificador, a forma e a letra tirados do registro por script, e não digitados. Limite: nenhum identificado. [diário](DIARIO.md)

### L131: Regra de apresentação do livro se confere por lote, e não só no fim

Data: 15/12/2026. Na conferência final de 1 Enoque em ge'ez, 55 nomes não tinham a glosa ge'ez que a F94 pede na primeira ocorrência do livro, de Lamek (10:1) a Edna (85:3); depois do capítulo 12 a regra só foi seguida no capítulo 69. É a L097 de novo: a conferência de cada lote olhava a forma do nome, não a apresentação. Uso: rodar conferir-forma.py (05-traducao/enoque/01-geez-dillmann/_trabalho/conferencia-final) no fim de cada lote dos próximos livros, com a tabela do leitor do livro. Limite: o script só vê nomes que estão na tabela (L132). [diário](DIARIO.md)

### L132: Nome fora da tabela do leitor passa sem forma portuguesa

Data: 15/12/2026. Matusala (15 vezes), Siol (8) e Abel (1) estavam no glossário, vindos de Jubileus, mas não na tabela de nomes de 1 Enoque; o leitor os deixava sem o nome português e sem o ge'ez, e a conferência de nomes não os via. Na mesma conferência, Teguhan tinha virado Vigilantes em quatro versículos. Uso: listar por lote as palavras com maiúscula no meio da frase que não estão na tabela; cada nome reaproveitado de outro livro entra na tabela do livro novo no lote em que aparece. Limite: nome no início de frase não aparece nessa lista; conferir contra o ge'ez do glossário. [diário](DIARIO.md)

### L133: Markdown de capítulo se remonta quando os dados mudam depois

Data: 15/12/2026. Ao remontar os 108 capítulos de 1 Enoque, enoque-41.md mudou sem que o capítulo tivesse correção nova: a lista de termos dos dados tinha sido corrigida depois da montagem do lote, e o Markdown ficou velho. Uso: toda correção feita nos dados de um capítulo já montado termina com a montagem desse capítulo; no fechamento do livro, remontar todos e olhar o git status. Limite: nenhum identificado. [diário](DIARIO.md)

1 Enoque em ge'ez, edição de Dillmann 1851, pela digitação de Jerabek e HaCohen conferida contra o impresso: rascunho conferido dos 108 capítulos entre 10 e 15/12/2026, 1060 versículos, 323 notas e 72 marcas [?] em 68 versículos; 178 trocas F37; leitor independente em todos os lotes (650 propostas, 564 aceitas). Estilo do capítulo 1 aprovado na F94; títulos e animais decididos nas F95 a F98 e F103 a F105; termos, nomes e aprovação do texto pendentes. As variantes de Charles 1906 não entraram nas notas. Lições L105 a L133. [Balanço](05-traducao/enoque/01-geez-dillmann/balanco.md). O encerramento não valida as dúvidas de F28.

### L134: Aparato de outra edição acha erro de transcrição que a leitura do impresso deixou passar

Data: 15/12/2026. Na etapa 13b de 1 Enoque em ge'ez, a leitura do aparato de Charles 1906 levou a reabrir 90:11: a dúvida geez-90-11 (ይሠርፉ, forma que o Leslau não registra) era erro da transcrição recebida; o impresso de Dillmann traz ወይሠርሩ, o mesmo verbo de 90:8 (troca X179, F37). Uso: quando uma dúvida [?] é forma que o dicionário não tem e a outra edição imprime uma forma registrada, reabrir a imagem do impresso antes de manter a dúvida, como a F37 já pede. Limite: o apoio da outra edição não basta para trocar; a troca só vale se o impresso usado como base trouxer a forma. Balanço: 05-traducao/enoque/01-geez-dillmann/balanco.md, seção 5.

### L135: Leitura de aparato em imagem precisa de conferente que reabra a página

Data: 15/12/2026. Nas 563 propostas da etapa 13b (aparato de Charles 1906, sem camada de texto), o conferente independente corrigiu 220: siglas de manuscrito trocadas (g e ,g, por exemplo), forma de Charles lida errado, número de nota errado e afirmações que a página não faz. Uso: em aparato lido só por imagem, toda proposta passa por um segundo leitor que reabre a página ampliada antes de entrar; o coordenador confere ao menos um ponto por lote. Limite: a taxa vale para aparato denso em tipo pequeno; agentes rodam um de cada vez, por pedido de Walber, depois de duas paradas por limite de uso com agentes em paralelo. Balanço: 05-traducao/enoque/01-geez-dillmann/balanco.md, seção 5.


### L136: Arquivo digital lematizado também erra o que diz de si; contar antes de afirmar

Data: 24/12/2026. Evangelho de Tomé, página 32 (NHC II,2). Escrevi na F112 e no FONTE.md, pela primeira impressão, que o TEI de Dilley (Coptic Scriptorium) não marcava letras restauradas. A contagem por script achou colchetes e ponto sob a letra em 89 linhas, nas páginas 33 a 51, e nenhuma na 32. Na mesma página, o leitor independente achou três notas que atribuíam a um dicionário o que ele não diz (Azevedo citando o Tomé, forma licopolitana de ⲃⲁⲗ, aramaico em Θωμᾶς) e uma omissão do grego posta na linha errada. Uso: antes de afirmar o que uma fonte digital marca ou deixa de marcar, contar no arquivo inteiro; numa nota, cada afirmação aponta a página que a diz, e a etiqueta do lematizador não é fonte. Também: a numeração de linha do arquivo pode não ser a do códice (32,1-18 do arquivo = 32,10-27 do códice), e a marca de espaço não escrito fica na palavra seguinte. Limite: vale para o corpus do Coptic Scriptorium visto até aqui; outro arquivo do mesmo projeto pode ter convenções diferentes. Referência: 05-traducao/nag-hammadi/01-evangelho-de-tome/_trabalho/tome-32-conferencia.md, seção 9.

### L137: No leitor, nome composto pede linha própria na tabela, e hífen não pode ficar no fim da linha

Data: 24/12/2026. Evangelho de Tomé, páginas 33 a 37. Dois defeitos só apareceram na leitura do texto corrido do leitor, com os dados e o Markdown certos. Simon Petros tem uma glosa só, com o copta dos dois nomes, e o gerador a deu inteira a Petros; uma linha Simon Petros na tabela de nomes resolveu. O verbo com pronome partido entre duas linhas do códice (Dize- | nos) saiu com espaço no meio; o pronome passou para junto do verbo na mesma linha. Uso: depois de gerar, extrair o texto corrido do leitor e procurar hífen antes de número de linha e nomes seguidos. Também neste lote, uma glosa de dicionário (hesitar, para ϫⲛⲁⲩ) vinha do grego do fragmento: a página estava certa e o sentido citado não; ver L136. Limite: vale para os livros em formato rolo, em que as linhas da fonte correm juntas. Referência: 05-traducao/nag-hammadi/01-evangelho-de-tome/_trabalho/tome-33-conferencia.md, seção 9, e ferramentas/leitura-fluida/nomes/tome.tsv.

### L138: Strong em PDF com fonte codificada se busca pelo lema na codificação, não pela transliteração

Data: 24/12/2026. Pistis Sophia, capítulo 1. O Abbott-Smith da pasta não tem camada de texto que sirva para o grego, e a busca no Strong (AGES 1997) pela pronúncia não achou nada, porque ela vem hifenizada (moos-tay'-ree-on). O cabeçalho de cada verbete traz o lema grego nas letras latinas da fonte do PDF (musth>rion); tirando acentos e espíritos, a busca acha o verbete com número e página (05-traducao/codice-askew/01-pistis-sophia/_trabalho/strong_achar.py: q = teta, c = qui, v = sigma final, w = ômega, h = eta, x = csi, f = fi, y = psi). Uso: palavras gregas dentro do copta e livros gregos. Limite: o Strong só cobre o Novo Testamento e dá glosas curtas; citar como lido pela camada de texto, não em imagem.

### L139: Dizer que um sentido não está na pasta pede abrir todos os dicionários; nota de aparato se liga à frase pela linha

Data: 24/12/2026. Pistis Sophia, capítulo 1, leitor independente. Duas notas minhas caíram. A primeira dizia que o sentido simplesmente de ἁπλῶς não estava nos dicionários da pasta, depois de olhar só o Strong; estava no Abbott-Smith (p. 47) e, pela raiz, no Azevedo (ϩⲁⲡⲗⲟⲩⲥ, p. 147). A segunda ligava à frase 1:34 uma nota do aparato de Schmidt cujo número é o da linha seguinte, que pertence a 1:35. Uso: antes de escrever que falta verbete, abrir cada dicionário da língua e procurar também a raiz e o adjetivo (L089); antes de citar o aparato, contar as linhas da página e conferir que o número da nota é o da linha da palavra. Também: a contagem de palavras que o Coptic Scriptorium dá é de partes de palavra e sinais (911 no capítulo 1, para 397 palavras escritas); dizer qual das duas se usa. Ritmo medido no capítulo 1, com as ferramentas feitas na hora: cerca de 2 horas para 397 palavras, leitor independente incluído.

### L140: Palavra grega dentro do copta se procura no LSJ pelo lema e pela forma vizinha; verbete da forma exata com outro sentido vai em nota

Data: 24/12/2026. Pistis Sophia, capítulo 1, depois do download do Liddell-Scott-Jones do Perseus (F120; 03-dicionarios/lsj-perseus/FONTE.md). Dos dez termos gregos consultados, oito tinham verbete com o sentido usado, e três marcas [?] saíram do texto. Dois casos pedem cuidado. τριδύναμις não tem verbete; o adjetivo τριδύναμος tem. χαραγμή tem verbete, mas só com o sentido de pão, num papiro tardio; o sentido do texto (marca) é o de χάραγμα. E προβολή tem verbete longo sem o uso do texto. Uso: buscar com ferramentas/lsj_achar.py (lema em letras gregas, acentos dispensados) e ler o verbete inteiro no arquivo de saída; se a forma não aparecer, buscar a forma vizinha (outro sufixo, o adjetivo); citar número do arquivo e identificador do verbete, porque o texto digital não tem página. Limite: o LSJ resume o grego antigo; vocabulário cristão e gnóstico pode faltar ou vir com outro sentido, e aí a marca [?] fica. Não retirar [?] só porque a palavra tem verbete: o verbete precisa trazer o sentido usado. Referência: 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-001-conferencia.md, seção 6.

### L141: A gramática de Steindorff se acha pelo sumário de parágrafos e cita a Pistis Sophia; onde ela diverge da análise usada, a divergência vai em nota

Data: 24/12/2026. Pistis Sophia, capítulo 1, depois do download da gramática de Steindorff, 1904 (F123; 03-dicionarios/steindorff-koptische-grammatik-1904/FONTE.md). O sumário (p. XIII a XIX) dá o parágrafo de cada forma; a camada de texto do PDF acha a página pelo alemão (o copta sai ilegível), e o parágrafo se lê na imagem. Em dez minutos a gramática fechou uma dúvida de análise que tinha ficado aberta por falta de livro: ⲉⲛⲉ é variante de ⲛⲉ (§ 319), e o § 320 cita a própria frase 1:18 com a tradução. Os exemplos trazem a obra no pé da página (PS. é a Pistis Sophia), e vale procurar ali a frase que se está traduzindo. A mesma consulta mostrou uma divergência: para Steindorff o perfeito II é um perfeito simples (§ 300), e a tradução usa foi ... que, pela descrição posterior dos tempos segundos, que não está na pasta. Uso: antes de escrever que a função de uma forma não foi conferida, abrir o parágrafo; quando a gramática da pasta disser outra coisa que a análise usada, manter o texto aprovado, pôr as duas leituras em nota e levar o ponto ao REVISAO-PENDENTE.md. Limite: gramática de 1904, em alemão, com os nomes de tempos da época; não decide sozinha. Referência: 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-001-conferencia.md, seção 7.

### L142: Antes do leitor independente, listar por script como cada palavra do original foi traduzida no livro inteiro

Data: 24/12/2026. Evangelho de Tomé, páginas 38 a 42. Das quatro mudanças de texto que o leitor independente trouxe, duas eram falta de constância: ϣⲱⲡⲉ com o circunstancial era tornar-se em 41,10-11 e virou ser em 42,29; ⲛⲟⲩϫⲉ era lançar em 38,15 e virou pôr em 41,19 e 41,21. As outras duas eram palavras pequenas que a própria análise já trazia, o relativo de 42,5 e o segundo ⲉⲃⲟⲗ de 41,5. Uso: com o arquivo de palavras da fonte, que traz o lema, tirar a lista de linhas de cada verbo e de cada substantivo repetido, com o português ao lado, nas páginas novas e nas anteriores, e ler a lista antes de chamar o leitor; depois comparar cada linha da análise com o português. Também: proposta do leitor que cita gramática se confere no parágrafo citado e nos vizinhos; o § 469 do Steindorff falava só de perguntas, e o § 328 trazia a frase. Limite: a lista mostra a variação, não decide se o contexto a pede.

### L143: Na Pistis Sophia, conferir a imagem antes de traduzir, ler o apoio só depois, e desconfiar de três pontos: sujeito posto no fim, nota que diz nenhum dicionário, relativa no presente

Data: 24/12/2026. Pistis Sophia, capítulos 2 a 6 (73 frases). Deu certo: conferir cada capítulo na imagem de Schmidt antes de traduzir, com recortes de linha ampliados (linha.py), achou as cinco trocas de leitura antes de qualquer frase portuguesa; o leitor independente não achou troca errada nem palavra pulada. A leitura do apoio inglês depois do português não achou omissão, mas achou um sentido de contexto (ⲕⲱ, pôr, é também deixar, em 6:12). O leitor independente achou o que as minhas releituras deixaram passar, em três pontos que se repetem: (1) sujeito copta posto no fim com ⲛ̅ϭⲓ e seguido de relativa: em 6:11 a ordem portuguesa prendeu que é o vigésimo quarto mistério à vestimenta e não ao último mistério; (2) nota que afirmava os dicionários da pasta só têm, escrita sem abrir o dicionário boáirico, que tinha o nome (L139 de novo); (3) relativa no presente (ⲉⲧϥ̅ϣⲟⲟⲡ) levada ao passado pelo hábito da narração, quando duas frases adiante o copta marca o passado com ⲉⲛⲉϥ. Achou ainda uma leitura de gramática que os dois apoios não têm (ϩⲛ̅ⲟⲩ ... ⲛⲉ em 6:5: artigo do plural com o interrogativo, frase nominal fechada por ⲛⲉ). Uso: antes de chamar o leitor, procurar no lote todo ⲛ̅ϭⲓ seguido de relativa, toda frase de nota com nenhum, só ou não registra, e toda relativa sem marca de passado; quando a frase fecha com ⲡⲉ, ⲧⲉ ou ⲛⲉ, conferir se o que vem antes é de fato um nome ou um interrogativo. Limite: lote de narrativa simples; a leitura de 6:5 contraria os dois apoios e a divisão de Schmidt, e ficou no REVISAO-PENDENTE.md para a escolha de Walber. Referência: 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-002-006-leitor-independente.md e as fichas pistis-sophia-002-conferencia.md a pistis-sophia-006-conferencia.md, seção 4.

### L144: Palavra que o editor explica por outro dialeto se procura no dicionário pela forma desse dialeto, antes de aceitar a correção de outros editores

Data: 24/12/2026. Evangelho de Tomé, páginas 43 a 47. Em 46,10 o códice tem ϫⲱⲧⲉ, que não está no Azevedo como nome feminino. A primeira versão tomou isso por falta de verbete e traduziu a correção de Doresse e Guillaumont, poço [?]. O registro de cima do aparato de Layton dava a saída: em saídico ϭⲱⲧ, em boáirico ϫⲱⲧ. As duas formas estão nos dicionários da pasta (Azevedo p. 185 / PDF 231; Takla PDF 169) com o mesmo sentido, bebedouro, e a mesma página de Crum que Layton cita. Uso: Layton tem dois registros no pé da página; o de cima (i.e., Sah., Bohairic) diz que palavra é, e o de baixo traz as correções. Ler primeiro o de cima, procurar no dicionário a forma que ele dá, e só depois pesar o de baixo. Também: na comparação do texto digital com a imagem escaparam uma letra dobrada (43,11, ⲛⲛ por ⲛ) e um pronome no fim da palavra (47,10, ϥ por ⲥ), que não mudam o português; na leitura da imagem, conferir de propósito letras dobradas e a última letra de cada palavra. Limite: a explicação pelo dialeto é do editor; quando ele mesmo põe a cruz de passagem corrompida, como em 46,11, a dúvida continua.

### L145: Remissão a outra nota ou frase se confere por script, e a imagem se lê duas vezes por olhos diferentes

Data: 24/12/2026. Pistis Sophia, capítulos 7 a 11. As notas novas remetem muito aos capítulos já feitos (como em 2:18, PS2-N10). Escritas de memória, várias apontavam para a frase errada; uma ainda escapou da correção (PS7-N03). A nota de 11:1 descreveu ao contrário uma correção do copista, porque o aparato foi lido depressa: o que estava corrigido era o verbo, não o pronome. E a primeira conferência da imagem deixou passar um erro de cópia em 7:19 (ⲁⲓ̈ⲥⲓⲧⲥ̅ na fonte, ⲁⲓ̈ⲥⲓⲧⲉ no impresso). Uso: antes do leitor independente, tirar por script todas as remissões do lote e pôr ao lado o trecho a que apontam; quando uma nota conta uma correção do manuscrito, escrever primeiro a forma antes e a forma depois, e só então a frase; pedir ao leitor que refaça a leitura da imagem palavra por palavra. Também: quando uma construção se repete em outro lote (6:2 e 11:2), decidir as duas juntas. Limite: o script mostra se a remissão existe, não se ela diz o que a nota afirma; isso se lê. Referência: 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-007-011-leitor-independente.md e as fichas pistis-sophia-007-conferencia.md a pistis-sophia-011-conferencia.md, seção 4.

### L146: Em copta, todos concorda com o nome a que se liga; e página de dicionário se copia do verbete aberto, não do resumo

Data: 25/12/2026. Pistis Sophia, capítulos 12 a 16. Em 15:5, ϩⲛ̅ⲧⲉⲩϭⲟⲙ ⲧⲏⲣⲟⲩ saiu como toda a sua força; ⲧⲏⲣⲟⲩ é plural e se liga ao possessivo: a força de todos eles. Em 15:2, com ⲧⲏⲣⲥ̅, é todo o seu arranjo. A análise já tinha visto a diferença e ela não chegou ao português. Outro ponto: duas páginas do Azevedo saíram trocadas pela página vizinha ou pela de uma palavra parecida (ⲙ̅ⲙⲁⲧⲉ por ⲉⲙⲁⲧⲉ), porque foram copiadas de um resumo. Uso: antes do leitor, tirar por script todo nome com possessivo no singular seguido de ⲧⲏⲣⲟⲩ (nos capítulos 1 a 16 só há este caso); com sujeito ⲛ̅ϭⲓ no fim e outro verbo depois, pôr o sujeito antes do verbo em português, quando o segundo verbo for de outra pessoa (15:12); ao escrever uma página, olhar o alto da imagem do verbete. Limite: o script acha a construção, não decide o sentido. Referência: 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-012-016-leitor-independente.md, P1, P2, P7 e P8.

### L147: Frase conhecida dos evangelhos entra no português sem que se perceba; o verbete aberto decide, e a imagem se confere também por palavra inteira

Data: 25/12/2026. Evangelho de Tomé, páginas 48 a 51, em que muitos ditos têm paralelo em Mateus e Lucas. Em 48,32 a análise citava ⲉϣⲱ, porca, com a página do Azevedo, e mesmo assim o português saiu pérolas aos porcos, que é a frase de Mateus 7,6. Em 49,4 ocultar, usado nas outras oito linhas, virou esconder, a palavra das versões correntes de Mateus 13,33. O leitor independente achou os dois. Uso: em dito com paralelo canônico, comparar cada palavra portuguesa com a glosa da própria análise antes de fechar a linha, e desconfiar da frase que soa conhecida. Também: a comparação com a imagem procurava letra diferente e deixou passar uma palavra inteira que Layton não imprime (50,9, ⲁⲩⲱ); contar as palavras de cada linha nos dois textos, além de comparar as letras. Limite: quando o copta diz mesmo a frase conhecida, ela fica; a regra é não supor, e não mudar por mudar.

### L148: Seu, em português, cola no sujeito mais próximo; e a forma escrita separa o relativo do tempo segundo

Data: 25/12/2026. Pistis Sophia, capítulos 17 a 21. Em 21:7, aquele que achar o seu cálculo parecia falar do próprio cálculo; o copta tem o possessivo no plural (ⲡⲉⲩ-) e o verbo no singular: o cálculo deles. Em 18:6, se os invocar a raça dos homens podia ler-se com a raça invocada. Em 18:17 a análise da fonte digital chamava de relativo uma forma com ⲛ̅ⲧⲁ-, que neste texto é quase sempre tempo segundo; o relativo se escreve ⲉⲛⲧⲁ- (46 vezes nos capítulos 1 a 21). Uso: quando o possessivo copta é de outra pessoa ou número que o sujeito, escrever deles ou dele; com ⲛ̅ϭⲓ e pronome de objeto, pôr o sujeito antes do verbo em português, mesmo sem segundo verbo (alarga a L146); diante de ⲛ̅ⲧⲁ- com complemento na frente ou no fim, experimentar primeiro foi ... que. Limite: ⲛ̅ⲧⲁ- relativo existe (6:5 e 18:6, logo depois do antecedente). Referência: 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-017-021-leitor-independente.md, P1, P4 e P10.

### L149: Termo listado na página não está no glossário até o script conferir; e frase que acaba no fim da página perde o ponto

Data: 25/12/2026. Evangelho de Tomé, conferência final. Dezessete termos apareciam na lista de termos novos das páginas 33 a 50 e não tinham linha no GLOSSARIO.md; ninguém viu durante quatro lotes. Em 42,35 faltava o ponto final, porque a frase acaba na última linha de uma página e a seguinte foi feita separada. E um verbo que só ocorre duas vezes, em lotes diferentes (34,6 e 40,32), tinha duas traduções sem motivo registrado. Uso: ao fim de cada lote, conferir por script que cada termo novo tem linha no glossário; ler em sequência a última linha de uma unidade e a primeira da outra; na lista por lema (L142), comparar também com os lotes anteriores as palavras de poucas ocorrências. O modelo é conferir-forma.py. Limite: o script mostra que a linha existe, não que o sentido registrado está certo. Referência: 05-traducao/nag-hammadi/01-evangelho-de-tome/_trabalho/conferencia-final/RELATORIO.md.

### L150: Em copta a negação passa aos verbos seguintes; em português o não se repete quando o sujeito muda

Data: 25/12/2026. Pistis Sophia, capítulos 22 a 26. Em 26:6, ϫⲉⲛ̅ⲛⲉⲩ- (para que não) rege um verbo e três conjuntivos sem negação própria. A primeira versão dizia para que não fiquem sem força e afrouxem e a força deles acabe neles, que em português se lê ao contrário. Uso: depois de negação seguida de conjuntivos (ⲛ̅ⲥⲉ-, ⲛϥ̅-, ⲛ̅ⲧⲉ-), decidir até onde ela vai e repetir o não em cada verbo que ela alcança, com nota; do mesmo modo, o conjuntivo depois do aoristo continua o costume, e o costumam se repete quando a frase portuguesa recomeça (25:21). Limite: a repetição não leva colchetes, porque a negação está na forma copta; se o alcance for duvidoso, a nota diz. Referência: 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-022-026-leitor-independente.md, P1 e P8.

### L151: A resposta de Walber precisa chegar à nota que fazia a pergunta; e frase de balanço se confere na fonte

Data: 25/12/2026. Evangelho de Tomé, balanço. Duas notas da página 32 e duas linhas do glossário ainda tratavam como abertas escolhas que a F116 tinha fechado um dia antes. O registro da página 49 dizia que nenhuma diferença entre Dilley e Layton mudava o sentido, mas em 49,20 a forma de Dilley não tem verbete no Azevedo, e só a de Layton dá matar. No próprio rascunho do balanço, dois enunciados escritos de memória estavam errados: que os índices da edição da Brill estão no volume II (estão no fim do volume I) e que o Liddell-Scott-Jones supriu o Abbott-Smith em palavras que este tem. Uso: ao registrar uma decisão F, procurar nas notas, nas fichas e no glossário a pergunta que ela responde e reescrever o trecho; no fechamento, tirar por script cada número, nota citada e commit, e abrir a fonte de cada afirmação sobre um livro. O conferir-forma.py agora acusa nota com pergunta já respondida. Limite: o script procura só algumas frases feitas (Walber pode, para o ajuste, a decidir, para Walber). Referência: 05-traducao/nag-hammadi/01-evangelho-de-tome/balanco.md, seção 5.

### L152: O verbo copta diz ele ou ela; o português sem pronome pode dar o verbo ao nome errado

Data: 25/12/2026. Pistis Sophia, capítulos 27 a 31. Em quatro frases o copta marca o feminino ou o masculino no verbo, e o português sem pronome ligava a ação a outro: porque pensou em ir à luz parecia falar do Authades (30:8 e 30:9), porque existia primeiro parecia falar do mistério (29:5), e querendo ser senhor parecia falar dos arcontes (30:6). Uso: quando a frase tem dois nomes que podem ser o sujeito, escrever ela ou ele, sem colchetes, porque o pronome está na forma copta. No mesmo passo, reler as expressões portuguesas que têm outro sentido fixo: no lugar de se lê em vez de, e diminuí, depois de eu vos disse, se lê como ordem. Limite: se o copta tem só o plural, sem gênero, a dúvida fica na nota (27:8). Referência: 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-027-031-leitor-independente.md, P7 a P10 e P13.

### L153: Remissão escrita de memória aponta para a frase errada

Data: 25/12/2026. Pistis Sophia, capítulos 32 a 36. Nas análises, remissões do tipo como em 6:2, escritas de memória, estavam erradas em cerca de quinze lugares: a palavra não existia na frase citada, ou era outra palavra parecida. O script de remissões (L145) não as acusava, porque a frase existe. Uso: antes de escrever uma remissão, procurar a palavra copta por script nos textos dos capítulos anteriores e copiar o número da frase; ao fim do rascunho, listar cada remissão ao lado da palavra copta e conferir se ela está lá. O mesmo vale para contagens em nota (quantas vezes a palavra volta). Limite: a procura por letras acha também outra palavra que começa igual (ϩⲁϩ e ϩⲁϩⲧⲛ̅); a linha achada precisa ser lida. Referência: 05-traducao/codice-askew/01-pistis-sophia/_trabalho/pistis-sophia-032-036-leitor-independente.md, P4 e P5.
