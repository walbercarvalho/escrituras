# Decisões do projeto

Todas as decisões abaixo foram tomadas pelo Walber em 05/12/2026. Decisão nova entra aqui com data, depois de uma pergunta de múltipla escolha feita a ele.

F1. A tradução é para o português do Brasil, direto das línguas originais.

F2. Fidelidade: preservar a palavra quando possível e o sentido sempre.

F3. Nomes antigos de pessoas e lugares e alguns termos antigos ficam como foram registrados, com o sentido indicado. Exemplo: rabi (mestre).

F4. Walber escolhe os livros. A fila segue a idade do manuscrito, do mais antigo para o mais recente: Mar Morto, depois Vaticanus e Sinaiticus, Nag Hammadi, Askew e Bruce, e o Códice de Leningrado perto do fim. Ver a seção 4 do CATALOGO.md.

F5. Perguntas ao Walber: uma de cada vez, em múltipla escolha, com recomendação.

F6. O texto não usa o travessão longo (em dash, caractere U+2014).

F7. O dicionário de hebraico é o Klein do hebraico ("A Comprehensive Etymological Dictionary of the Hebrew Language"). O Klein do inglês, usado nos prompts antigos, sai do método.

F8. Arquivos a excluir: as três cópias idênticas e as redundantes que não acrescentam nada, ou seja, o Klein "_compressed", os "Walber Ed 2.1" e "Ed 3" e as sete capturas "Leningrad Codex - 01 a 07". Os demais "Walber Ed" e os prompts antigos vão para _arquivo-chatgpt. Nenhum outro arquivo é apagado.

F9. Estrutura de pastas: a completa, descrita na seção 6 do CATALOGO.md.

F10. Nome divino. O tetragrama aparece como YHWH, sem vogais acrescentadas, com nota na primeira ocorrência de cada livro. Elohim, El, Shaddai e os demais títulos ficam transliterados. Quando o manuscrito substitui o nome por quatro pontos ou o escreve em letras paleo-hebraicas, como acontece em Qumran, isso vai em nota.

F11. Termos preservados. Transliteração no corpo do texto. A escrita original e o sentido aparecem entre parênteses só na primeira ocorrência de cada capítulo; a entrada completa fica no glossário. Modelo:

    1 No princípio criou Elohim (אֱלֹהִים, "Deus") os shamayim (שָׁמַיִם, "céus") e a erets (אֶרֶץ, "terra").
    2 E a erets estava sem forma e vazia [...]

F12. Transliteração simples no texto, com letras comuns: shamayim, ruach, Mosheh, Yitschaq, Yerushalayim, mashiach. A transliteração acadêmica com diacríticos fica no glossário.

F13. Nomes de pessoas e lugares. Forma original no texto, com o nome tradicional entre parênteses só na primeira ocorrência de cada livro: Mosheh (Moisés), Yerushalayim (Jerusalém). Em fonte grega vale a forma grega, também em transliteração simples: Iesous (Jesus), Petros (Pedro).

F14. Livros cujo original está na pasta só como imagem (grego do Vaticanus e do Sinaiticus, copta de Nag Hammadi, Askew e Bruce) e rolos bíblicos do Mar Morto que não estão na pasta. O Codex busca uma edição ou transcrição digital identificada e de uso livre, salva em 01-fontes com a origem e a licença anotadas, e confere trechos contra as imagens da pasta. Antes de baixar, mostra ao Walber qual edição achou.

