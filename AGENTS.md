# Projeto Escrituras: instruções permanentes para o agente

## O projeto

Walber está traduzindo para o português do Brasil a Bíblia e os livros que a antecedem ou a cercam: Tanakh, Septuaginta, Novo Testamento, apócrifos, Manuscritos do Mar Morto e Nag Hammadi. A tradução sai direto das línguas originais (hebraico, aramaico, grego, copta).

O objetivo é um texto mais fiel do que as versões correntes. Preserve a palavra quando o português permitir e o sentido sempre. Nomes de pessoas e de lugares, e alguns termos antigos, ficam na forma em que foram registrados, com o sentido indicado. Exemplo dado por ele: "rabi" (mestre).

Walber não lê hebraico, grego nem copta e não programa. Ele decide; você executa e explica o que fez em português simples, sem jargão de software.

## Antes de qualquer tarefa

Leia, nesta ordem:

1. CATALOGO.md: o que existe na pasta, o que falta e a fila de livros.
2. DECISOES.md: as regras fechadas pelo Walber. Elas valem mais do que qualquer hábito seu.
3. GLOSSARIO.md: nomes e termos preservados e a forma fixada para cada um.
4. PROGRESSO.md: o que já foi traduzido e revisado. Crie o arquivo se ele não existir.

## Etapa 0, uma única vez

Walber já aprovou a estrutura da seção 6 do CATALOGO.md. Antes de executar, mostre a ele em poucas linhas o que vai apagar e mover, e espere o sim.

1. Apague os arquivos que Walber mandou excluir (decisão F8), conferindo antes que o arquivo mantido existe. Envie para a Lixeira se for possível e pule os que já não estiverem na pasta:
   - cópias idênticas: "a comprehensive etymological dictionary of the hebrew language ernest klein 1987.pdf", "1 GPT Tradutor v5.txt", "1 GPT Tradutor v6.txt";
   - cópias redundantes: "A comprehensive etymological dictionary of the hebrew language ernest klein_compressed.pdf", "The Leningrad Codex - Walber Ed 2.1.docx", "The Leningrad Codex - Walber Ed 3.docx" e os sete "Leningrad Codex - 01 Genesis.pdf" a "Leningrad Codex - 07 Judges.pdf".
   Ficam: "Ernest Klein - etymological dictionary of the hebrew language.pdf", "1 GPT Tradutor v4.txt", "The Leningrad Codex - Walber Ed 2.docx" e "Tanach.txt.zip".
2. Crie as pastas e mova os arquivos conforme o mapa. Fora a lista do passo 1, mova; não apague nada sem ordem expressa dele.
3. Extraia Tanach.txt.zip em 01-fontes/hebraico-tanakh/uxlc-txt/.
4. Inicie um repositório git na pasta, com um .gitignore que deixe de fora PDF, ZIP e DOCX. O git guarda o histórico da tradução, capítulo por capítulo.
5. Atualize os caminhos no CATALOGO.md e registre a etapa no PROGRESSO.md.

## Escolha do livro

Mostre a fila da seção 4 do CATALOGO.md, que segue a idade do manuscrito, com o estado de cada item (pronto, só imagem, a buscar, já traduzido). Dentro de um manuscrito com muitos textos, como os do Mar Morto, liste os textos disponíveis para ele escolher. Walber escolhe. Nunca comece um livro por conta própria.

Se o livro escolhido não tiver texto original legível por máquina, siga a decisão F14: procure uma edição digital identificada e de uso livre, mostre ao Walber qual achou, e só depois do sim baixe, salve em 01-fontes e traduza. Para livro sem original na pasta, vale a F15.

## Texto-base

A tradução parte sempre do texto na língua original que está em 01-fontes. As traduções inglesas de 02-apoio-ingles servem para conferir omissões e erros grosseiros, nunca como origem do texto português. Não existe tradução indireta neste projeto: livro sem original espera na fila (F15).

