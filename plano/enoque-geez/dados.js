// ============================ DADOS (troque só este bloco) ============================
// Plano de 1 Enoque em ge'ez (F90 a F92), projeto Escrituras, a partir do modelo C:/Users/walbe/.claude/modelos/plano-em-etapas.html.
// Campos explicados no LEIA-ME do modelo (C:/Users/walbe/.claude/modelos/LEIA-ME-plano-em-etapas.md).
const CONFIG = {
  kicker: "Projeto Escrituras · 1 Enoque em ge'ez (F90 a F92) · plano em etapas",
  titulo: "1 Enoque em ge'ez: Dillmann 1851",
  objetivo: {
    texto: "Traduzir direto do ge'ez, em rascunho conferido, o 1 Enoque completo, os 108 capítulos da edição de Dillmann (1851), único texto completo do livro, com notas de variante onde mudam o sentido, leitor e balanço.",
    pronto: [
      "Os 108 capítulos traduzidos pelo método do AGENTS.md (análise, Leslau com página, conferência palavra por palavra, leitor independente por lote), com o estilo do capítulo 1 aprovado por Walber",
      "Cada versículo com a numeração da margem de Dillmann; cada letra em dúvida conferida na imagem da edição (F37); as 97 diferenças entre as duas digitações resolvidas",
      "Variantes de Charles 1906, dos fragmentos gregos que ele imprime e dos rolos aramaicos de Qumran só em nota, quando mudam o sentido",
      "Glossário, REVISAO-PENDENTE, leitor do livro e estante gerados a cada lote; DIARIO, PROGRESSO, LICOES e balanço escritos; commit por lote",
    ],
  },
  escopo: {
    dentro: [
      "1 Enoque 1 a 108 no ge'ez de Dillmann 1851: texto digital de Jerabek e HaCohen, conferido nas imagens da edição (158 páginas PDF)",
      "Numeração dos versículos pela margem de Dillmann; a versão LET dá os números de 1 a 7, também conferidos",
      "Notas de variante com Charles 1906 (aparato, grego de Panópolis e de Sincelo, latim) e com os fragmentos aramaicos de Qumran, onde o sentido muda; 4Q201 (já traduzido) remetido nos capítulos 1 a 11",
      "Nomes e termos pelo GLOSSARIO.md, com as formas já fixadas em Jubileus (ge'ez) e em 4Q201 quando o nome é o mesmo; F11 a F13 e F58",
      "Leitor (F45) e estante gerados no fim de cada lote",
    ],
    fora: [
      "Livro dos Gigantes (F88, substituída pela F89): volta para a fila",
      "2 Enoque (eslavo) e 3 Enoque (hebraico): outras obras, sem fonte na pasta",
      "Tradução do grego ou do aramaico como texto próprio: os outros testemunhos ficam em nota (AGENTS.md, um manuscrito só)",
      "Edições críticas modernas (Knibb 1978, Nickelsburg): direitos reservados e fora da pasta",
      "Sistema de validação das dúvidas [?]: fica para o outro projeto (F28)",
    ],
  },
  tokens: "≈ 12 a 15 milhões",
  linhas: ["Principal", "Em paralelo"],
  notaTabela: "Modelo sugerido pela matriz canônica do vault (nota 11), sempre com a versão: Opus 5.5 no julgamento, Sonnet 5.5 na execução, Haiku 5.5 no que é mecânico e dá para conferir, Fable 5.2 como revisor independente. Desvio = real menos previsto.",
  econNota: "Propostas neste plano, 10/12/2026",
  otimizacoes: [
    {tag: "Qualidade", titulo: "Versículos antes da tradução", texto: "Numerar os 108 capítulos pela margem de Dillmann numa etapa só, com contagem por capítulo comparada à de Charles, antes do primeiro lote: a unidade de trabalho fica fixa."},
    {tag: "Tokens", titulo: "Uma sessão nova por parte do livro", texto: "Vigilantes, Parábolas, Livro astronômico, Sonhos e Epístola começam cada um numa sessão nova, pelo CATALOGO.md (seção 11), pelas F90 a F92, pelo GLOSSARIO.md e por este plano."},
    {tag: "Qualidade", titulo: "Leitor independente em cada lote", texto: "Cada lote é relido por um leitor sem a conversa (Fable 5.2), que só escreve propostas com página e linha; cada proposta é conferida contra o ge'ez antes de entrar (L088, L098, L103)."},
    {tag: "Tempo", titulo: "Reaproveitar Jubileus", texto: "Ge'ez, Leslau, formas dos nomes (F58), gerador do estudo e o roteiro dos lotes já existem; o capítulo 1 parte desse formato."},
  ],
  rodape: "Estimativas de ordem de grandeza, tiradas da tradução de Jubileus em ge'ez (07 a 09/12/2026, 1307 versículos em lotes de cinco capítulos) e de 4Q201 (10/12/2026). A etapa 3 contou 1060 versículos pela margem de Dillmann. O tempo real vem dos horários dos arquivos e da conversa. Versão em Markdown: PLANO-ENOQUE-GEEZ.md na pasta do projeto.",
};
const TAREFAS = [
  {n: "0", nome: "Livro escolhido por Walber (F88 a F90)", curto: "Escolha", quem: "b", st: "feita", est: 0, estTxt: "sem previsão", real: 10, realTxt: "~10 min (três perguntas e a troca do Livro dos Gigantes)", tok: "não medido", mod: "Opus 5.5 (feito)", k: "opus", pq: "Uma pergunta por vez, com recomendação; respostas nas F88, F89 e F90"},
  {n: "1", nome: "Fontes baixadas e comparadas: Dillmann digital (HaCohen e LET), Dillmann e Charles em imagem (F91, F92)", curto: "Fontes", quem: "c", st: "feita", dep: ["0"], est: 0, estTxt: "sem previsão", real: 40, realTxt: "~40 min, aproximado", tok: "~200 mil", mod: "Opus 5.5 (feito)", k: "opus", pq: "Downloads autorizados um a um; 88.288 letras ge'ez; LET numera só 1 a 7; 97 diferenças de letra entre as duas digitações"},
  {n: "2", nome: "Plano em etapas", curto: "Plano", quem: "c", st: "feita", dep: ["1"], est: 20, estTxt: "20 min", real: 20, realTxt: "~20 min, aproximado", tok: "60–100 mil", mod: "Opus 5.5 (feito)", k: "sonnet", pq: "Modelo pronto; só dados"},
  {n: "3", nome: "Numerar os versículos pela margem de Dillmann e preparar o arquivo de trabalho, um versículo por linha", curto: "Versículos", quem: "c", st: "feita", dep: ["2"], est: 150, estTxt: "2 h 30", real: 75, realTxt: "~1 h 15, aproximado", tok: "0,6–1 mi", mod: "Sonnet 5.5 (feito)", k: "sonnet", pq: "1060 versículos em 108 capítulos, em _trabalho/fonte, um por linha; a junção reproduz HaCohen letra por letra; 28 cortes e 4 cabeçalhos fixados na imagem; nenhuma margem ilegível; Charles tem o mesmo total, com contagem diferente nos capítulos 6 e 28; a LET divide de outro modo em 21 das 41 marcas"},
  {n: "4", nome: "Conferir na imagem de Dillmann as 97 diferenças entre HaCohen e a LET", curto: "97 dif.", quem: "c", st: "feita", dep: ["2"], linha: 1, est: 45, estTxt: "45 min", real: 75, realTxt: "~1 h 15, aproximado", tok: "150–250 mil", mod: "Opus 5.5 (feito)", k: "sonnet", pq: "85 casos com a LET (30 negações ኢ), 10 com HaCohen, 1 com nenhuma (52:2), 1 dúvida (82:18); erros comuns às duas achados de passagem; registro em _trabalho/diferencas"},
  {n: "5", nome: "Capítulo 1: análise, Leslau, tradução, conferência palavra por palavra, variantes e 4Q201 em nota", curto: "Cap. 1", quem: "c", st: "feita", dep: ["3", "4"], est: 60, estTxt: "1 h", real: 55, realTxt: "~55 min, aproximado", tok: "200–350 mil", mod: "Opus 5.5", k: "opus", pq: "Primeiro capítulo do livro: fixa o formato que Walber vai aprovar"},
  {n: "6", nome: "Walber ajusta o estilo do capítulo 1", curto: "Estilo", quem: "w", st: "feita", real: 5, realTxt: "~5 min (F94: estilo aprovado)", dep: ["5"], est: 15, estTxt: "15 min", tok: "~10 mil", mod: "", k: "", pq: "Parada do AGENTS.md no primeiro capítulo de cada livro"},
  {n: "7", nome: "Livro dos Vigilantes, capítulos 2 a 36, em sete lotes, com leitor independente e leitor do livro por lote", curto: "2-36", quem: "c", st: "feita", dep: ["6"], est: 300, estTxt: "5 h", real: 300, realTxt: "~5 h, aproximado (10/12 21:56 a 23:44 e 11/12 06:30 a 09:35)", tok: "não medido", mod: "Opus 5.5 (feito; Fable 5.2 no leitor)", k: "opus", pq: "238 versículos em 35 capítulos, sete lotes com commit (82cd88f a 0e4fe1c); leitor independente em todos; 45 trocas F37 (X03 a X47); 31 marcas [?] no livro, todas em REVISAO-PENDENTE"},
  {n: "8", nome: "Livro das Parábolas, capítulos 37 a 71, em sete lotes", curto: "37-71", quem: "c", st: "feita", dep: ["7"], est: 300, estTxt: "5 h", real: 600, realTxt: "~10 h, aproximado (11/12 09:42 a 23:30, menos a pausa do limite de uso)", tok: "não medido", mod: "Opus 5.5 (feito; Fable 5.2 no leitor)", k: "opus", pq: "295 versículos em enoque-37.md a enoque-71.md, sete lotes com commit (83c94aa a d5721fe), leitor independente em todos, 35 trocas F37 (X48 a X82), 21 marcas [?] em REVISAO-PENDENTE; títulos decididos por Walber em F95 a F98", sessao: "Sessão nova para esta parte"},
  {n: "9", nome: "Livro astronômico, capítulos 72 a 82, em três lotes", curto: "72-82", quem: "c", st: "proxima", dep: ["8"], est: 150, estTxt: "2 h 30", tok: "1–1,5 mi", mod: "Opus 5.5 (Fable 5.2 no leitor)", k: "opus", pq: "Termos técnicos de calendário; o aramaico de 4Q208 a 4Q211 é bem diferente e fica só em nota", sessao: "Sessão nova para esta parte"},
  {n: "10", nome: "Livro dos Sonhos, capítulos 83 a 90, em dois lotes", curto: "83-90", quem: "c", st: "", dep: ["9"], est: 150, estTxt: "2 h 30", tok: "1–1,5 mi", mod: "Opus 5.5 (Fable 5.2 no leitor)", k: "opus", pq: "O capítulo 89 é o mais longo do livro (a alegoria dos animais)", sessao: "Sessão nova para esta parte"},
  {n: "11", nome: "Epístola de Enoque e final, capítulos 91 a 108, em quatro lotes", curto: "91-108", quem: "c", st: "", dep: ["10"], est: 180, estTxt: "3 h", tok: "1,5–2 mi", mod: "Opus 5.5 (Fable 5.2 no leitor)", k: "opus", pq: "Inclui o Apocalipse das Semanas (93; 91:11-17); o fragmento latino de 106 em Charles e o aramaico de 4Q204 e 4Q212, só em nota", sessao: "Sessão nova para esta parte"},
  {n: "12", nome: "Conferência final do livro: regras de forma (F11, F13, F58) por script, correspondência entre dados, Markdown, estudo e leitor", curto: "Conferência", quem: "c", st: "", dep: ["11"], est: 45, estTxt: "45 min", tok: "150–250 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "L097: regra fixada no começo precisa ser conferida no livro inteiro"},
  {n: "13", nome: "Balanço, lições, registros e commit", curto: "Balanço", quem: "c", st: "", dep: ["12"], est: 45, estTxt: "45 min", tok: "100–200 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "F21: balanco.md na pasta do material, pela relação de LICOES.md"},
  {n: "14", nome: "Aprovação de Walber", curto: "Aprovação", quem: "w", st: "", dep: ["13"], est: 30, estTxt: "~30 min de leitura, a critério dele", tok: "", mod: "", k: "", pq: "Ler o leitor ou o HTML de estudo e aprovar ou mandar ajustes; dúvidas [?] e nomes seguem para a revisão futura (F28)"},
];
const FERRAMENTAS = [
  {nome: "Python 3.14 com PyMuPDF (.etapa0-deps)", tipo: "Programa", etapas: ["1", "3", "4", "5", "7", "8", "9", "10", "11", "12"], quando: "Extração, imagens das páginas, contagens, geração", porque: "Ge'ez só por script em UTF-8, nunca pelo terminal"},
  {nome: "Dillmann 1851 em imagem e texto digital (01-fontes/geez-enoque)", tipo: "Fonte", etapas: ["3", "4", "5", "7", "8", "9", "10", "11"], quando: "Texto-base, numeração dos versículos e conferência de cada letra", porque: "Imagem aberta e página citada (AGENTS.md, F37)"},
  {nome: "Charles 1906 em imagem (01-fontes/geez-enoque)", tipo: "Fonte", etapas: ["3", "5", "7", "8", "9", "10", "11"], quando: "Variantes dos manuscritos etíopes e fragmentos grego e latino", porque: "Só diferenças que mudam o sentido, em nota"},
  {nome: "Dillmann, Lexicon linguae aethiopicae, 1865 (03-dicionarios), baixado pela F93", tipo: "Fonte", etapas: ["5", "7", "8", "9", "10", "11"], quando: "Ao lado do Leslau, citado por coluna e página PDF", porque: "Dicionário clássico do ge'ez, com o uso da palavra"},
  {nome: "Leslau 1987 (01-fontes/jubileus-diversos)", tipo: "Fonte", etapas: ["5", "7", "8", "9", "10", "11"], quando: "Todo termo do glossário e toda hesitação", porque: "Dicionário de ge'ez do projeto, já usado em Jubileus"},
  {nome: "Study Edition e Milik (01-fontes/mar-morto)", tipo: "Fonte", etapas: ["5", "7", "9", "10", "11"], quando: "Paralelos aramaicos", porque: "Só letra conservada conta (L102)"},
  {nome: "Gerador do leitor (ferramentas/leitura-fluida) e gerar-html de Jubileus como base", tipo: "Programa", etapas: ["5", "7", "8", "9", "10", "11", "12"], quando: "Fim de cada lote", porque: "F45: Markdown, HTML e leitor saem dos dados"},
  {nome: "Agentes (subagentes)", tipo: "Ferramenta do Claude", etapas: ["7", "8", "9", "10", "11"], quando: "Leitor independente de cada lote", porque: "Outro modelo, sem a conversa de quem traduziu"},
  {nome: "plano-em-etapas", tipo: "Skill", etapas: ["2", "13"], quando: "Ao fim de cada etapa", porque: "Mantém este plano"},
];
const RECOMENDADAS = [
  {nome: "Nada mais a instalar", tipo: "Avaliado", para: "Todo o plano", porque: "Python, PyMuPDF, as fontes, o Leslau e as skills já estão nesta máquina.", como: "Nada a fazer."},
];
const MUDANCAS = [
  {data: "11/12", tipo: "Decisão", quem: "Walber", oque: "F95 a F98: Filho do Homem para ወልደ ሰብእ, ብእሲ e እጓለ እመሕያው; Filho da Mulher em 62:5; filho do homem em minúsculas em 60:10", porque: "Perguntas da etapa 8, uma por vez", impacto: [{em: "Qualidade", txt: "título fixo no livro; notas de lotes prontos refeitas", sentido: ""}]},
  {data: "10/12", tipo: "Ferramenta", quem: "Walber", oque: "F93: Lexicon linguae aethiopicae de Dillmann (1865) baixado para 03-dicionarios", porque: "Recomendação do plano", impacto: [{em: "Qualidade", txt: "segundo dicionário de ge'ez nas etapas de tradução", sentido: ""}]},
  {data: "10/12", tipo: "Escopo", quem: "Walber", oque: "F89: troca do Livro dos Gigantes por 1 Enoque antigo e completo; F90, ge'ez", porque: "Pedido de Walber durante o levantamento dos Gigantes", impacto: [{em: "Escopo", txt: "livro inteiro, 108 capítulos, em vez de fragmentos", sentido: ""}]},
  {data: "10/12", tipo: "Fonte", quem: "Walber", oque: "F92: versão LET baixada para a numeração dos versículos", porque: "A transcrição de HaCohen não tem números de versículo", impacto: [{em: "Tempo", txt: "a LET só numera 1 a 7; os capítulos 8 a 108 ficam para a etapa 3, pela margem de Dillmann", sentido: ""}]},
];
const LICOES = [
  {fase: "37-71", data: "11/12", titulo: "Verbo fixado no glossário também deriva entre lotes", texto: "Nos capítulos 54, 64 e 67 a 69 de 1 Enoque em ge'ez, አስሐተ saiu como desencaminhar, quando o glossário fixa fazer errar desde 19:1; o mesmo aconteceu com አማሰነ (destruir por corromper, 69:27) e com አምነ sem objeto (crer por confessar, 69:24). Os nomes estavam todos conferidos; os verbos não. L112."},
  {fase: "37-71", data: "11/12", titulo: "O ge'ez citado nas notas se confere contra a fonte por script", texto: "No lote 7 da etapa 8 (1 Enoque 67 a 71), um script comparou cada palavra ge'ez das notas com a fonte de trabalho do capítulo e achou cerca de 50 citações com ወ faltando ou letra trocada (ይኬይዱ por ይከይዱ, ወሖረ por ወየሐውር). A tradução estava certa; as citações tinham sido escritas de memória. L113."},
  {fase: "37-71", data: "11/12", titulo: "Título com várias formas se pergunta cedo, uma forma por vez", texto: "O Livro das Parábolas chama a figura de ወልደ ፡ ሰብእ, ወልደ ፡ ብእሲ, ወልደ ፡ እጓለ ፡ እመሕያው e, em 62:5, ወልደ ፡ ብእሲት. Walber decidiu em quatro perguntas (F95 a F98), e cada resposta mudou notas de lotes já prontos (60:10, 62:5, 69:29, 71:14). L114."},
  {fase: "37-71", data: "11/12", titulo: "Lema do aparato leva a posição que o aparato dá", texto: "Nos lotes 6 e 7 da etapa 8, o leitor independente achou lemas que o aparato de Dillmann marca como o primeiro ou o segundo (priore, posterius) e que a nota dava sem posição (62:4, 63:3, 65:6, 70:3), e um numeral lido errado (71:6, A ፩ e não ፸). L115."},
  {fase: "2-36", data: "11/12", titulo: "Letra parecida se decide na mesma página", texto: "Ampliadas de 9x a 16x e comparadas com outra ocorrência na mesma página, ኈ e ኍ (33:3), ፎ e ፈ (33:4) e ፅ e ፀ se separaram; ራ e ሬ (32:4 ጽራእ) não, e a forma recebida ficou (F37). L106.", mudou: "Antes de propor troca, achar na página uma ocorrência certa de cada letra."},
  {fase: "2-36", data: "11/12", titulo: "HaCohen parte palavras com ፡", texto: "A conferência palavra por palavra achou separadores falsos ou deslocados que a comparação HaCohen x LET não mostrou (X36 a X38, X41, X46, X47). L107."},
  {fase: "2-36", data: "11/12", titulo: "Leslau pela camada de texto, citado pela imagem", texto: "O sentido inglês entre aspas acha a página no OCR do Leslau; cada verbete foi aberto em imagem antes de citar (PDF = página + 52). L108."},
  {fase: "2-36", data: "11/12", titulo: "O leitor acha ወ caído, número e lema", texto: "Nos sete lotes o leitor independente apontou e faltando, singulares traduzidos como plural (33:3), sufixos antecipados e lemas ou siglas do aparato mal copiados. L109."},
  {fase: "Cap. 1", data: "10/12", titulo: "Variante do aparato se lê ampliada", texto: "No capítulo 1 a nota dizia que a variante ADE de 1:2 era igual ao impresso; o leitor independente viu, e a imagem a 6x confirmou, que a última letra é ኡ (plural), não እ. Outra transcrição comum (1:9 ኵሎ, impresso ኵሉ) mudou a análise de objeto para sujeito ou objeto.", mudou: "Cada forma do aparato que parecer igual ao texto é ampliada antes da nota; o caso gramatical das formas trocadas pela F37 é revisto na análise."},
  {fase: "Versículos", data: "10/12", titulo: "Numerar pela imagem com prova por script", texto: "Os 1060 cortes saíram de um alinhamento entre as palavras impressas e as de HaCohen, cada um visto em mosaico; 28 cortes e 4 cabeçalhos foram fixados à mão. A lista dos versículos que não terminam em ። ainda achou um corte adiantado (93:13). A contagem de Charles pelo OCR só guiou: a imagem decidiu (L105).", mudou: "Mapa de cortes e correções ficam em arquivo; a junção é conferida contra a fonte por script."},
  {fase: "Fontes", data: "10/12", titulo: "Duas transcrições que concordam não provam a leitura", texto: "Na etapa 4, ao conferir as 97 diferenças, apareceram erros comuns a HaCohen e LET (40:2 ርኢኢኩ, impresso ርኢኩ), que a comparação não acusa. Cada capítulo continua a ser lido contra a imagem de Dillmann antes da tradução."},
  {fase: "Fontes", data: "10/12", titulo: "Conferir a fonte antes de contar com ela", texto: "A LET parecia trazer a numeração dos versículos; só os capítulos 1 a 7 têm números, e a divisão nem sempre é a da margem de Dillmann (etapa 3: 20 de 41 marcas coincidem). A comparação também mostrou 97 diferenças de letra entre duas digitações do mesmo Jerabek.", mudou: "A numeração vira etapa própria (3), pela margem de Dillmann, e as 97 diferenças, outra (4)."},
];
// ======================================================================================
