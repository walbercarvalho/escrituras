// ============================ DADOS (troque só este bloco) ============================
// Plano da Pistis Sophia em copta (F114, F115), projeto Escrituras, a partir do modelo C:/Users/walbe/.claude/modelos/plano-em-etapas.html.
// Campos explicados no LEIA-ME do modelo (C:/Users/walbe/.claude/modelos/LEIA-ME-plano-em-etapas.md).
const CONFIG = {
  kicker: "Projeto Escrituras · Pistis Sophia, Códice Askew (F114, F115) · plano em etapas",
  titulo: "Pistis Sophia em copta: Códice Askew",
  objetivo: {
    texto: "Traduzir direto do copta saídico, em rascunho conferido, a Pistis Sophia inteira (Códice Askew, Biblioteca Britânica Add MS 5114: livros 1 a 4 e pós-escrito, 148 capítulos, 119.506 palavras na fonte), com leitor e balanço. É o maior livro do projeto até aqui.",
    pronto: [
      "Os 148 capítulos e o pós-escrito traduzidos pelo método do AGENTS.md (análise, Azevedo com página, conferência palavra por palavra, leitor independente por lote), com o estilo do capítulo 1 aprovado por Walber",
      "Cada capítulo conferido contra a imagem da Brill (texto de Schmidt), com a página de Schmidt anotada e as diferenças de leitura registradas (F37)",
      "Termos coptas iguais aos do Evangelho de Tomé no GLOSSARIO.md, sem duas formas para a mesma palavra",
      "Glossário, REVISAO-PENDENTE, leitor do livro e estante gerados a cada lote; DIARIO, PROGRESSO, LICOES e balanço escritos; commit por lote",
    ],
  },
  escopo: {
    dentro: [
      "Pistis Sophia, capítulos 1 a 148 e pós-escrito: texto digital do Coptic Scriptorium sobre o Projeto Marcion, que segue Petermann 1851 (CC-BY 4.0, F114), conferido nas imagens da edição Brill de Schmidt e MacDermot (01-fontes/copta-outros/Pistis Sophia.pdf)",
      "Unidade de trabalho: o capítulo, na numeração de 1 a 148 que a fonte e a Brill partilham; dentro dele, a frase numerada da fonte; lotes de até cinco capítulos e cerca de 2.500 palavras",
      "Os salmos e as Odes de Salomão citados no livro, traduzidos como estão no copta do códice, em linhas (poesia)",
      "Nomes e termos pelo GLOSSARIO.md; nomes gregos na forma em que o copta os recebeu (F13); entradas novas para o copta, alinhadas com o Evangelho de Tomé",
      "Leitor (F45) e estante gerados no fim de cada lote",
    ],
    fora: [
      "Livros de Jeú e Texto sem Título (Códice Bruce): copta só em imagem; ficam na fila (F14)",
      "Tradução inglesa e notas de MacDermot (Brill, direitos reservados) e as inglesas antigas que vêm dentro do arquivo (Mead, Horner): só para achar omissão, nunca origem do português (F15)",
      "Edição crítica própria: onde Petermann e Schmidt divergem, a diferença vai em nota; o corpo segue a fonte baixada, salvo troca pela F37",
      "Sistema de validação das dúvidas [?]: fica para o outro projeto (F28)",
    ],
  },
  tokens: "≈ 100 a 180 milhões",
  linhas: ["Principal", "Em paralelo"],
  notaTabela: "Modelo sugerido pela matriz canônica do vault (nota 11), sempre com a versão: Opus 5.5 no julgamento, Sonnet 5.5 na execução, Haiku 5.5 no que é mecânico e dá para conferir, Fable 5.2 como revisor independente. Desvio = real menos previsto.",
  econNota: "Propostas neste plano, 24/12/2026",
  otimizacoes: [
    {tag: "Qualidade", titulo: "Imagem Brill em todo capítulo", texto: "A amostra achou de uma a três diferenças de letra por página entre a fonte digital e o texto de Schmidt. Cada capítulo é lido contra a imagem antes da tradução (F37)."},
    {tag: "Tempo", titulo: "Lemas da fonte e páginas já achadas", texto: "A fonte traz lema e classe de cada palavra. Um índice de lema para página do Azevedo, começado com as páginas que o Evangelho de Tomé já abriu, evita procurar o mesmo verbete duas vezes; verbete novo é aberto em imagem antes de citar."},
    {tag: "Tempo", titulo: "Fórmulas repetidas", texto: "O livro repete frases inteiras (aberturas de fala, listas de éons, salmos retomados). Um script acha as frases iguais a outras já traduzidas; a tradução fixada é reusada e conferida, não refeita."},
    {tag: "Qualidade", titulo: "Leitor independente em cada lote", texto: "Cada lote é relido por um leitor sem a conversa (Fable 5.2), um agente por vez (F109), que só escreve propostas com capítulo e frase; cada proposta é conferida contra o copta antes de entrar (L088)."},
    {tag: "Tokens", titulo: "Uma sessão nova por lote", texto: "Cada lote pode começar numa sessão nova, pelo FONTE.md, pelas F114 e F115, pelo GLOSSARIO.md e por este plano."},
  ],
  rodape: "Estimativas de ordem de grandeza. O ritmo previsto dos livros (cerca de 7 minutos por 100 palavras da fonte) vem do tempo real da busca e da amostra deste livro e da página 32 do Evangelho de Tomé; ele será refeito com o tempo real do capítulo 1. O tempo real vem dos horários dos arquivos e da conversa. Versão em Markdown: PLANO-PISTIS-SOPHIA.md na pasta do projeto.",
};
const TAREFAS = [
  {n: "0", nome: "Busca da edição digital, download (F114) e amostra contra a Brill", curto: "Fonte", quem: "b", st: "feita", est: 0, estTxt: "sem previsão", real: 15, realTxt: "~15 min", tok: "~300 mil", mod: "Opus 5.5 (feito)", k: "opus", pq: "Coptic Scriptorium, 28 arquivos TEI, 148 capítulos; duas páginas conferidas na imagem; FONTE.md com origem, licença e SHA-256"},
  {n: "1", nome: "Decisão de traduzir agora (F115)", curto: "Decisão", quem: "w", st: "feita", dep: ["0"], est: 0, estTxt: "sem previsão", real: 2, realTxt: "~2 min", tok: "", mod: "", k: "", pq: "Walber escolheu traduzir agora; a recomendação era esperar o Evangelho de Tomé"},
  {n: "2", nome: "Plano em etapas", curto: "Plano", quem: "c", st: "feita", dep: ["1"], est: 20, estTxt: "20 min", real: 15, realTxt: "~15 min", tok: "80–120 mil", mod: "Opus 5.5", k: "opus", pq: "Modelo pronto; só dados"},
  {n: "3", nome: "Preparar: arquivo de trabalho por capítulo (frase, palavra, lema, classe) e ferramentas de recorte, dicionário e montagem; o mapa de páginas da Brill e o índice do Azevedo ficam por capítulo, no glossário", curto: "Preparo", quem: "c", st: "feita", dep: ["2"], est: 30, estTxt: "30 min", real: 25, realTxt: "~25 min", tok: "150–300 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "Trabalho mecânico e conferível por script"},
  {n: "4", nome: "Capítulo 1 (51 frases, 397 palavras; Schmidt p. 1 a 4): imagem Brill, análise, dicionários, tradução, conferência palavra por palavra, leitor independente", curto: "Cap. 1", quem: "c", st: "feita", dep: ["3"], est: 90, estTxt: "1 h 30", real: 100, realTxt: "~1 h 40", tok: "600 mil–1 mi", mod: "Opus 5.5 (Fable 5.2 no leitor)", k: "opus", pq: "Primeira unidade do livro: fixa o formato e os termos que Walber vai aprovar"},
  {n: "5", nome: "Walber ajusta o estilo do capítulo 1", curto: "Estilo", quem: "w", st: "feita", dep: ["4"], est: 20, estTxt: "20 min", real: 5, realTxt: "~5 min", tok: "~10 mil", mod: "", k: "", pq: "Parada do AGENTS.md no primeiro capítulo de cada livro; decide também os termos gnósticos propostos (mistério, éon, arconte, Tesouro da Luz)"},
  {n: "6", nome: "Livro 1: capítulos 2 a 62 (37.156 palavras), cerca de 15 lotes. Lote 1 feito: capítulos 2 a 6 (73 frases, 1.731 palavras da fonte) em 1 h 30. Lote 2 feito: capítulos 7 a 11 (68 frases, 3.434 palavras da fonte) em 1 h 05; faltam os capítulos 12 a 62 (31.991 palavras)", curto: "Livro 1", quem: "c", st: "andamento", dep: ["5"], est: 1280, estTxt: "~21 h (o que falta)", tok: "30–55 mi", mod: "Opus 5.5 (Fable 5.2 no leitor)", k: "opus", pq: "Descida de Jesus, queda de Pistis Sophia e os primeiros arrependimentos, com os salmos; julgamento linguístico", sessao: "Sessão nova por lote"},
  {n: "7", nome: "Livro 2: capítulos 63 a 101 (39.843 palavras), cerca de 16 lotes", curto: "Livro 2", quem: "c", st: "pendente", dep: ["6"], est: 2800, estTxt: "~46 h", tok: "30–60 mi", mod: "Opus 5.5 (Fable 5.2 no leitor)", k: "opus", pq: "Arrependimentos restantes, Odes de Salomão, os mistérios; capítulos longos (até 2.417 palavras)", sessao: "Sessão nova por lote"},
  {n: "8", nome: "Livro 3: capítulos 102 a 135 (31.210 palavras), cerca de 13 lotes", curto: "Livro 3", quem: "c", st: "pendente", dep: ["7"], est: 2200, estTxt: "~36 h", tok: "25–45 mi", mod: "Opus 5.5 (Fable 5.2 no leitor)", k: "opus", pq: "Ensino sobre as almas e os castigos; o maior capítulo do livro (132, com 2.559 palavras)", sessao: "Sessão nova por lote"},
  {n: "9", nome: "Livro 4: capítulos 136 a 148 e pós-escrito (10.386 palavras), cerca de 5 lotes", curto: "Livro 4", quem: "c", st: "pendente", dep: ["8"], est: 730, estTxt: "~12 h", tok: "8–15 mi", mod: "Opus 5.5 (Fable 5.2 no leitor)", k: "opus", pq: "Nomes e fórmulas de invocação, que ficam como estão no copta", sessao: "Sessão nova por lote"},
  {n: "10", nome: "Conferência final: regras de forma por script, correspondência entre dados, Markdown, estudo e leitor; uniformidade dos termos nos quatro livros", curto: "Conferência", quem: "c", st: "pendente", dep: ["9"], est: 120, estTxt: "2 h", tok: "0,5–1 mi", mod: "Sonnet 5.5", k: "sonnet", pq: "Conferível por script (L097, L131)"},
  {n: "11", nome: "Balanço, lições, registros, nota do vault e commit", curto: "Balanço", quem: "c", st: "pendente", dep: ["10"], est: 60, estTxt: "1 h", tok: "200–400 mil", mod: "Opus 5.5", k: "opus", pq: "Relação de LICOES.md; nota 23 do vault (F110)"},
  {n: "12", nome: "Aprovação de Walber", curto: "Aprovação", quem: "w", st: "pendente", dep: ["11"], est: 120, estTxt: "a critério dele", tok: "", mod: "", k: "", pq: "Ler o leitor e aprovar ou mandar ajustes; dúvidas [?] seguem para a revisão futura (F28)"},
];
const FERRAMENTAS = [
  {nome: "Python 3.14 com PyMuPDF (.etapa0-deps)", tipo: "Programa", etapas: ["0", "3", "4", "6", "7", "8", "9", "10"], quando: "Extração do TEI, imagens das páginas, contagens, geração", porque: "Copta só por script em UTF-8, nunca pelo terminal"},
  {nome: "Coptic Scriptorium, pistis.sophia (01-fontes/copta-outros/coptic-scriptorium-pistis-sophia)", tipo: "Fonte", etapas: ["0", "3", "4", "6", "7", "8", "9"], quando: "Texto-base, com lema e classe de cada palavra", porque: "Único copta digital livre e completo encontrado (F114)"},
  {nome: "Brill, Pistis Sophia, Schmidt e MacDermot (01-fontes/copta-outros/Pistis Sophia.pdf)", tipo: "Fonte", etapas: ["0", "3", "4", "6", "7", "8", "9"], quando: "Conferência de cada capítulo em imagem; notas de Schmidt", porque: "A fonte digital tem diferenças de letra e não marca lacunas (F37)"},
  {nome: "Azevedo, A Simplified Coptic Dictionary, saídico (03-dicionarios)", tipo: "Fonte", etapas: ["3", "4", "6", "7", "8", "9"], quando: "Todo termo do glossário e toda hesitação, aberto em imagem", porque: "Dicionário de copta saídico do projeto; OCR ilegível; página impressa = PDF menos 46"},
  {nome: "Abbott-Smith (03-dicionarios)", tipo: "Fonte", etapas: ["4", "6", "7", "8", "9"], quando: "Palavras gregas dentro do copta", porque: "O livro usa muito vocabulário grego; página impressa = PDF menos 14"},
  {nome: "Liddell-Scott-Jones, texto digital do Perseus (03-dicionarios/lsj-perseus; ferramentas/lsj_achar.py)", tipo: "Fonte", etapas: ["6", "7", "8", "9"], quando: "Palavras gregas que o Abbott-Smith e o Strong não trazem", porque: "Cobre o grego fora do Novo Testamento (F120); cita-se arquivo e identificador do verbete"},
  {nome: "Steindorff, Koptische Grammatik, 1904 (03-dicionarios/steindorff-koptische-grammatik-1904)", tipo: "Fonte", etapas: ["6", "7", "8", "9"], quando: "Formas verbais e de artigo, aberta em imagem pelo parágrafo", porque: "Única gramática copta da pasta (F123); página impressa = PDF menos 26; em alemão, de 1904"},
  {nome: "Gerador do leitor (ferramentas/leitura-fluida)", tipo: "Programa", etapas: ["4", "6", "7", "8", "9", "10"], quando: "Fim de cada lote", porque: "F45"},
  {nome: "Agentes (subagentes), um por vez", tipo: "Ferramenta do Claude", etapas: ["4", "6", "7", "8", "9"], quando: "Leitor independente de cada lote", porque: "L088; F109"},
  {nome: "plano-em-etapas", tipo: "Skill", etapas: ["2", "11"], quando: "Ao fim de cada etapa", porque: "Mantém este plano"},
];
const RECOMENDADAS = [
  {nome: "Coptic Dictionary Online (TLA e Coptic Scriptorium)", tipo: "Avaliar depois", para: "Etapas 4 a 9", porque: "O Azevedo é pequeno e o OCR é ilegível; um dicionário digital de saídico com lemas iguais aos da fonte ajudaria a achar o verbete. A licença não foi conferida. Pede decisão de Walber e F14 antes de baixar.", como: "Perguntar se o capítulo 1 mostrar verbetes faltando no Azevedo."},
  {nome: "Petermann 1851 em imagem (Archive.org)", tipo: "Avaliar depois", para: "Etapas 4 a 9", porque: "Serviria para saber se uma diferença entre a fonte digital e Schmidt vem de Petermann ou de erro de cópia do Projeto Marcion. Só vale se as diferenças pesarem no sentido.", como: "Perguntar depois do livro 1, com a contagem das diferenças."},
];
const MUDANCAS = [
  {data: "24/12", tipo: "Decisão", quem: "Walber", oque: "F114 e F115: baixar o copta do Coptic Scriptorium e traduzir agora", porque: "Pistis Sophia passada como candidata a próximo livro copta", impacto: [{em: "Escopo", txt: "148 capítulos e pós-escrito, em paralelo com o Evangelho de Tomé", sentido: ""}]},
  {data: "24/12", tipo: "Qualidade", quem: "Claude", oque: "Preparo feito por capítulo: sem índice geral do Azevedo nem mapa geral de páginas", porque: "O Azevedo é imagem; a página de cada palavra entra no glossário quando é aberta", impacto: [{em: "Tempo", txt: "o índice cresce com os lotes, sem etapa própria", sentido: ""}]},
  {data: "24/12", tipo: "Decisão", quem: "Walber", oque: "F118: estilo do capítulo 1 aprovado sem ajuste", porque: "Parada do método no primeiro capítulo do livro", impacto: [{em: "Qualidade", txt: "as convenções do capítulo 1 valem para os 147 seguintes", sentido: ""}]},
  {data: "24/12", tipo: "Decisão", quem: "Walber", oque: "F120: baixar o léxico grego Liddell-Scott-Jones do Perseus", porque: "Nove termos gregos do capítulo 1 não tinham verbete na pasta", impacto: [{em: "Qualidade", txt: "três marcas [?] retiradas do capítulo 1; fica uma por falta de sentido no léxico", sentido: ""}, {em: "Tempo", txt: "cerca de 15 min, fora das etapas", sentido: ""}]},
  {data: "24/12", tipo: "Decisão", quem: "Walber", oque: "F123: baixar a gramática copta de Steindorff (1904)", porque: "As formas verbais do capítulo 1 ficaram sem página de gramática", impacto: [{em: "Qualidade", txt: "uma dúvida de análise fechada; uma divergência aberta sobre o tempo segundo (foi ... que)", sentido: ""}, {em: "Tempo", txt: "cerca de 20 min, fora das etapas", sentido: ""}]},
  {data: "24/12", tipo: "Decisão", quem: "Walber", oque: "F124: tempo segundo traduzido por foi ... que no livro inteiro", porque: "A gramática de Steindorff dá a forma como passado simples; Walber manteve o estilo aprovado", impacto: [{em: "Qualidade", txt: "uma só forma para o tempo segundo nos 148 capítulos; divergência fica em nota", sentido: ""}]},
];
const LICOES = [
  {fase: "Fonte", data: "24/12", titulo: "Listar o repositório antes de buscar na web", texto: "A busca na web não mostrou o corpus; a lista de pastas do repositório do Coptic Scriptorium no GitHub mostrou pistis-sophia de imediato."},
  {fase: "Fonte", data: "24/12", titulo: "Edição declarada no cabeçalho não é a edição do texto", texto: "O cabeçalho cita Petermann 1851 e Schmidt 1978, mas a nota do corpus diz que o texto vem do Projeto Marcion sobre Petermann. A amostra contra a Brill confirmou diferenças de letra."},
  {fase: "Fonte", data: "24/12", titulo: "Número no pé da página não é o número de Schmidt", texto: "Na Brill o número de Schmidt vem no alto da página copta; o do pé é o da própria Brill. A primeira nota da amostra trocou os dois e foi corrigida."},
  {fase: "Cap. 1", data: "24/12", titulo: "A contagem de palavras do corpus é de partes de palavra", texto: "As 119.506 unidades do corpus contam morfemas e sinais. O capítulo 1 tem 911 unidades e 397 palavras escritas. O ritmo medido foi de cerca de 2 horas para o capítulo, com as ferramentas feitas na hora; a previsão dos livros se refaz depois do primeiro lote."},
  {fase: "Cap. 1", data: "24/12", titulo: "Leitor independente derruba nota, não só tradução", texto: "As 32 propostas não acharam palavra pulada; acharam um verbete dado como ausente que estava no Abbott-Smith, uma nota de aparato ligada à linha errada e uma troca que mudava o número. Cada afirmação de nota aponta a página que a diz."},
  {fase: "Cap. 1", data: "24/12", titulo: "Registros compartilhados: gravar pelo fim e separar os trechos no commit", texto: "A sessão do Evangelho de Tomé gravou nos mesmos registros no mesmo minuto e tomou o número da lição. Antes de gravar, reler o fim do arquivo; no commit, levar só o próprio trecho."},
  {fase: "Cap. 1", data: "24/12", titulo: "Verbete no léxico não tira o [?] sozinho", texto: "Com o Liddell-Scott-Jones, três dúvidas do capítulo 1 fecharam. Duas palavras têm verbete sem o sentido do texto (προβολή, χαραγμή): a marca ou a nota ficam. Buscar também a forma vizinha quando o lema não aparece."},
  {fase: "Cap. 1", data: "24/12", titulo: "Abrir a gramática antes de escrever que a função não foi conferida", texto: "Steindorff cita a própria frase 1:18 da Pistis Sophia e fechou a dúvida do pretérito em dez minutos. Também diverge da tradução no tempo segundo: o ponto ficou em nota e nas pendências, sem troca no texto aprovado."},
  {fase: "Livro 1", data: "24/12", titulo: "Ritmo medido no lote 1: 5,2 minutos por 100 palavras da fonte", texto: "Os capítulos 2 a 6 (1.731 palavras da fonte, 745 palavras escritas, 73 frases) levaram cerca de 1 h 30, com 23 minutos do leitor independente. A previsão era de 7 minutos por 100 palavras. O que falta do livro 1 foi refeito a 6 minutos por 100 palavras: de 43 h para cerca de 35 h. Os livros 2 a 4 não mudaram: é um lote só, de narrativa simples, sem salmos."},
  {fase: "Livro 1", data: "24/12", titulo: "Três pontos em que o leitor independente acerta e a releitura não", texto: "Sujeito copta posto no fim e seguido de relativa (a relativa foi parar no nome errado em 6:11); nota que diz que nenhum dicionário da pasta tem a palavra, escrita sem abrir o boáirico (4:16); relativa no presente levada ao passado (4:7). Antes de chamar o leitor, procurar esses três casos no lote. Em 6:5 o leitor trouxe uma leitura de gramática que os dois apoios ingleses não têm; ela entrou no texto e foi para as pendências."},
  {fase: "Livro 1", data: "24/12", titulo: "Ritmo medido no lote 2: 1,9 minuto por 100 palavras da fonte", texto: "Os capítulos 7 a 11 (3.434 palavras da fonte, 1.429 palavras escritas, 68 frases) levaram cerca de 1 h 05 de trabalho, com 17 minutos do leitor independente. Somados os dois lotes, a média é de 3,0. O que falta do livro 1 foi refeito a 4 minutos por 100 palavras, porque os salmos ainda não começaram: de 35 h para cerca de 21 h. Os livros 2 a 4 não mudaram."},
  {fase: "Livro 1", data: "24/12", titulo: "Remissões conferidas por script, imagem lida duas vezes", texto: "Remissões escritas de memória apontavam para a frase errada, e a nota de 11:1 contou ao contrário uma correção do copista. Antes do leitor, tirar as remissões por script; na nota, escrever a forma antes e a forma depois. Uma construção repetida (6:2 e 11:2) se decide junto nos dois lugares."},
];
// ======================================================================================