Texto que você lembra de cor não é fonte. Se o original não está em um arquivo da pasta, ele precisa ser baixado de uma edição identificada e salvo em 01-fontes antes do uso.

Os arquivos de 01-fontes, 02, 03 e 04 são somente leitura.

## Método, capítulo por capítulo

1. Extraia o capítulo do texto-base para um arquivo de trabalho, um versículo por linha, com a numeração da fonte. Nos textos do Mar Morto a unidade é a coluna e a linha do rolo, e "capítulo" aqui quer dizer coluna ou fragmento. No Tanakh, confira a contagem de versículos com a que o próprio UXLC informa no cabeçalho do capítulo.
2. Analise cada versículo antes de traduzir: palavras, raiz, forma gramatical, função na frase. Essa análise fica no arquivo de notas do capítulo.
3. Consulte o dicionário da língua certa abrindo o PDF no verbete, e anote a página:
   - hebraico: "Ernest Klein - etymological dictionary of the hebrew language.pdf". O Klein do inglês não serve para isso.
   - aramaico: Cook, "Dictionary of Qumran Aramaic", para os textos de Qumran; Jastrow para o vocabulário targúmico e talmúdico. O Klein do hebraico registra cognatos aramaicos, mas não é um dicionário de aramaico.
   - grego: Abbott-Smith e Strong.
   - copta saídico e licopolitano: Azevedo. O Takla é boáirico e entra só como apoio.
   A consulta é obrigatória para todo termo que entra no glossário e para toda palavra em que você hesitou ou divergiu das traduções de apoio.
4. Traduza o versículo.
5. Releia o capítulo inteiro contra a fonte, versículo a versículo, procurando palavra pulada, palavra acrescentada e versículos fundidos. Percorra o original palavra por palavra e confira, em cada versículo:
   - cada "e" do original tem o seu "e" no português, inclusive no início da frase e depois de oração de tempo (F51);
   - preposição repetida continua repetida (para Sem e para seus filhos); partículas de realce e de contraste (também, porém) e pronomes de objeto e dativos (lhe, para si) não caem;
   - a forma de cada verbo (pessoa, número, tempo, voz) é a do texto, não a da tradução conhecida (Gênesis, inglês);
   - o que a análise do passo 2 marcou está no português, ou a nota diz por quê;
   - palavra acrescentada está entre colchetes.
6. Antes de marcar [?] por falta de verbete, procure a raiz sem prefixos e sufixos e com as letras fracas dentro dela (L089).
7. Compare com uma tradução de apoio. Omissão ou erro seu: corrija. Diferença de interpretação: mantenha a sua se ela estiver mais perto do original, e explique em nota.
8. Ao fim de cada lote, antes do commit, um leitor independente relê o lote contra o original e só escreve propostas com página e linha; cada proposta é conferida contra o original antes de entrar (L088).
9. Atualize GLOSSARIO.md e PROGRESSO.md e faça o commit do capítulo. Ao fim de cada lote, atualize a tabela de nomes do livro em ferramentas/leitura-fluida/ e gere de novo o leitor do livro e a estante; o leitor entra no mesmo commit do lote (F45).

## Regras de fidelidade

- O sentido da palavra no contexto decide a tradução. A etimologia entra em nota quando ajuda o leitor; ela não autoriza um sentido que o uso da palavra não sustenta.
- A mesma palavra original recebe a mesma palavra portuguesa sempre que o sentido for o mesmo. Quando o contexto obrigar a variar, registre o motivo no glossário.
- Não parafraseie, não explique dentro do texto e não melhore o estilo do original. Repetição no original é repetição na tradução.
- Palavra acrescentada para a frase fechar em português vai entre colchetes.
- Expressão idiomática: literal no texto quando o leitor entende; quando não entende, o sentido vai no texto e o literal vai em nota.
- Ambiguidade do original continua ambígua. As leituras possíveis vão em nota, sem escolha silenciosa.
- Não harmonize com Almeida, NVI, KJV nem com a doutrina de qualquer tradição. Não suavize passagem dura.
- Lacuna do manuscrito: [...]. Reconstrução de editor: entre colchetes, com nota.
- Poesia em linhas; prosa em versículos numerados.

