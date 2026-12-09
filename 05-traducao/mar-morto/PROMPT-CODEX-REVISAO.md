# Prompts para revisar no Codex: Gênesis Apócrifo e Regra da Comunidade

Dois prompts, um por material. Rode o primeiro até o fim; o segundo só depois do balanço do primeiro. Abra o Codex na pasta `C:\Claude\Projetos\Escrituras` (ele lê o AGENTS.md sozinho). Cole o prompt inteiro, do título até o fim do bloco.

O método é o da revisão de Jubileus (F49 a F52), que achou erro de texto em cerca de metade dos versículos já conferidos. O Codex é outro modelo e não fez a tradução, o que o torna o leitor independente da F52.

---

## Prompt 1: Gênesis Apócrifo (1QapGen ar)

```
Tarefa: revisão completa do rascunho do Gênesis Apócrifo (1QapGen ar), 17 colunas e o apêndice 1Q20, em 05-traducao/mar-morto/02-genesis-apocrifo/. Você não fez esta tradução; é o leitor independente pedido pela F52 de DECISOES.md.

ANTES DE COMEÇAR, leia nesta ordem:
1. AGENTS.md (regras permanentes; o passo 5 do Método é a lista de conferência que você vai aplicar).
2. DECISOES.md: F28 (dúvidas reservadas), F37 (correção de transcrição), F49 a F52 (revisão de Jubileus, que é o modelo desta).
3. GLOSSARIO.md: as seções "1QapGen I-II" até "Apêndice 1Q20" e as entradas aramaicas.
4. LICOES.md: L083 a L089.
5. REVISAO-PENDENTE.md: as seções de 1QapGen e 1Q20.
6. 05-traducao/mar-morto/02-genesis-apocrifo/balanco.md e preparacao.md.
7. Como exemplo de relatório e de propostas aceitas e recusadas: 05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/lote-01-05/RELATORIO.md e lote-06-10/RELATORIO.md.

ARQUIVOS DO MATERIAL (pasta _trabalho/):
- 1qapgen-coluna-N-dados.json: fonte única de cada coluna (objeto com a chave "linhas"; olhe a estrutura antes de escrever qualquer script). O Markdown e o HTML saem dele.
- 1qapgen-coluna-N-original.txt, -analise.md, -consultas.md, -conferencia.md, -revisao-pendente.json.
- 1q20-fragmentos-*: o apêndice.
- Geradores: ferramentas/gerar-html-1qapgen.py e ferramentas/leitura-fluida/gerar.py.

FONTES (somente leitura; nunca altere 01-fontes, 02, 03, 04):
- Texto-base: 01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf. Colunas em p. 28-48, páginas ímpares PDF 53-73; 1Q20 em p. 26/PDF 51. O inglês da mesma edição (páginas pares) só para conferir omissões; não copie a tradução inglesa (direitos reservados).
- Dicionário aramaico: Jastrow I-II, em 03-dicionarios (caminho exato na seção 7 do CATALOGO.md). Abra a página do verbete em imagem e cite a página impressa e a do PDF.

MÉTODO, em lotes: I-II; V-VII; X-XIV; XV-XVII; XIX-XX; XXI-XXII; apêndice 1Q20.
Em cada lote:
1. FRENTE A, releitura linha por linha contra o aramaico, com a lista do passo 5 do AGENTS.md adaptada ao aramaico:
   - cada ו conjunção tem o seu "e" no português, inclusive no início da frase e depois de oração de tempo (F51);
   - preposições (ל, ב, מן, על, עם, קדם) e preposição repetida; partícula de objeto ית; sufixos pronominais de objeto e de posse; די relativo e explicativo;
   - forma de cada verbo: pessoa, número, gênero, perfeito/imperfeito/particípio/imperativo, e o grau (peal, pael, afel, itpeel etc.); estado enfático ou absoluto do nome. Não aceite a leitura de Gênesis nem do inglês se a forma diz outra coisa;
   - o que a análise (-analise.md) marcou tem de estar no português, ou a nota explica;
   - palavra acrescentada vai entre colchetes, separada da reconstrução do editor, que já vem com nota. Siga a convenção que os arquivos da coluna já usam;
   - nota que diz o que o texto já não faz, ou cita página não registrada.
2. FRENTE C, marcas [?]: para cada uma, leia a nota, abra a imagem da transcrição e o verbete do Jastrow. Decida fechar (com página), manter (dúvida real: lacuna, leitura incerta, palavra rara) ou reformular. Antes de manter uma marca por falta de verbete, procure a raiz sem prefixos e sufixos (L089).
3. FRENTE B, coerência: a mesma palavra aramaica com a mesma palavra portuguesa em todas as colunas, salvo motivo registrado no glossário. Procure pela raiz, não pela forma (L087).
4. NOMES: não decida as propostas onomásticas pendentes (1qapgen-XXI-XXII-propostas-onomasticas.json e REVISAO-PENDENTE.md); só liste o que achar, para Walber.
5. Escreva primeiro as propostas do lote num arquivo JSON em _trabalho/revisao/lote-<colunas>/propostas.json, uma por troca: {"unidade", "frente", "tipo", "campo", "antigo" (trecho exato, que ocorra uma única vez no campo), "novo", "motivo", "evidencia" (página e linha), "confianca"}. Depois confira cada proposta de novo contra o aramaico e a imagem, como se fosse de outra pessoa, e marque aceita ou recusada com o motivo. Proposta de confiança baixa que muda sentido fica como achado, sem troca.
6. Aplique só as aceitas, por script Python, exigindo que cada "antigo" ocorra uma única vez; se algum falhar, nada é gravado. Guarde o registro do que entrou (aplicadas.json).
7. Transcrição: letra que pareça diferente do impresso só muda pelos quatro passos da F37 (ampliar e comparar com a mesma letra na página; ver o aparato ou a nota da edição; procurar a forma no dicionário; anotar página e linha). Registre na conferência da coluna. O arquivo recebido em 01-fontes não muda.
8. Gere de novo o Markdown, o HTML de estudo e a leitura fluida, e confira por script que o português e a nota de cada registro estão no Markdown e no HTML, e que não há travessão longo (U+2014).
9. Atualize: REVISAO-PENDENTE.md (marcas fechadas, novas e reformuladas, com contagem antes e depois), GLOSSARIO.md (nova seção "1QapGen: revisão de <data>"), o -revisao-pendente.json da coluna, DIARIO.md, PROGRESSO.md e, se houver aprendizado reaproveitável, LICOES.md (próximo número livre). Leia cada arquivo antes de escrever nele.
10. Escreva _trabalho/revisao/lote-<colunas>/RELATORIO.md no modelo do de Jubileus: como foi feito, números (linhas relidas, propostas, aplicadas, recusadas, por tipo, marcas [?] antes e depois), correções de sentido, recusas, pontos para Walber, limites.
11. Commit do lote em português, só com os arquivos que você mudou (nunca 01-fontes/copta-nag-hammadi), terminando com a linha de coautoria do Codex.
12. No chat, um relato curto do lote: o que mudou, quantas dúvidas fecharam, pontos para Walber.

PARADA: depois do primeiro lote (I-II), pare e mostre o relatório a Walber antes de seguir. Depois disso, siga até o apêndice sem nova parada, relatando cada lote.

FIM: atualize o balanco.md (estado e números novos, aprovação de Walber pendente) e registre a lição em LICOES.md.

REGRAS TÉCNICAS:
- Aramaico, hebraico e grego só por script Python em UTF-8 (C:\Python314\python.exe -X utf8 arquivo.py); nunca pela saída do terminal do Windows, que corrompe os caracteres. Escreva o resultado num arquivo e leia o arquivo.
- PyMuPDF para renderizar páginas: sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps").
- Nunca use o travessão longo (U+2014). Português do Brasil.
- Só cite página que abriu em imagem nesta tarefa. Imagem que não lê com segurança: diga e pare. Dúvida visível vale mais que certeza inventada.
- Não harmonize com Almeida, NVI, KJV nem com Gênesis; não suavize. Repetição do original fica repetida.
- Pergunta a Walber: uma de cada vez, em múltipla escolha, com a recomendação e o motivo em uma linha; registre a resposta em DECISOES.md (próximo número F livre).
```