F15. Livros sem original na pasta (1 Enoque e Jubileus em ge'ez, 2 Enoque, 3 Enoque, Sefer haYashar, Talmud). O Codex procura edição digital livre do original e traduz dela. Se não achar, o livro fica na fila de espera. Não há tradução a partir do inglês.

F16. Disposição do capítulo. Para cada versículo, a linha na língua original e, logo abaixo, a tradução. Notas no fim do capítulo. Modelo:

    **1**  בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ
    No princípio criou Elohim os shamayim e a erets.

F17. Etimologia. O sentido da palavra no contexto decide a tradução. A etimologia vai em nota quando o dicionário a sustenta e ela ajuda o leitor, com a página do dicionário.

F18. Numeração de capítulos, versículos, colunas e linhas: a do texto-base. Onde a Bíblia em português numera diferente, a numeração tradicional vai em nota. Esta foi definida pelo Claude como padrão, sem pergunta; Walber pode trocar.

F19. Execução da Etapa 0 autorizada por Walber em 05/12/2026, resposta A: executar as exclusões da F8, os movimentos da seção 6 do CATALOGO.md, a extração do UXLC e a criação do histórico git, conforme o plano apresentado. Nenhum outro arquivo será apagado.

F20. Primeiro texto escolhido por Walber em 05/12/2026, resposta A: Regra da Comunidade, testemunho 1QS. A tradução seguirá esse testemunho; o primeiro resultado será a coluna I, apresentada para ajuste de estilo antes de continuar.

Solicitação de apresentação, 05/12/2026: Walber pediu considerar uma versão em HTML para conferir e ler. Proposta em definição: HTML local complementar ao Markdown, com original acima da tradução conforme F16. Ainda não registrado como formato aprovado.


F21. Documentação e aprendizado contínuo, instrução direta de Walber em 05/12/2026: documentar o trabalho realizado e, ao fim da tradução de cada material, registrar as lições aprendidas para uso nas traduções futuras. DIARIO.md registra o trabalho; LICOES.md reúne as lições e orienta o balanço final em balanco.md na pasta de cada material. As decisões continuam em DECISOES.md, os termos em GLOSSARIO.md e o estado em PROGRESSO.md.

F22. Ponytail, solicitação de Walber em 05/12/2026: instalar no projeto se necessário. A habilidade já está instalada e disponível neste ambiente, em C:/Users/walbe/.codex/skills/ponytail/SKILL.md; foi lida e aplicada à organização técnica. Não foi necessária instalação adicional. Sua aplicação preserva as exigências de fidelidade, consulta e revisão do projeto.

F23. Acompanhamento, pedido direto de Walber em 05/12/2026: mostrar o andamento das tarefas aqui no chat, para que ele não precise perguntar. Usar quadros curtos com etapas concluídas, em andamento e pendentes, além de contagens verificáveis quando existirem. Atualizar durante a execução, ao concluir uma etapa ou encontrar um impedimento. Não inventar percentuais ou prazos; informar quando não houver base para estimar. A ferramenta disponível permite um resumo de execução, sem controle de uma barra percentual fixa.

F24. Continuação autorizada por Walber em 05/12/2026: se o trabalho estiver parado, seguir em frente. Executar a primeira coluna de 1QS até o rascunho conferido, mantendo a parada já prevista após a primeira unidade para avaliação de estilo. A escolha de organização do HTML não impede a tradução.

F25. Referências adicionais, instrução de Walber em 05/12/2026: se for necessário algum livro ou dicionário, pedir a ele que baixe. Ao pedir, informar título e edição identificados e a necessidade da consulta. O texto-base desta coluna e o Klein hebraico já estavam disponíveis.

F26. Avaliação da primeira unidade, resposta A de Walber em 05/12/2026: manter o estilo apresentado em 1QS I e continuar. A aprovação se refere ao estilo; as cinco dúvidas filológicas de I continuam registradas como abertas. Para executar a continuação, o agente adotou um lote de duas unidades, colunas II e III, dentro do limite de até cinco. Isso não é uma nova escolha de livro atribuída a Walber.


F27. Referência adicional, resposta A de Walber em 05/12/2026: ele vai baixar The Dictionary of Classical Hebrew, organizado por David J. A. Clines, edição integral DCH, volumes II (Beth-Waw) e VI (Samekh-Pe), identificados no pedido anterior. A resposta confirma a intenção de obtenção; não comprova que os arquivos já foram recebidos ou consultados.

F28. Dúvidas e revisão posterior, instrução direta de Walber em 05/12/2026: o Klein é uma referência sujeita a erros e limites, como os demais dicionários. Uma consulta, sozinha, não estabelece a correção de uma tradução. Manter as dúvidas assinaladas com [?] e explicadas nas notas, preservando a leitura original, a tradução provisória, alternativas e referências efetivamente consultadas. Reunir as pendências em REVISAO-PENDENTE.md para Walber revisar depois em outro projeto de tradução e revisão. As dúvidas de interpretação ficam reservadas para essa etapa e não exigem resolução definitiva agora. O sistema de validação será discutido e criado futuramente; nesta etapa, apenas registrar as pendências. Isso mantém as exigências de fonte original legível, análise, consulta e conferência; nenhum outro dicionário passa a ser tratado como autoridade infalível.

Atualização factual de F27, 05/12/2026: Walber informou que colocou os livros em 03-dicionarios. A inspeção confirmou DCH II e IV; o VI ainda não foi localizado. Outros quatro arquivos foram recebidos, conforme CATALOGO.md. Não houve nova regra editorial nem resolução das dúvidas da F28.

Atualização complementar de F27, 05/12/2026: Walber informou novo arquivo na pasta. Confirmado o DCH VI (Samekh-Pe, exemplar de 2011); o pedido dos volumes II e VI está atendido. Também recebido um PDF de Gesenius, identificado nas páginas iniciais. A F28 continua valendo; a identificação não resolve as dúvidas de tradução.

F29. Uso imediato das fontes recebidas, instrução direta de Walber em 05/12/2026: "use agora as fontes que me pediu". Aplicar os volumes II e VI do DCH às questões que motivaram o pedido, documentando consultas e resultados. A instrução não revoga a F28 nem significa aprovação filológica das propostas produzidas.

F30. Continuação autorizada por Walber em 05/12/2026: "siga em frente", reiterado por "continue" durante a execução. Continuar a Regra da Comunidade no testemunho 1QS, com o estilo da F26 e as dúvidas da F28. O agente executou um lote de duas unidades, IV e V, dentro do limite de até cinco; isso não é nova escolha de livro nem aprovação das interpretações pendentes.

Atualização de execução da F30, 05/12/2026: Walber reiterou "siga". Executado outro lote de duas unidades do mesmo testemunho, VI e VII, iniciado em 05/12 e concluído em 06/12/2026, mantendo F26 e F28. A continuação não aprova as interpretações nem decide a organização do HTML.

Continuidade da F30 em 06/12/2026: Walber disse "pode seguir". Prosseguir no mesmo material e testemunho; o agente adotou o lote VIII-IX, dentro do limite de cinco unidades. A autorização não altera F26, F28 ou o formato de apresentação pendente.

Solicitação reiterada em 06/12/2026: Walber perguntou onde está a versão em HTML para ler. O pedido de acesso imediato foi atendido com uma cópia local complementar, 1qs-leitura.html, preservando F16: original acima do português, numeração, notas e dúvidas. O arquivo reúne as colunas I-IX e abre sem conexão; o Markdown continua como entrega por unidade. Essa organização é implementação do pedido, não uma nova escolha editorial atribuída a Walber. A aprovação filológica continua pendente.

Continuidade da F30 em 06/12/2026: Walber disse "siga em frente" depois da entrega de VIII-IX e do HTML. Prosseguir nas colunas X-XI de 1QS, atualizar a cópia de leitura e documentar o balanço do material. A autorização mantém F26 e F28 e não escolhe o próximo livro.

F31. Próximo material escolhido por Walber em 06/12/2026: "mar morto D", opção D de FILA.md, Gênesis Apócrifo, testemunho 1QapGen. A tradução seguirá apenas esse testemunho, no original aramaico local da Study Edition.

F32. Continuidade do novo material, instrução direta de Walber em 06/12/2026: "siga em frente até terminar este livro". Executar Gênesis Apócrifo, 1QapGen, até o término do texto disponível, com documentação, HTML e balanço, sem pedir nova autorização de continuidade a cada lote. Esta instrução dispensa a parada para ajuste de estilo após a primeira unidade deste material; mantém o método linguístico, a necessidade do dicionário aramaico e a revisão futura da F28. Não autoriza completar lacunas nem misturar testemunhos.

Atualização factual de F31-F32, 06/12/2026: Walber informou que colocou ambos os volumes do Jastrow em dicionários. Confirmados os PDFs de 1903, volumes I e II, nas folhas de rosto. A referência necessária foi recebida; prosseguir no Gênesis Apócrifo conforme a autorização já registrada. O recebimento não valida verbetes ou propostas de tradução.

F33. Jubileus escolhido por Walber em 07/12/2026: deseja uma versão em português o mais fiel possível, combinando o exame das versões mais antigas e das novas, e pediu conferir os arquivos da pasta para começar. A comparação entre testemunhos fica autorizada especificamente neste livro, em exceção à regra geral de seguir um único testemunho. Qualquer combinação editorial deverá ser identificada, com as fontes e os motivos das escolhas; não se atribuirá o texto composto a um manuscrito só. O pedido não fixa ainda qual edição será a base contínua, não autoriza baixar uma nova fonte sem a apresentação prevista em F14 e não aprova interpretações futuras. Preparação e propostas em 05-traducao/jubileus/01-edicao-comparada/preparacao.md. Mantidas as regras de tradução direta das línguas antigas, consulta, dúvidas e documentação; o ge'ez é uma versão antiga do livro originalmente hebraico, não um original hebraico completo.

F34. Referências de Jubileus, resposta A de Walber em 07/12/2026: escolheu acrescentar o texto crítico etíope de VanderKam, CSCO 510 / Scriptores Aethiopici 87, e o Comparative Dictionary of Ge'ez de Wolf Leslau, conforme a recomendação apresentada. Informou que os arquivos já estão na pasta. A confirmação bibliográfica e a legibilidade serão verificadas antes de alegar recebimento dos volumes corretos ou iniciar a tradução; a resposta não aprova futuras interpretações.

F35. Transcrição digital de Jubileus, resposta A de Walber em 07/12/2026: autorizou obter a transcrição de Ran HaCohen hospedada na Universidade de Tel Aviv, identificada em https://www.tau.ac.il/~hacohen/Jubil/InformationVdK.html, que segue VanderKam (1989), e conferi-la com o PDF CSCO 510 recebido. A autorização atende à apresentação prévia da F14 e permite salvar essa nova fonte identificada; não permite alterar os PDFs existentes, dispensar a conferência ou atribuir à transcrição o aparato que ela omite. Iniciar pelo capítulo 1, mantendo a parada para ajuste de estilo desse livro.

Atualização factual de F34-F35, 07/12/2026: recebidos e confirmados por imagem os volumes corretos, VanderKam CSCO510 de 1989 (318 páginas PDF) e Leslau de 1987 (867 páginas PDF). Obtido e salvo, após o sim específico da F35, o capítulo 1 da transcrição de Ran HaCohen/TAU, com origem registrada. Preparado o primeiro capítulo como rascunho para avaliação, em ge'ez acima do português, com notas e HTML. A resposta A não foi tratada como aprovação filológica, dos nomes ou do estilo deste primeiro capítulo; aguardar a avaliação prevista para o primeiro capítulo de cada livro.

F36. Estilo de Jubileus, resposta A de Walber em 07/12/2026: manter o estilo e o formato apresentados no primeiro capítulo e continuar. A aprovação é de apresentação; as dez dúvidas filológicas, as propostas onomásticas e a aprovação integral do texto não foram resolvidas por essa resposta. Prosseguir em lotes de até cinco capítulos conforme AGENTS.md; o agente adotou o lote 2-6. Mantidas F28, a documentação contínua, a comparação identificada e a tradução direta das línguas antigas. A transcrição de Ran HaCohen continua autorizada pela F35 para o livro escolhido.

F37. Revisão de Jubileus 1-4, resposta de Walber em 08/12/2026: "sim, corrigir, e documentar para que não cometamos estes e outros erros". Contexto: a pedido dele, o agente analisou a tradução e as transliterações dos capítulos 1 a 4 e perguntou se aplicava as correções com registro no diário. A resposta autoriza: repor no texto ge’ez de trabalho as formas do impresso CSCO510 onde a retificação de 07/12 estava errada; corrigir as falhas da transcrição recebida que tinham passado; corrigir o português afetado; escrever os nomes por uma regra única de leitura das letras, descrita no GLOSSARIO.md; e documentar os erros e as lições, L042 a L051 de LICOES.md. A resposta não aprova interpretações, não resolve as dúvidas [?] restantes e não aprova os nomes, que continuam propostas. A relação mostrada antes do sim tinha cinco retificações erradas; a releitura inteira do capítulo 4, feita depois, achou mais quatro e outras falhas da transcrição, corrigidas pelo mesmo critério e relatadas a Walber. O texto de uma regra nova para o AGENTS.md sobre correção de transcrição foi mostrado a Walber, que respondeu no mesmo dia: "Sim, acrescentar". A seção Correção de transcrição recebida entrou no AGENTS.md com o texto exato mostrado e vale como regra geral do projeto. Depois, perguntado se relia inteiros os capítulos 1 a 3 contra o impresso, Walber respondeu no mesmo dia: "Sim, reler 1 a 3". As falhas achadas foram corrigidas por essa regra e relatadas a ele. Em seguida, perguntado se conferia os capítulos 5 e 6 recebidos contra o impresso antes de traduzir, respondeu: "Sim, conferir 5 e 6". A resposta trata da conferência e da correção da transcrição; a tradução de 5 e 6 segue a F36, no lote 2-6. Mantidas F28, F35 e F36.

F38. Lote 7-11 de Jubileus, resposta de Walber em 08/12/2026: "Sim, 7 a 11". Contexto: depois do relato do lote 2-6, o agente perguntou se seguia com os capítulos 7 a 11. A resposta autoriza o lote 7-11 pelo método do AGENTS.md: obter os capítulos da transcrição de Ran HaCohen, autorizada pela F35 e pela F36, conferi-los inteiros contra o impresso CSCO510 antes de traduzir, pela seção Correção de transcrição recebida, e traduzir. Não aprova interpretações, nomes nem as dúvidas [?] abertas. Mantidas F28, F35, F36 e F37.

F39. Lote 12-16 de Jubileus, resposta de Walber em 08/12/2026: "Sim, 12 a 16". Contexto: depois do relato do lote 7-11, o agente perguntou qual seria o próximo lote, com os capítulos 12 a 16 como primeira opção. A resposta autoriza o lote 12-16 pelo mesmo método da F38: obter os capítulos da transcrição de Ran HaCohen, autorizada pela F35 e pela F36, conferi-los inteiros contra o impresso CSCO510 antes de traduzir, pela seção Correção de transcrição recebida, e traduzir. Não aprova interpretações, nomes nem as dúvidas [?] abertas. Mantidas F28, F35, F36, F37 e F38.

F40. Lote 17-21 de Jubileus, resposta de Walber em 08/12/2026: "Sim, 17 a 21". Contexto: depois do relato do lote 12-16, o agente perguntou qual seria o próximo lote, com os capítulos 17 a 21 como primeira opção. A resposta autoriza o lote 17-21 pelo mesmo método da F38 e da F39: obter os capítulos da transcrição de Ran HaCohen, autorizada pela F35 e pela F36, conferi-los inteiros contra o impresso CSCO510 antes de traduzir, pela seção Correção de transcrição recebida, e traduzir. Não aprova interpretações, nomes nem as dúvidas [?] abertas. Mantidas F28, F35, F36, F37, F38 e F39.

F41. Lote 22-26 de Jubileus, resposta de Walber em 08/12/2026: "Sim, 22 a 26". Contexto: depois do relato do lote 17-21, o agente perguntou se seguia para o próximo lote, capítulos 22 a 26. A resposta autoriza o lote 22-26 pelo mesmo método da F38, da F39 e da F40: obter os capítulos da transcrição de Ran HaCohen, autorizada pela F35 e pela F36, conferi-los inteiros contra o impresso CSCO510 antes de traduzir, pela seção Correção de transcrição recebida, e traduzir. Não aprova interpretações, nomes nem as dúvidas [?] abertas. Mantidas F28, F35, F36, F37, F38, F39 e F40.

F42. Lote 27-31 de Jubileus, resposta de Walber em 08/12/2026: "Sim, 27 a 31". Contexto: depois do relato do lote 22-26, o agente perguntou se seguia com o próximo lote, capítulos 27 a 31. A resposta autoriza o lote 27-31 pelo mesmo método da F38 a F41: obter os capítulos da transcrição de Ran HaCohen, autorizada pela F35 e pela F36, conferi-los inteiros contra o impresso CSCO510 antes de traduzir, pela seção Correção de transcrição recebida, e traduzir. Não aprova interpretações, nomes nem as dúvidas [?] abertas. Mantidas F28, F35, F36, F37, F38, F39, F40 e F41.

F43. Lote 32-36 de Jubileus, resposta de Walber em 08/12/2026: "sim, 32 a 36. quantos ainda faltam?". Contexto: depois do relato do lote 27-31, o agente perguntou se seguia com o próximo lote, capítulos 32 a 36. A resposta autoriza o lote 32-36 pelo mesmo método da F38 a F42: obter os capítulos da transcrição de Ran HaCohen, autorizada pela F35 e pela F36, conferi-los inteiros contra o impresso CSCO510 antes de traduzir, pela seção Correção de transcrição recebida, e traduzir. A pergunta foi respondida no chat: depois deste lote faltam os capítulos 37 a 50. Não aprova interpretações, nomes nem as dúvidas [?] abertas. Mantidas F28, F35, F36, F37, F38, F39, F40, F41 e F42.

F44. Versão de leitura fluida de Jubileus, pedido de Walber em 08/12/2026: "faça uma nova versao HTML para facil leitura, somente com os textos em portugues e com os versiculos mais proximos para uma leitura fluida. no texto em portugues, para termos com a tradução/transliteracao, coloque o termo em portugues no texto e em parenteses na lingua original (inverta os textos)". Pergunta 1, alcance; resposta: "Todos com forma corrente". Nomes de pessoas, lugares e títulos com forma portuguesa conhecida passam para essa forma no texto da versão de leitura, com o original entre parênteses (Jacó (Yaaqob), Deus (Egziabher)); os que não têm forma corrente ficam transliterados. Vale só para a versão de leitura; os capítulos de estudo e o glossário não mudam.
Pergunta 2, frequência; resposta: "Primeira de cada capítulo". O original entre parênteses aparece na primeira ocorrência de cada capítulo; depois, só a forma portuguesa.
Pergunta 3, forma do original; resposta: "As duas". Entre parênteses vão a forma transliterada do texto e a escrita ge’ez, como em Jacó (Yaaqob, ያዕቆብ).
Pergunta 4, marcas; resposta: "Discretos". Na versão de leitura, a palavra acrescentada aparece sem colchetes, em cinza claro, e a dúvida [?] vira um ponto de interrogação pequeno sobrescrito.
Pergunta 5, Egziabher e Amlak; resposta: "Egziabher = Senhor". Na versão de leitura, Egziabher vira Senhor, Amlak vira Deus e Egzio (vocativo) vira Senhor, como em "diante do Senhor, seu Deus". O glossário continua registrando Deus como sentido de Egziabher; a escolha vale só para a versão de leitura.
Ajustes pedidos depois, em 08/12/2026: "coloque opções de Dark/Light/System e de tamanhos de texto diferentes" e "coloque cada versiculo em uma nova linha". A página ganhou um botão Aa com tema (Sistema, Claro, Escuro) e quatro tamanhos de texto, guardados no navegador, e passou a mostrar um versículo por linha, com pouco espaço entre eles.
Ajuste pedido depois, em 08/12/2026: "faça o layout e sistema de leitura parecidos com o do kindle, e se puder fazer melhor, faça". A página virou um leitor de livro eletrônico: capa; páginas que viram por toque nas margens, deslize, setas, espaço ou roda do mouse; toque no centro abre a barra com sumário, busca, aparência e marcador, e o controle de posição com "Voltar" ao ponto anterior a um salto; rodapé com tempo restante no capítulo ou no livro (aprende o ritmo do leitor), página ou posição, e porcentagem lida. Aparência: temas branco, sépia, verde, preto e automático; três fontes; onze tamanhos; espaçamento, margens, alinhamento; modo páginas ou rolagem; uma ou duas páginas em tela larga; mostrar ou esconder números de versículo, forma original entre parênteses e marcas de tradução. Busca sem acento; marcadores e destaques salvos no navegador; seleção de texto com Destacar, Copiar com referência, Buscar e Ver no estudo. A posição de leitura fica guardada e se mantém quando a aparência muda.

F45. Leitor para todos os livros, pedido de Walber em 08/12/2026: "vamos usar este leitor para todos os outros livros, incuindo os livros que vamos traduzir como o Livro de Enoch e o Nag Hammadi". O leitor da F44 passa a valer para todos os livros traduzidos e para os que vierem.
Pergunta 1, organização; resposta: "Um por livro + estante". Cada livro tem o seu arquivo de leitura, e uma página de estante mostra as capas de todos os livros e leva a cada um.
Pergunta 2, nomes; resposta: "Mesma regra da F44". Em todos os livros, o leitor mostra a forma portuguesa no texto e o original entre parênteses só na primeira vez de cada capítulo ou coluna. Cada livro tem a sua tabela de nomes; a versão de estudo não muda.
Pergunta 3, rolos do Mar Morto; resposta: "Texto corrido". No leitor, as linhas do rolo se juntam em parágrafos, com o número da linha pequeno no ponto onde cada uma começa; os espaços em branco do rolo (vacat) e a troca de coluna abrem parágrafo.
Pergunta 4, nomes de Deus em hebraico e aramaico; resposta: "Sentido; YHWH = SENHOR". No leitor, El e Elohim passam a Deus, Elyon a Altíssimo e Mareh a Senhor; YHWH aparece como SENHOR em versalete. O original vai entre parênteses na primeira vez de cada capítulo ou coluna. Copta e grego serão decididos quando os primeiros textos dessas línguas forem traduzidos.
Pergunta 5, método; resposta: "Sim, acrescente". O passo 7 do método no AGENTS.md passou a pedir, ao fim de cada lote, a atualização da tabela de nomes do livro, a geração do leitor e da estante, e o commit do leitor junto com o lote.
Pergunta 6, escopo do plano; resposta: "Os 3 livros + estante". Agora entram no leitor Jubileus, a Regra da Comunidade (1QS) e o Gênesis Apócrifo, mais a estante. Enoque e Nag Hammadi entram pelo método, lote a lote, quando forem traduzidos. Pronto quando os três livros abrirem no leitor com os nomes da F45, a estante levar a cada um e o teste em celular e computador passar.
Pergunta 7, termos preservados nos rolos; resposta: "Inverter os de sentido único". No leitor, o termo com um sentido só passa ao português, com o termo e o original entre parênteses na primeira vez, como em céus (shamayim, שמים). Os de sentido duplo ou incerto (ruach, tsiruq) ficam transliterados, com o original e o sentido entre parênteses na primeira vez.

F46. Lote 37-41 de Jubileus, resposta de Walber em 08/12/2026: "Sim, 37 a 41". Contexto: depois do relato do lote 32-36, o agente perguntou se seguia com o próximo lote, capítulos 37 a 41. A resposta autoriza o lote 37-41 pelo mesmo método da F38 a F43: obter os capítulos da transcrição de Ran HaCohen, autorizada pela F35 e pela F36, conferi-los inteiros contra o impresso CSCO510 antes de traduzir, pela seção Correção de transcrição recebida, e traduzir. Não aprova interpretações, nomes, o critério para Tosaka nem as dúvidas [?] abertas. Mantidas F28, F35, F36, F37 e F38 a F43.

F47. Lote 42-46 de Jubileus, resposta de Walber em 09/12/2026: "Sim, 42 a 46". Contexto: depois do relato do lote 37-41, o agente perguntou se seguia com o próximo lote, capítulos 42 a 46. A resposta autoriza o lote 42-46 pelo mesmo método da F38 a F46: obter os capítulos da transcrição de Ran HaCohen, autorizada pela F35 e pela F36, conferi-los inteiros contra o impresso CSCO510 antes de traduzir, pela seção Correção de transcrição recebida, e traduzir. Não aprova interpretações, nomes, o critério para Tosaka nem as dúvidas [?] abertas. Mantidas F28, F35, F36, F37 e F38 a F46.

F48. Lote 47-50 de Jubileus, resposta de Walber em 09/12/2026: "Sim, 47 a 50". Contexto: depois do relato do lote 42-46, o agente perguntou se seguia com o último lote, capítulos 47 a 50. A resposta autoriza o lote 47-50 pelo mesmo método da F38 a F47: obter os capítulos da transcrição de Ran HaCohen, autorizada pela F35 e pela F36, conferi-los inteiros contra o impresso CSCO510 antes de traduzir, pela seção Correção de transcrição recebida, e traduzir. Com o fim do livro, vale também a seção de documentação: balanço do livro, sem aprovação de Walber. Não aprova interpretações, nomes, o critério para Tosaka nem as dúvidas [?] abertas. Mantidas F28, F35, F36, F37 e F38 a F47.
