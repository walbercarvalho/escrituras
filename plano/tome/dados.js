// ============================ DADOS (troque só este bloco) ============================
// Plano do Evangelho de Tomé em copta (F111 a F113), projeto Escrituras, a partir do modelo C:/Users/walbe/.claude/modelos/plano-em-etapas.html.
// Campos explicados no LEIA-ME do modelo (C:/Users/walbe/.claude/modelos/LEIA-ME-plano-em-etapas.md).
const CONFIG = {
  kicker: "Projeto Escrituras · Evangelho de Tomé, Nag Hammadi II,2 (F111 a F113) · plano em etapas",
  titulo: "Evangelho de Tomé em copta: Códice II de Nag Hammadi",
  objetivo: {
    texto: "Traduzir direto do copta, em rascunho conferido, o Evangelho de Tomé inteiro (Códice II de Nag Hammadi, páginas 32 a 51, prólogo e 114 ditos), com os fragmentos gregos de Oxirrinco em nota onde mudam o sentido, leitor e balanço. É o primeiro texto copta do projeto.",
    pronto: [
      "As 20 páginas traduzidas pelo método do AGENTS.md (análise, Azevedo com página, conferência palavra por palavra, leitor independente por lote), com o estilo da página 32 aprovado por Walber",
      "Cada linha com página e linha do códice; o texto digital de Dilley conferido na imagem Brill, com as letras restauradas marcadas entre colchetes e as trocas registradas (F37)",
      "As diferenças dos fragmentos gregos (P. Oxy. 1, 654 e 655) que mudam o sentido só em nota",
      "Glossário, REVISAO-PENDENTE, leitor do livro e estante gerados a cada lote; DIARIO, PROGRESSO, LICOES e balanço escritos; commit por lote",
    ],
  },
  escopo: {
    dentro: [
      "Evangelho de Tomé, NHC II páginas 32 (linha 10) a 51 (linha 28): texto digital de Paul Dilley (Coptic Scriptorium 6.2.0, CC-BY 4.0, F112), conferido nas imagens da edição Brill de Layton (NHC II,2-7, vol. I, PDF 57 em diante)",
      "Unidade de trabalho: a página do códice (F113), com o número do dito marcado onde começa; quatro lotes depois da página 32",
      "Notas de variante com os fragmentos gregos de Oxirrinco (P. Oxy. 1, 654, 655), que estão no mesmo volume Brill, quando mudam o sentido",
      "Nomes e termos pelo GLOSSARIO.md; nomes na forma grega em que o copta os recebeu (F13); entradas novas para o copta",
      "Leitor (F45) e estante gerados no fim de cada lote",
    ],
    fora: [
      "Os outros tratados de Nag Hammadi: ficam na fila; só o Tomé tem copta digital livre encontrado (F111)",
      "Tradução dos fragmentos gregos como texto próprio: ficam em nota (AGENTS.md, um manuscrito só)",
      "Tradução inglesa e notas de Layton, Lambdin e Attridge (Brill): direitos reservados; só o texto antigo e o aparato são consultados",
      "Sistema de validação das dúvidas [?]: fica para o outro projeto (F28)",
    ],
  },
  tokens: "≈ 8 a 12 milhões",
  linhas: ["Principal", "Em paralelo"],
  notaTabela: "Modelo sugerido pela matriz canônica do vault (nota 11), sempre com a versão: Opus 5.5 no julgamento, Sonnet 5.5 na execução, Haiku 5.5 no que é mecânico e dá para conferir, Fable 5.2 como revisor independente. Desvio = real menos previsto.",
  econNota: "Propostas neste plano, 24/12/2026",
  otimizacoes: [
    {tag: "Qualidade", titulo: "Lemas da fonte guiam o dicionário", texto: "O arquivo de Dilley traz o lema e a classe de cada palavra: a consulta ao Azevedo parte do lema, e o verbete é aberto em imagem antes de citar (o OCR do Azevedo é ilegível)."},
    {tag: "Qualidade", titulo: "Imagem Brill em toda página", texto: "O arquivo digital marca só parte das letras restauradas (colchetes e ponto sob a letra, páginas 33 a 51); cada página é lida contra a imagem de Layton antes da tradução, para pôr os colchetes e achar diferenças de leitura (F37)."},
    {tag: "Qualidade", titulo: "Leitor independente em cada lote", texto: "Cada lote é relido por um leitor sem a conversa (Fable 5.2), um agente por vez (F109), que só escreve propostas com página e linha; cada proposta é conferida contra o copta antes de entrar (L088)."},
    {tag: "Tokens", titulo: "Uma sessão nova por lote", texto: "Os lotes 33-37, 38-42, 43-47 e 48-51 podem começar cada um numa sessão nova, pelo FONTE.md, pelas F111 a F113, pelo GLOSSARIO.md e por este plano."},
  ],
  rodape: "Estimativas de ordem de grandeza, tiradas de 1QS (283 linhas) e de 1 Enoque em ge'ez (1060 versículos). O Tomé tem 670 linhas e 6.521 palavras na fonte; o copta e o Azevedo são novos no projeto, o que pesa nas primeiras páginas. O tempo real vem dos horários dos arquivos e da conversa. Versão em Markdown: PLANO-TOME.md na pasta do projeto.",
};
const TAREFAS = [
  {n: "0", nome: "Tratado escolhido por Walber (F111)", curto: "Escolha", quem: "b", st: "feita", est: 0, estTxt: "sem previsão", real: 25, realTxt: "~25 min (levantamento dos onze PDFs e busca de edição digital)", tok: "~250 mil", mod: "Opus 5.5 (feito)", k: "opus", pq: "Onze PDFs sem copta legível; só o Tomé com copta digital livre"},
  {n: "1", nome: "Fonte baixada (F112) e unidade de trabalho (F113)", curto: "Fonte", quem: "b", st: "feita", dep: ["0"], est: 0, estTxt: "sem previsão", real: 15, realTxt: "~15 min", tok: "~100 mil", mod: "Opus 5.5 (feito)", k: "opus", pq: "thomas_gospel.xml com FONTE.md; 20 páginas, 670 linhas; o tratado começa na linha 10 da página 32 (imagem Brill, PDF 57); a correspondência das 18 linhas se fecha na etapa 3"},
  {n: "2", nome: "Plano em etapas", curto: "Plano", quem: "c", st: "feita", dep: ["1"], est: 20, estTxt: "20 min", real: 10, realTxt: "~10 min", tok: "60–100 mil", mod: "Opus 5.5", k: "sonnet", pq: "Modelo pronto; só dados"},
  {n: "3", nome: "Preparar: arquivo de trabalho por página, linha a linha, com dito e lema; mapa de páginas do Azevedo e do volume Brill; localizar os fragmentos gregos", curto: "Preparo", quem: "c", st: "feita", dep: ["2"], est: 60, estTxt: "1 h", real: 15, realTxt: "~15 min (extrair.py: linhas.tsv e palavras.tsv; mapas de página do Azevedo, do Abbott-Smith e do volume Brill)", tok: "200–350 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "Trabalho mecânico e conferível por script; a unidade fica fixa antes da primeira página"},
  {n: "4", nome: "Página 32 (prólogo, ditos 1 e 2 e início do 3, que segue na 33): imagem Brill, análise, Azevedo, tradução, conferência palavra por palavra, grego de P. Oxy. 654 em nota, leitor independente", curto: "P. 32", quem: "c", st: "feita", dep: ["3"], est: 90, estTxt: "1 h 30", real: 90, realTxt: "~1 h 30 (inclui ~1 h do leitor independente: 14 propostas, 13 aceitas)", tok: "300–500 mil", mod: "Opus 5.5 (Fable 5.2 no leitor)", k: "opus", pq: "Primeira unidade do livro e primeiro copta do projeto: fixa o formato que Walber vai aprovar"},
  {n: "5", nome: "Walber ajusta o estilo da página 32", curto: "Estilo", quem: "w", st: "feita", dep: ["4"], est: 15, estTxt: "15 min", real: 5, realTxt: "~5 min: estilo aprovado sem ajuste (F116)", tok: "~10 mil", mod: "", k: "", pq: "Parada do AGENTS.md no primeiro capítulo de cada livro; pode trazer as perguntas do copta que a F45 deixou para depois (nomes de Deus no leitor)"},
  {n: "6", nome: "Lote 1: páginas 33 a 37, com leitor independente e leitor do livro", curto: "33-37", quem: "c", st: "feita", dep: ["5"], est: 300, estTxt: "5 h", real: 60, realTxt: "~1 h (inclui ~16 min do leitor independente: 20 propostas conferidas)", tok: "1,5–2,5 mi (previsto; não medido)", mod: "Opus 5.5 e 5.6 (Fable 5.2 no leitor)", k: "opus", pq: "175 linhas, 66 notas, 1 dúvida [?] (34,13)", sessao: "Sessão nova para o lote"},
  {n: "7", nome: "Lote 2: páginas 38 a 42, com leitor independente e leitor do livro", curto: "38-42", quem: "c", st: "feita", dep: ["6"], est: 270, estTxt: "4 h 30", real: 50, realTxt: "~50 min (inclui ~18 min do leitor independente: 21 propostas conferidas)", tok: "1,5–2,5 mi (previsto; não medido)", mod: "Opus 5.6 (Fable 5.2 no leitor)", k: "opus", pq: "172 linhas, 76 notas, 2 dúvidas [?] (39,34 e 41,9)", sessao: "Sessão nova para o lote"},
  {n: "8", nome: "Lote 3: páginas 43 a 47, com leitor independente e leitor do livro", curto: "43-47", quem: "c", st: "feita", dep: ["7"], est: 75, estTxt: "1 h 15 (era 4 h 30)", real: 60, realTxt: "~1 h de trabalho (inclui ~20 min do leitor independente: 30 propostas conferidas), sem contar uma pausa de 2 h 30", tok: "1,5–2,5 mi (previsto; não medido)", mod: "Opus 5.6 (Fable 5.2 no leitor)", k: "opus", pq: "171 linhas, 72 notas, 6 dúvidas [?] (43,14, 43,26, 43,32, 45,9, 45,24 e 46,11)", sessao: "Sessão nova para o lote"},
  {n: "9", nome: "Lote 4: páginas 48 a 51 e título final, com leitor independente e leitor do livro", curto: "48-51", quem: "c", st: "feita", dep: ["8"], est: 60, estTxt: "1 h (era 3 h 30)", real: 40, realTxt: "~40 min (inclui ~16 min do leitor independente: 20 propostas conferidas)", tok: "1–2 mi (previsto; não medido)", mod: "Opus 5.6 (Fable 5.2 no leitor)", k: "opus", pq: "134 linhas, 53 notas, 2 dúvidas [?] (49,4 e 51,8)", sessao: "Sessão nova para o lote"},
  {n: "10", nome: "Conferência final: regras de forma por script, correspondência entre dados, Markdown, estudo e leitor", curto: "Conferência", quem: "c", st: "feita", dep: ["9"], est: 45, estTxt: "45 min", real: 15, realTxt: "~15 min", tok: "200–400 mil (previsto; não medido)", mod: "Opus 5.6", k: "opus", pq: "Quatro linhas mudadas, 16 linhas novas no glossário, 0 erros de forma no fim"},
  {n: "11", nome: "Balanço, lições, registros e commit", curto: "Balanço", quem: "c", st: "feita", dep: ["10"], est: 45, estTxt: "45 min", real: 5, realTxt: "~5 min", tok: "150–300 mil (previsto; não medido)", mod: "Opus 5.6", k: "opus", pq: "Nove partes, conferidas por script e na fonte; lição L151"},
  {n: "12", nome: "Aprovação de Walber", curto: "Aprovação", quem: "w", st: "feita", dep: ["11"], est: 30, estTxt: "~30 min de leitura, a critério dele", real: 10, realTxt: "~10 min: texto, termos e nomes aprovados (F132)", tok: "", mod: "", k: "", pq: "Dúvidas [?] seguem para a revisão futura (F28)"},
];
const FERRAMENTAS = [
  {nome: "Python 3.14 com PyMuPDF (.etapa0-deps)", tipo: "Programa", etapas: ["0", "1", "3", "4", "6", "7", "8", "9", "10"], quando: "Extração do TEI, imagens das páginas, contagens, geração", porque: "Copta só por script em UTF-8, nunca pelo terminal"},
  {nome: "thomas_gospel.xml, Dilley (01-fontes/copta-nag-hammadi/coptic-scriptorium-tome)", tipo: "Fonte", etapas: ["3", "4", "6", "7", "8", "9"], quando: "Texto-base, com lema e classe de cada palavra", porque: "Único copta digital livre do tratado (F112)"},
  {nome: "Brill, NHC II,2-7 vol. I, edição de Layton (01-fontes/copta-nag-hammadi)", tipo: "Fonte", etapas: ["1", "3", "4", "6", "7", "8", "9"], quando: "Conferência de cada página em imagem; colchetes; aparato; fragmentos gregos", porque: "O arquivo digital marca só parte das restaurações (F37)"},
  {nome: "Azevedo, A Simplified Coptic Dictionary, saídico (03-dicionarios)", tipo: "Fonte", etapas: ["4", "6", "7", "8", "9"], quando: "Todo termo do glossário e toda hesitação, aberto em imagem", porque: "Dicionário de copta saídico do projeto; OCR ilegível"},
  {nome: "Takla, boáirico (03-dicionarios)", tipo: "Fonte", etapas: ["4", "6", "7", "8", "9"], quando: "Só apoio", porque: "Outro dialeto"},
  {nome: "Nag Hammadi Library em inglês (02-apoio-ingles)", tipo: "Fonte", etapas: ["4", "6", "7", "8", "9"], quando: "Conferir omissões", porque: "Nunca origem do português"},
  {nome: "Gerador do leitor (ferramentas/leitura-fluida)", tipo: "Programa", etapas: ["4", "6", "7", "8", "9", "10"], quando: "Fim de cada lote", porque: "F45"},
  {nome: "Agentes (subagentes), um por vez", tipo: "Ferramenta do Claude", etapas: ["4", "6", "7", "8", "9"], quando: "Leitor independente de cada lote", porque: "L088; F109"},
  {nome: "plano-em-etapas", tipo: "Skill", etapas: ["2", "11"], quando: "Ao fim de cada etapa", porque: "Mantém este plano"},
];
const RECOMENDADAS = [
  {nome: "Coptic Dictionary Online (TLA e Coptic Scriptorium, CC-BY-SA)", tipo: "Avaliar depois", para: "Etapas 4 a 9", porque: "O Azevedo é pequeno e o OCR é ilegível; um dicionário digital de saídico com lemas iguais aos da fonte ajudaria a achar o verbete. Pede decisão de Walber e F14 antes de baixar.", como: "Perguntar se a página 32 mostrar verbetes faltando no Azevedo."},
];
const MUDANCAS = [
  {data: "24/12", tipo: "Decisão", quem: "Walber", oque: "F111 a F113: Evangelho de Tomé; download do copta de Dilley; página do códice como unidade", porque: "Pedido de escolher e traduzir um livro de Nag Hammadi", impacto: [{em: "Escopo", txt: "20 páginas, 4 lotes depois da página 32", sentido: ""}]},
  {data: "24/12", tipo: "Ferramenta", quem: "Claude", oque: "gerar.py do leitor aceita página em algarismos; gerar-html-tome.py faz a versão de estudo", porque: "O formato rolo só conhecia colunas em número romano", impacto: [{em: "Qualidade", tx: "Leitores dos outros cinco livros conferidos: saíram idênticos (L104)"}]},
  {data: "24/12", tipo: "Tempo", quem: "Claude", oque: "Lote 1 feito em cerca de 1 h, contra 5 h previstas", porque: "Tradução, notas e fichas montadas por script a partir de um texto só por página; dicionários abertos em lotes de páginas", impacto: [{em: "Tempo", txt: "As previsões dos lotes 2 a 4 ficam como estão até o segundo lote confirmar o ritmo", sentido: ""}]},
  {data: "24/12", tipo: "Tempo", quem: "Claude", oque: "Lote 2 feito em cerca de 50 min, contra 4 h 30 previstas; previsões dos lotes 3 e 4 reduzidas para 1 h 15 e 1 h", porque: "O segundo lote confirmou o ritmo do primeiro", impacto: [{em: "Tempo", txt: "Menos 5 h 45 no que falta", sentido: ""}]},
  {data: "24/12", tipo: "Tempo", quem: "Claude", oque: "Lote 3 feito em cerca de 1 h de trabalho, contra 1 h 15 prevista", porque: "O ritmo dos lotes 1 e 2 se manteve; o leitor independente trouxe mais propostas (30)", impacto: [{em: "Tempo", txt: "A previsão do lote 4 fica em 1 h", sentido: ""}]},
  {data: "25/12", tipo: "Tempo", quem: "Claude", oque: "Lote 4 feito em cerca de 40 min, contra 1 h prevista; o texto inteiro do tratado está em rascunho", porque: "Página final mais curta e scripts do lote 3 reaproveitados", impacto: [{em: "Tempo", txt: "As etapas 10 e 11 continuam com 45 min cada uma", sentido: ""}]},
  {data: "25/12", tipo: "Tempo", quem: "Claude", oque: "Conferência final feita em cerca de 15 min, contra 45 min previstos", porque: "Quase tudo por script; as páginas 48 a 51 já tinham sido comparadas com a imagem no lote 4", impacto: [{em: "Qualidade", txt: "Quatro linhas corrigidas e 16 linhas novas no glossário", sentido: ""}]}, {data: "25/12", tipo: "Tempo", quem: "Claude", oque: "Balanço feito em cerca de 5 min, contra 45 min previstos", porque: "Números e referências tirados por script dos dados das páginas", impacto: [{em: "Qualidade", txt: "Duas notas da página 32 e o registro de 49,20 corrigidos; o texto português não mudou", sentido: ""}]}, {data: "25/12", tipo: "Decisão", quem: "Walber", oque: "F132: Evangelho de Tomé aprovado, com os termos e os nomes", porque: "Resposta à pergunta da etapa 12", impacto: [{em: "Escopo", txt: "Plano encerrado; 14 dúvidas seguem abertas para a revisão futura (F28)", sentido: ""}]},
];
const LICOES = [
  {fase: "Fonte", data: "24/12", titulo: "Conferir a camada de texto antes de buscar fora", texto: "Os onze PDFs coptas têm 0 caracteres coptas na camada de texto (script); o catálogo já dizia que o OCR era ilegível, e a contagem confirmou para todos."},
  {fase: "Fonte", data: "24/12", titulo: "Numeração de linha da fonte digital se confere na imagem", texto: "Dilley numera a página 32 de 1 a 18; a imagem Brill mostra que o tratado começa na linha 10 do códice (linhas 1 a 3 do arquivo = 10 a 12). Nas páginas 33 a 51 o arquivo começa na linha 1."},
  {fase: "P. 32", data: "24/12", titulo: "Contar no arquivo antes de dizer o que a fonte marca (L136)", texto: "A primeira redação da F112 dizia que o TEI não marcava restaurações; a contagem achou 89 linhas marcadas (páginas 33 a 51). O leitor independente achou três notas com fonte errada; cada afirmação de nota aponta a página que a diz."},
  {fase: "33-37", data: "24/12", titulo: "Ler o leitor em texto corrido depois de gerar (L137)", texto: "Nome composto com uma glosa só (Simon Petros) pede linha própria na tabela de nomes; verbo com pronome não pode ficar partido por hífen no fim da linha."},
  {fase: "33-37", data: "24/12", titulo: "Glosa atribuída ao dicionário é a do dicionário", texto: "Hesitar, em 33,5, vinha do grego do fragmento, e não do Azevedo, que dá demorar, tardar. O leitor independente achou; o texto passou a não tardará."},
  {fase: "38-42", data: "24/12", titulo: "Listar por lema antes do leitor independente (L142)", texto: "Duas das quatro mudanças de texto eram a mesma palavra copta com outra palavra portuguesa. A lista por lema, com o português ao lado, acha isso antes do leitor. Proposta que cita gramática se confere no parágrafo citado e nos vizinhos."},
  {fase: "43-47", data: "24/12", titulo: "Procurar a palavra pela forma do outro dialeto (L144)", texto: "Em 46,10 a primeira versão seguia a correção de outros editores, poço. Layton explica a palavra do códice pela forma saídica e pela boáirica, e os dois dicionários da pasta registram essas formas como bebedouro."},
  {fase: "48-51", data: "25/12", titulo: "Desconfiar da frase que soa conhecida (L147)", texto: "Em 48,32 a análise citava porca, e o português saiu pérolas aos porcos, que é a frase de Mateus. O verbete aberto decide. Na imagem, conferir também se falta uma palavra inteira, como em 50,9."},
  {fase: "Conferência", data: "25/12", titulo: "Termo listado na página não está no glossário até o script conferir (L149)", texto: "Dezessete termos estavam nas listas das páginas e não tinham linha no glossário. Em 42,35 faltava o ponto final, porque a frase acaba no fim da página. As duas checagens agora estão no script."}, {fase: "Balanço", data: "25/12", titulo: "A resposta de Walber precisa chegar à nota que fazia a pergunta (L151)", texto: "Duas notas da página 32 ainda tratavam como abertas escolhas já aprovadas. E o que o balanço diz de um livro se confere abrindo o livro: dois enunciados escritos de memória estavam errados."},
];
// ======================================================================================