---

## Prompt 2: Regra da Comunidade (1QS)

```
Tarefa: revisão completa do rascunho da Regra da Comunidade (1QS), 11 colunas, em 05-traducao/mar-morto/01-regra-da-comunidade/. Você não fez esta tradução; é o leitor independente pedido pela F52 de DECISOES.md. Antes, leia o RELATORIO dos lotes da revisão do Gênesis Apócrifo (05-traducao/mar-morto/02-genesis-apocrifo/_trabalho/revisao/) e as lições novas que ela deixou em LICOES.md.

Siga exatamente o método do prompt do Gênesis Apócrifo (arquivo 05-traducao/mar-morto/PROMPT-CODEX-REVISAO.md, Prompt 1), com estas diferenças:

- Língua: hebraico de Qumran. Na lista de conferência, use ו conjunção (inclusive o ו consecutivo, que também tem o seu "e"), as preposições ל, ב, מן, על, עם, את partícula de objeto, os sufixos, אשר relativo, e a forma de cada verbo (qal, nifal, piel, pual, hifil, hofal, hitpael; perfeito, imperfeito, particípio, infinitivo, imperativo).
- Leia antes: GLOSSARIO.md, seções de 1QS ("Entradas de 1QS, coluna I" até "1QS X-XI"), REVISAO-PENDENTE.md nas seções de 1QS, e o balanco.md da pasta. O estilo da coluna I foi aprovado por Walber (F26); não proponha troca de estilo.
- Texto-base: 01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf, p. 70-98, PDF 95-123 (tabela por coluna na seção 1 do balanco.md).
- Dicionários: Klein (hebraico) e DCH II, IV e VI, em 03-dicionarios (caminhos na seção 7 do CATALOGO.md); GKC para gramática. O Klein do inglês não serve. Abra o verbete em imagem e cite página impressa e PDF.
- Arquivos: _trabalho/1qs-coluna-N-dados.json (fonte única; olhe a estrutura), -original.txt, -analise.md, -consultas.md, -conferencia.md. Geradores: ferramentas/gerar-html-1qs.py e ferramentas/leitura-fluida/gerar.py.
- Lotes: I-III; IV-VI; VII-IX; X-XI. Parada depois do lote I-III para Walber ver o relatório; depois siga até o fim, relatando cada lote.
- Não traduza 1QSa, que vem depois na edição.
```