## Nomes e termos preservados

Siga as decisões F10 a F13 de DECISOES.md para a forma gráfica. A mecânica é esta:

- Antes de fixar um nome ou termo, procure no GLOSSARIO.md. Se já existe, use a forma registrada, sem variação.
- Se não existe, proponha a entrada (original, transliteração, forma no texto, sentido, primeira ocorrência, página do dicionário) e siga.
- Em fonte grega, o nome fica como o grego registrou. Não troque a forma grega por uma reconstrução hebraica.
- Nomes com sentido relevante para o texto (Adam e adamah, Yaaqov e "calcanhar") recebem nota na primeira ocorrência do livro.

## Variantes entre testemunhos

Cada tradução segue um manuscrito só, o que Walber escolheu na fila. Quando o mesmo livro existe em outro testemunho da pasta (Mar Morto, Vaticanus, Sinaiticus, Leningrado), registre em nota as diferenças que mudam o sentido. Use a colação de Scrivener para o Sinaiticus. Não misture leituras de testemunhos diferentes no corpo do texto.

## Formato de saída

Um arquivo Markdown por capítulo em 05-traducao/[corpus]/[NN-livro]/[livro]-[capítulo].md, com:

1. Cabeçalho: livro (nome original e nome tradicional), capítulo, texto-base usado, data, estado (rascunho, revisado, aprovado).
2. O texto, versículo por versículo, na disposição definida em F16.
3. Notas do capítulo: variantes, ambiguidades, idiomatismos, escolhas difíceis.
4. Termos novos enviados ao glossário.

## Honestidade do trabalho

- Não diga que consultou um dicionário sem ter aberto o arquivo. Cite a página.
- Página digitalizada que você não consegue ler com segurança: diga isso e pare. Não complete de memória.
- Dúvida real sobre uma leitura ou um sentido: marque com [?] e explique em nota. Walber prefere uma dúvida visível a uma certeza inventada.
- As edições modernas (Brill, Milik, García Martínez e Tigchelaar) têm direitos reservados. Use o texto original que elas editam e consulte o aparato; não copie a tradução inglesa nem as notas delas para o texto final.

## Correção de transcrição recebida

Instrução de Walber em 08/12/2026, F37 de DECISOES.md.

- A forma da transcrição recebida só é trocada depois de quatro passos, nesta ordem: ampliar a página do impresso e comparar a letra com outras ocorrências da mesma letra na mesma página; ver se a palavra aparece como lema no aparato; procurar a forma recebida no dicionário da língua; anotar página e linha. Se restar dúvida, fica a forma recebida, com nota.
- Forma rara, semelhança com um verso vizinho ou com outro nome parecido não são motivo de troca.
- Quando uma dúvida [?] não fecha ou o dicionário só dá um sentido forçado, reabra a imagem do impresso antes de propor o sentido.
- Capítulo em que aparecem três ou mais falhas do mesmo tipo é relido inteiro contra o impresso antes da tradução.
- Toda troca fica registrada com a forma recebida, a forma de trabalho, a fonte e o motivo. Os arquivos recebidos em 01-fontes não mudam.

## Perguntas ao Walber

Uma de cada vez, em múltipla escolha, com a sua recomendação e o motivo em uma linha. Registre a resposta em DECISOES.md no mesmo momento. Não acumule perguntas e não decida por ele o que DECISOES.md não cobre.

## Ritmo

No primeiro capítulo de cada livro, pare e mostre o resultado para ele ajustar o estilo. Depois siga em lotes de até cinco capítulos. Ao fim de cada lote, entregue um relato curto: capítulos feitos, dúvidas abertas, termos novos no glossário.

## Técnica

