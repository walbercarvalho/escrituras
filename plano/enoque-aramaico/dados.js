// ============================ DADOS (troque só este bloco) ============================
// Plano de 1 Enoque aramaico, testemunho 4Q201 (F83, F84), projeto Escrituras, a partir do modelo C:/Users/walbe/.claude/modelos/plano-em-etapas.html.
// Campos explicados no LEIA-ME do modelo (C:/Users/walbe/.claude/modelos/LEIA-ME-plano-em-etapas.md).
const CONFIG = {
  kicker: "Projeto Escrituras · 1 Enoque aramaico (F83, F84) · plano em etapas",
  titulo: "1 Enoque aramaico: 4Q201",
  objetivo: {
    texto: "Traduzir direto do aramaico, em rascunho conferido, o testemunho 4Q201 (Enoque a), a cópia mais antiga do livro em Qumran: seis colunas com os capítulos 1 a 11 de 1 Enoque, os Vigilantes que Jubileus retoma, com notas de variante dos paralelos 4Q202 e 4Q204, leitor e balanço.",
    pronto: [
      "As seis colunas de 4Q201 traduzidas pelo método do AGENTS.md (análise, Jastrow com página, conferência palavra por palavra, leitor independente), com o estilo da coluna i aprovado por Walber",
      "Reconstruções do editor entre colchetes, com nota; letra conservada conferida na transcrição diplomática de Milik; paralelos de 4Q202 e 4Q204 só em nota",
      "Glossário, REVISAO-PENDENTE, leitor do livro e estante gerados; DIARIO, PROGRESSO, LICOES e balanço escritos; commit por lote",
    ],
  },
  escopo: {
    dentro: [
      "4Q201 colunas i a vi, texto da Study Edition (p.398-405 / PDF423-430), conferido nas imagens da edição e de Milik (p.139-163, 340-343, pranchas I-V)",
      "Notas de variante com 4Q202 (ii, iii, iv) e 4Q204 (i, ii), onde mudam o sentido",
      "Nomes dos Vigilantes e demais termos pelo GLOSSARIO.md, com as formas já fixadas em 1QapGen e Jubileus quando o original for o mesmo",
      "Leitor (F45) e estante gerados no fim do lote",
    ],
    fora: [
      "Os outros testemunhos como textos próprios (4Q202, 4Q204 a 4Q207, 4Q212, 4Q208 a 4Q211): cada um depende de nova escolha de Walber",
      "1 Enoque completo em ge'ez e os fragmentos gregos: não estão na pasta (F15); sem eles, as notas de variante ficam nos paralelos aramaicos",
      "Livro dos Gigantes (4Q203, opção H da FILA): outra obra",
      "Completar lacunas ou misturar leituras de testemunhos no corpo do texto",
      "Sistema de validação das dúvidas [?]: fica para o outro projeto (F28)",
    ],
  },
  tokens: "≈ 1,5 milhão",
  linhas: ["Principal", "Em paralelo"],
  notaTabela: "Modelo sugerido pela matriz canônica do vault (nota 11), sempre com a versão: Opus 5.5 no julgamento, Sonnet 5.5 na execução, Haiku 5.5 no que é mecânico e dá para conferir, Fable 5.2 como revisor independente. Desvio = real menos previsto.",
  econNota: "Propostas neste plano, 10/12/2026",
  otimizacoes: [
    {tag: "Qualidade", titulo: "Transcrição diplomática antes de traduzir", texto: "Milik p.340-343 mostra só o que está no couro; marca de saída o que é letra conservada e o que é reconstrução, antes da análise."},
    {tag: "Tokens", titulo: "Sessão nova para a tradução", texto: "Esta sessão já carrega o levantamento; a tradução começa numa sessão nova, pelo CATALOGO.md (seção 10), pela F84 e por este plano."},
    {tag: "Qualidade", titulo: "Leitor independente noutro modelo", texto: "O lote ii-vi é relido por um leitor sem a conversa (F52, L088, L098); cada proposta conferida contra o aramaico antes de entrar."},
  ],
  rodape: "Estimativas de ordem de grandeza, tiradas da tradução e da revisão do Gênesis Apócrifo (06 a 10/12/2026), também aramaico de Qumran com Jastrow. O tempo real vem dos horários dos arquivos e da conversa. Versão em Markdown: PLANO-ENOQUE-ARAMAICO.md na pasta do projeto.",
};
const TAREFAS = [
  {n: "0", nome: "Livro e testemunho escolhidos por Walber (F83, F84)", curto: "Escolha", quem: "b", st: "feita", est: 0, estTxt: "sem previsão", real: 5, realTxt: "~5 min (duas perguntas)", tok: "não medido", mod: "Opus 5.5 (feito)", k: "opus", pq: "Uma pergunta por vez, com recomendação; respostas na F83 e na F84"},
  {n: "1", nome: "Levantamento dos 11 testemunhos com páginas e conferência do Jastrow", curto: "Levantamento", quem: "c", st: "feita", dep: ["0"], est: 60, estTxt: "1 h", real: 60, realTxt: "~1 h, aproximado", tok: "~250 mil", mod: "Opus 5.5 (feito)", k: "opus", pq: "Study Edition p.398-445 e aberturas de Milik abertas em imagem; letras conservadas contadas por script; CATALOGO.md seção 10"},
  {n: "2", nome: "Plano em etapas", curto: "Plano", quem: "c", st: "feita", dep: ["1"], est: 20, estTxt: "20 min", real: 20, realTxt: "~20 min, aproximado", tok: "50–80 mil", mod: "Opus 5.5 (feito)", k: "sonnet", pq: "Modelo pronto; só dados"},
  {n: "3", nome: "Preparar a fonte: 4Q201 i-vi em arquivo de trabalho, linha a linha, com o conservado marcado pela transcrição diplomática de Milik", curto: "Fonte", quem: "c", st: "feita", dep: ["2"], est: 45, estTxt: "45 min", real: 40, realTxt: "~40 min, aproximado", tok: "150–250 mil", mod: "Sonnet 5.5 (feito com Opus 5.5)", k: "sonnet", pq: "Extração por script e conferência contra a imagem (L003); a ordem das linhas sai embaralhada do PDF", sessao: "Sessão nova com Opus 5.5 a partir daqui: começa pelo CATALOGO.md seção 10, F84 e este plano"},
  {n: "4", nome: "Coluna i: análise, Jastrow, tradução, conferência palavra por palavra, comparação com o apoio", curto: "Col. i", quem: "c", st: "feita", real: 90, realTxt: "~1 h 30, aproximado", dep: ["3"], est: 60, estTxt: "1 h", tok: "200–350 mil", mod: "Opus 5.5", k: "opus", pq: "Primeira unidade do livro: julgamento em cada escolha; só 8 linhas com texto, quase tudo reconstruído"},
  {n: "5", nome: "Walber ajusta o estilo da coluna i", curto: "Estilo", quem: "w", st: "feita", real: 10, realTxt: "~10 min, aprovado sem ajuste (F86)", dep: ["4"], est: 15, estTxt: "15 min", tok: "~10 mil", mod: "", k: "", pq: "Parada do AGENTS.md no primeiro capítulo de cada livro"},
  {n: "6", nome: "Lote ii-vi: análise, Jastrow, tradução e conferência das cinco colunas", curto: "ii-vi", quem: "c", st: "feita", real: 40, realTxt: "~40 min, aproximado (três consulentes do Jastrow em paralelo)", dep: ["5"], est: 180, estTxt: "3 h", tok: "0,8–1,2 milhão (gasto ~1 milhão com os subagentes, aprox.)", mod: "Opus 5.5", k: "opus", pq: "Colunas ii e iii são as mais longas (17 e 21 linhas com texto); nomes dos Vigilantes em iii e iv"},
  {n: "7", nome: "Leitor independente do lote, com propostas conferidas antes de entrar", curto: "Revisor", quem: "c", st: "feita", real: 15, realTxt: "~15 min, aproximado; 18 propostas, 18 aplicadas", dep: ["6"], est: 40, estTxt: "40 min", tok: "200–400 mil", mod: "Fable 5.2 no leitor, Opus 5.5 na conferência", k: "fable", pq: "F52, passo 8 do método; L088 e L098"},
  {n: "8", nome: "Notas de variante com 4Q202 e 4Q204", curto: "Variantes", quem: "c", st: "feita", real: 20, realTxt: "~20 min, aproximado; 13 diferenças, 24 restaurações confirmadas", dep: ["6"], linha: 1, est: 45, estTxt: "45 min", tok: "150–250 mil", mod: "Opus 5.5", k: "opus", pq: "Só diferenças que mudam o sentido; sem misturar leituras no corpo do texto"},
  {n: "9", nome: "Glossário, tabela de nomes, leitor do livro e estante", curto: "Livro", quem: "c", st: "feita", real: 20, realTxt: "~20 min, aproximado (feito com Opus 5.5)", dep: ["7", "8"], est: 30, estTxt: "30 min", tok: "60–100 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "F45: o leitor entra no mesmo commit do lote"},
  {n: "10", nome: "Balanço, lições, registros e commit", curto: "Registro", quem: "c", st: "feita", real: 20, realTxt: "~20 min, aproximado (feito com Opus 5.5)", dep: ["9"], est: 30, estTxt: "30 min", tok: "80–150 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "F21: balanco.md na pasta do material, LICOES.md, PROGRESSO.md, DIARIO.md"},
  {n: "11", nome: "Aprovação de Walber", curto: "Aprovação", quem: "w", st: "feita", real: 1, realTxt: "~1 min: aprovado por múltipla escolha (F87)", dep: ["10"], est: 30, estTxt: "~30 min de leitura, a critério dele", tok: "", mod: "", k: "", pq: "Ler o leitor ou o HTML de estudo e aprovar ou mandar ajustes; as [?] seguem para o outro projeto (F28)"},
];
const FERRAMENTAS = [
  {nome: "Python 3.14 com PyMuPDF (.etapa0-deps)", tipo: "Programa", etapas: ["1", "3", "4", "6", "8", "9"], quando: "Extração, imagens das páginas, contagens, geração", porque: "Aramaico só por script em UTF-8, nunca pelo terminal"},
  {nome: "Study Edition e Milik (PDF em 01-fontes/mar-morto)", tipo: "Fonte", etapas: ["1", "3", "4", "6", "7", "8"], quando: "Texto-base, imagens, transcrição diplomática e pranchas", porque: "Imagem aberta e página citada (AGENTS.md)"},
  {nome: "Jastrow I-II (03-dicionarios)", tipo: "Fonte", etapas: ["4", "6", "7"], quando: "Todo termo do glossário e toda hesitação", porque: "Dicionário de aramaico do projeto; o corpus é outro, então conferir o uso em Qumran"},
  {nome: "Glossário aramaico-grego-etíope de Milik (p.367-407)", tipo: "Fonte", etapas: ["4", "6"], quando: "Apoio ao Jastrow nas palavras de Enoque", porque: "Liga cada palavra aramaica ao grego e ao etíope do mesmo passo"},
  {nome: "Gerador do leitor (ferramentas/leitura-fluida) e gerar-html-1qapgen.py como base", tipo: "Programa", etapas: ["9"], quando: "Fim do lote", porque: "Markdown, HTML e leitor saem dos dados"},
  {nome: "Agentes (subagentes)", tipo: "Ferramenta do Claude", etapas: ["7"], quando: "Leitor independente", porque: "Outro modelo, sem a conversa de quem traduziu"},
  {nome: "plano-em-etapas", tipo: "Skill", etapas: ["2", "10"], quando: "Ao fim de cada etapa", porque: "Mantém este plano"},
];
const RECOMENDADAS = [
  {nome: "Nada novo a instalar", tipo: "Avaliado", para: "Todo o plano", porque: "Python, PyMuPDF, as fontes, o Jastrow e as skills já estão nesta máquina.", como: "Nada a fazer."},
  {nome: "1 Enoque em ge'ez e o grego (Panópolis, Sincelo)", tipo: "Fonte possível", para: "Notas de variante além dos paralelos aramaicos", porque: "Milik compara com eles em cada linha; sem o original na pasta, a F15 não deixa usar o inglês.", como: "Só com pedido a Walber pela F14 e F25; não é necessário para traduzir 4Q201."},
];
const MUDANCAS = [
  {data: "10/12", tipo: "Aprovação", quem: "Walber", oque: "F87: rascunho de 4Q201 aprovado; etapa 11 e plano fechados", porque: "Resposta à pergunta sobre o \"siga em frente\" depois do balanço", impacto: [{em: "Escopo", txt: "dúvidas [?] e nomes seguem abertos para a revisão futura (F28)", sentido: ""}]},
  {data: "10/12", tipo: "Escopo", quem: "Walber", oque: "F85: as peças de 4Q201 vi lidas por Milik como 12:4-6 entram em nota da coluna vi, com [?]", porque: "Identificação incerta pelo próprio Milik e aramaico só na imagem dele", impacto: [{em: "Tempo", txt: "alguns minutos a mais na coluna vi", sentido: ""}, {em: "Escopo", txt: "duas peças a mais, só em nota", sentido: ""}]},
];
const LICOES = [
  {fase: "Balanço", data: "10/12", titulo: "Conferir arquivos por script", texto: "Os 78 registros e as 50 notas foram conferidos por script entre dados, Markdown, versão de estudo e leitor: nenhuma divergência. As lições do livro entraram em LICOES.md como L100 a L104.", mudou: "Fechar cada livro com a verificação de correspondência e o SHA-256 das fontes no mesmo arquivo."},
  {fase: "Livro", data: "10/12", titulo: "Romano minúsculo", texto: "O gerador do leitor esperava colunas em romano maiúsculo; 4Q201 numera i a vi. Uma linha resolveu, e os leitores de Jubileus, 1QS e 1QapGen saíram idênticos.", mudou: "A cada livro novo, conferir que os outros leitores não mudam."},
  {fase: "Variantes", data: "10/12", titulo: "Paralelo restaurado não prova", texto: "Muitas palavras de 4Q202 e 4Q204 estão restauradas a partir do próprio 4Q201. Só a letra fora de colchetes nos dois rolos contou: treze diferenças e vinte e quatro restaurações confirmadas. A faixa de versos de 4Q202 iv, prevista no plano, não cruzava com 4Q201.", mudou: "Tirar a faixa de cada paralelo do cabeçalho da edição e guardar o script de extração junto do material."},
  {fase: "ii-vi", data: "10/12", titulo: "Letras acima da linha saem fora do lugar", texto: "A extração caractere a caractere pôs em outra posição ou outra linha cinco letras ou palavras escritas acima da linha e o vacat da coluna v. Todas foram achadas e recolocadas pela imagem da Study Edition e pela diplomática de Milik.", mudou: "Conferir na imagem cada inserção acima da linha e cada vacat antes de traduzir; ‹ › marca no texto o que o copista escreveu acima da linha."},
  {fase: "ii-vi", data: "10/12", titulo: "O verbete muda o português", texto: "Três consulentes do Jastrow em paralelo, com imagem obrigatória, cobriram cerca de 100 verbetes em 20 minutos. Nove escolhas mudaram: אדיק é examinar, não olhar para baixo; o Ithpeel de רמי é lançar-se; o de חטא é ser tentado; המס é outra palavra.", mudou: "Ler o verbete antes de fechar a linha; quando o dicionário não sustenta o sentido do contexto, [?] e REVISAO-PENDENTE."},
  {fase: "Revisor", data: "10/12", titulo: "O leitor acha páginas e desigualdades", texto: "O leitor independente (Fable 5.2) fez 18 propostas: páginas de Milik erradas nas colunas iv-vi, a mesma forma tratada de dois modos (ד[ן, לכן, קלה) e o ק[ de Milik em iv,5 lido como קלה em vez de ק[צת. Todas conferidas e aplicadas.", mudou: "Conferir a página na camada de texto do PDF antes de citar; procurar no lote a mesma forma antes de fixar colchete ou sentido."},
  {fase: "Fonte", data: "10/12", titulo: "Extrair caractere a caractere, não palavra a palavra", texto: "A extração por palavras inverte a ordem e os colchetes nas linhas aramaicas da Study Edition. Ordenar os caracteres da direita para a esquerda e espelhar os colchetes deu as seis colunas na ordem certa, conferidas na imagem da coluna i.", mudou: "Script reaproveitável para 4Q202 e 4Q204 nas notas de variante."},
  {fase: "Col. i", data: "10/12", titulo: "Study Edition e Milik não leem igual", texto: "Em i,6 a Study Edition imprime גבור e a transcrição diplomática de Milik גברו. Milik também marca letras danificadas que a Study Edition não marca. A diplomática de Milik mostra o que está no couro.", mudou: "Conferir cada linha nas duas edições; diferença vai para nota pela F37, sem troca."},
  {fase: "Levantamento", data: "10/12", titulo: "A Study Edition não traz todas as peças de Milik", texto: "4Q201 vi com 12:4-6, 4Q204 vii, 4Q206 xx-xxi e 4Q212 i só existem em Milik, cujo aramaico precisa ser lido na imagem. A Study Edition cita as páginas de Milik de cada manuscrito; o deslocamento de página foi conferido nas aberturas.", mudou: "Na etapa 3, decidir com Walber se 4Q201 vi 12:4-6, de identificação incerta segundo o próprio Milik (p.163), entra em nota ou fica fora."},
  {fase: "Levantamento", data: "10/12", titulo: "Contar antes de anunciar", texto: "A pergunta da F84 disse 11 unidades para 4Q204; a contagem da Study Edition dá 10 (7 colunas e 3 fragmentos). Não mudou a escolha.", mudou: "L099 de novo: números da pergunta saem do mesmo script da tabela."},
];
// ======================================================================================