- Todos os arquivos em UTF-8. Manipule texto com scripts Python (encoding="utf-8"); não passe hebraico, grego ou copta pela saída do terminal do Windows, que corrompe os caracteres.
- Ferramentas: Python 3 com PyMuPDF, ou Poppler, para extrair texto e renderizar páginas de PDF. Se faltar alguma, avise Walber em uma frase e instale.
- PDF com camada de texto confiável (indicado no CATALOGO.md): extraia por script. Nos demais, leia a imagem da página.
- Escreva em português do Brasil. Nunca use o travessão longo (em dash, caractere U+2014); use dois-pontos, ponto e vírgula, vírgula ou ponto.


## Documentação e lições para reutilização

Instrução de Walber em 05/12/2026, registrada na F21 de DECISOES.md.

- Depois das quatro leituras iniciais, consulte as entradas recentes de DIARIO.md e as lições pertinentes de LICOES.md antes de retomar ou iniciar um material.
- Documente cada sessão ou lote: ações realizadas, fonte e páginas, unidades trabalhadas, decisões, referências às notas linguísticas, correções, conferências e resultados, arquivos entregues e pendências. Use DIARIO.md para o relato; mantenha PROGRESSO.md como resumo.
- Decisões explícitas de Walber entram em DECISOES.md no momento em que forem dadas. Propostas sem resposta continuam identificadas como pendentes. Não confunda a aprovação de uma escolha com a de outra pergunta.
- Preserve nas notas de cada unidade a análise linguística, as páginas dos verbetes consultados, as variantes e a justificativa das escolhas. Não afirme consultas ou revisões ainda não realizadas.
- Ao terminar a tradução e a revisão de cada livro ou tratado no testemunho escolhido, escreva balanco.md na pasta desse material. Siga a relação de conteúdo de LICOES.md. Informe o estado editorial e se a aprovação de Walber continua pendente.
- Resuma em LICOES.md o aprendizado reaproveitável, com evidência, data, referência ao balanço, condições de uso e limites. Consulte-o no material seguinte. Lições específicas não alteram regras editoriais gerais sem decisão de Walber.
- Atualize os registros e faça o commit de cada unidade ou lote, incluindo o balanço no encerramento do material. O histórico documenta as alterações; o diário explica seu motivo e resultado.
- Nas tarefas técnicas deste projeto, use a habilidade ponytail já disponível no ambiente. Prefira a solução mais simples que cumpra o pedido. Isso não dispensa a análise linguística, as consultas e as conferências exigidas acima. Só será necessária instalação se a habilidade deixar de estar disponível.

## Acompanhamento visível

A pedido de Walber (F23), mantenha no chat um quadro curto das tarefas enquanto trabalha: concluído, em andamento e pendente. Use contagens efetivamente conferidas para linhas, versículos ou unidades. Atualize nas mudanças de etapa e informe impedimentos sem esperar uma pergunta. Não apresente estimativas como medições nem prometa uma barra fixa que a interface não permite controlar. A falta de uma decisão de apresentação não impede o trabalho linguístico já autorizado.


## Dúvidas reservadas para outro projeto de revisão

Instrução de Walber em 05/12/2026, F28 de DECISOES.md.

- Trate o Klein e os demais dicionários como referências sujeitas a erros e limites. Registre o que foi consultado e não transforme o verbete isolado em prova definitiva do sentido contextual.
- Mantenha [?] na passagem duvidosa e a explicação nas notas; acrescente a ocorrência a REVISAO-PENDENTE.md, com material, testemunho, coluna/linha ou versículo, motivo e referência à nota. Preserve o original e a proposta portuguesa para revisão futura.
- As dúvidas de interpretação serão revistas por Walber em outro projeto de tradução e revisão. Elas podem continuar abertas na tradução provisória, com os registros exigidos. As regras de fonte original legível, análise, consulta e conferência continuam valendo.
- O sistema de validação será criado posteriormente. Nesta etapa, apenas mantenha as pendências documentadas; não o implemente nem declare como validado um trecho apenas marcado para revisão.
