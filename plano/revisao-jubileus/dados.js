// ============================ DADOS (troque só este bloco) ============================
// Plano da revisão de Jubileus (F49), projeto Escrituras, a partir do modelo C:/Users/walbe/.claude/modelos/plano-em-etapas.html.
// Campos explicados no LEIA-ME do modelo (C:/Users/walbe/.claude/modelos/LEIA-ME-plano-em-etapas.md).
const CONFIG = {
  kicker: "Projeto Escrituras · revisão de Jubileus (F49) · plano em etapas",
  titulo: "Revisão do rascunho de Jubileus",
  objetivo: {
    texto: "Revisar o rascunho integral de Jubileus (prólogo e capítulos 1 a 50, traduzido do ge'ez de VanderKam) para corrigir o que as lições posteriores mostraram, deixar os termos coerentes entre capítulos, fechar as dúvidas [?] que a evidência permitir e levar os nomes à decisão de Walber.",
    pronto: [
      "Varredura de coerência dos termos feita nos 50 capítulos, com cada variação corrigida ou justificada no glossário",
      "Capítulos 1 a 46 relidos com L083 a L085, e as 244 dúvidas [?] reabertas com imagem, aparato e Leslau; as que não fecharem continuam [?] com nota",
      "Nomes e critério para Tosaka decididos por Walber",
      "Dados, jubileus-NN.md, HTML de estudo e leitura fluida gerados de novo; DIARIO, PROGRESSO, LICOES, REVISAO-PENDENTE e balanço atualizados; commit por lote",
    ],
  },
  escopo: {
    dentro: [
      "B: varredura por script da mesma palavra ge'ez com a mesma palavra portuguesa, e leitura corrida do português",
      "A: releitura dos capítulos 1 a 46 com as lições L083 (palavras pequenas), L084 (análise que não chegou ao texto) e L085 (forma do texto de trabalho)",
      "C: as 244 marcas [?], antecipando para Jubileus a etapa que a F28 reservava ao outro projeto",
      "D: propostas de nomes e critério para nomes que o texto explica (Tosaka, 32:27), para decisão de Walber",
      "Regeneração dos arquivos e documentação por lote",
    ],
    fora: [
      "Nova conferência da transcrição contra o impresso: já feita capítulo a capítulo; só se reabre quando uma dúvida pedir (AGENTS.md, Correção de transcrição recebida)",
      "Obter o Lexicon de Dillmann ou outro dicionário: se alguma dúvida pedir, segue a F14 e a F25, com pedido a Walber",
      "Colação de outros manuscritos etíopes ou de Qumran além do aparato: fora da F33 para esta etapa",
      "Sistema de validação: a F28 o deixa para depois",
      "Mudar o leitor ou a estante: só se gera de novo",
    ],
  },
  linhas: ["Principal", "Em paralelo"],
  notaTabela: "Modelo sugerido pela matriz canônica do vault (nota 11), sempre com a versão: Opus 5.5 no julgamento, Sonnet 5.5 na execução, Haiku 5.5 no que é mecânico e dá para conferir, Fable 5.2 como revisor independente. Desvio = real menos previsto.",
  econNota: "Propostas neste plano, 09/12/2026",
  otimizacoes: [
    {tag: "Tempo", titulo: "Termos antes dos lotes", texto: "A varredura por script dá a lista do que conferir; cada capítulo é aberto uma vez só para releitura e [?] (F49, pergunta 2)."},
    {tag: "Tokens", titulo: "Sessão nova a cada dois ou três lotes", texto: "Cada lote abre imagens do impresso e do Leslau; a sessão começa pelo PLANO.md e pelo DIARIO.md, não pelo histórico."},
    {tag: "Qualidade", titulo: "Revisor num modelo diferente", texto: "Amostra final revista em Fable 5.2, sem herdar a leitura de quem revisou."},
  ],
  rodape: "Estimativas de ordem de grandeza, tiradas dos lotes de tradução de Jubileus (07 a 09/12/2026). O tempo real vem dos horários dos arquivos e da conversa. Versão em Markdown: PLANO-REVISAO-JUBILEUS.md na pasta do projeto.",
};
const lote = (n, nome, curto, dep, extra) => Object.assign({n, nome, curto, quem: "c", st: "pendente", dep, est: 40, estTxt: "40 min", tok: "1,2–1,6 milhão", mod: "Sonnet 5.5 na releitura (A), Opus 5.5 nos [?] e na conferência", k: "opus", pq: "F50: cinco leitores em paralelo, um por capítulo; a sessão principal confere cada proposta contra o ge’ez"}, extra || {});
const TAREFAS = [
  {n: "0", nome: "Escopo, ordem e paradas da revisão (F49)", curto: "Decisões", quem: "b", st: "feita", est: 0, estTxt: "sem previsão", real: 10, realTxt: "~10 min", tok: "não medido", mod: "Opus 5.5 (feito)", k: "opus", pq: "Três perguntas, uma por vez; respostas na F49"},
  {n: "1", nome: "Plano em etapas da revisão", curto: "Plano", quem: "c", st: "feita", dep: ["0"], est: 15, estTxt: "15 min", real: 20, realTxt: "~20 min, aproximado", tok: "30–60 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "Modelo pronto; só dados"},
  {n: "2", nome: "Varredura de coerência dos termos nos 50 capítulos (B)", curto: "Termos", quem: "c", st: "feita", dep: ["1"], est: 90, estTxt: "1 h 30", real: 120, realTxt: "~2 h, aproximado", tok: "200–400 mil", mod: "Opus 5.5", k: "opus", pq: "O script acha as variações; decidir se o contexto obriga a variar é julgamento"},
  lote("3", "Lote 1-5: releitura (A) e dúvidas [?] (C), com parada para Walber", "1-5", ["2"], {st: "feita", est: 90, estTxt: "1 h 30", real: 30, realTxt: "~30 min, com 5 leitores em paralelo", tok: "~1,5 milhão (5 leitores × ~290 mil)", mod: "Opus 5.5 (feito)"}),
  {n: "4", nome: "Walber ajusta o critério da revisão", curto: "Ajuste", quem: "w", st: "feita", dep: ["3"], est: 15, estTxt: "15 min", real: 5, realTxt: "~5 min (F51)", tok: "~10 mil", mod: "—", k: "", pq: "Parada da F49, pergunta 3"},
  lote("5", "Lote 6-10", "6-10", ["4"], {st: "feita", real: 90, realTxt: "~1 h 30, junto com 11-15", tok: "~1,6 milhão (5 leitores A + 1 C)", mod: "Sonnet 5.5 (A) e Opus 5.5 (C e conferência), feito", sessao: "Sessão nova a partir daqui se a conversa passar de ~500 mil tokens; Opus 5.5"}),
  lote("6", "Lote 11-15", "11-15", ["5"], {st: "feita", real: 60, realTxt: "~1 h, junto com 6-10", tok: "~1,4 milhão (5 leitores A + 1 C)", mod: "Sonnet 5.5 (A) e Opus 5.5 (C e conferência), feito"}),
  lote("7", "Lote 16-20", "16-20", ["6"], {st: "feita", real: 25, realTxt: "~25 min, junto com 21-25", tok: "~1,3 milhão (5 leitores A + 1 C)", mod: "Sonnet 5.5 (A) e Opus 5.5 (C e conferência), feito"}),
  lote("8", "Lote 21-25", "21-25", ["7"], {st: "feita", real: 25, realTxt: "~25 min, junto com 16-20", tok: "~1,5 milhão (5 leitores A + 1 C)", mod: "Sonnet 5.5 (A) e Opus 5.5 (C e conferência), feito"}),
  lote("9", "Lote 26-30", "26-30", ["8"], {st: "feita", real: 40, realTxt: "~40 min, junto com 31-35", tok: "~1,4 milhão (5 leitores A + 1 C)", mod: "Sonnet 5.5 (A) e Opus 5.5 (C e conferência), feito"}),
  lote("10", "Lote 31-35", "31-35", ["9"], {st: "feita", real: 40, realTxt: "~40 min, junto com 26-30", tok: "~1,4 milhão (5 leitores A + 1 C)", mod: "Sonnet 5.5 (A) e Opus 5.5 (C e conferência), feito"}),
  lote("11", "Lote 36-40", "36-40", ["10"], {st: "feita", real: 30, realTxt: "~30 min, em sessão nova", tok: "~1,5 milhão (5 leitores A + 1 C)", mod: "Sonnet 5.5 (A) e Opus 5.5 (C e conferência), feito"}),
  lote("12", "Lote 41-45", "41-45", ["11"], {st: "feita", real: 50, realTxt: "~50 min, em sessão nova", tok: "~1,5 milhão (5 leitores A + 1 C)", mod: "Sonnet 5.5 (A) e Opus 5.5 (C e conferência), feito"}),
  lote("13", "Lote 46-50 (47-50 só [?] e termos)", "46-50", ["12"], {st: "feita", est: 35, estTxt: "35 min", real: 60, realTxt: "~1 h, em sessão nova (leitor C travou e foi refeito em dois)", tok: "~0,75 milhão (1 leitor A + 3 C)", mod: "Sonnet 5.5 (A) e Opus 5.5 (C e conferência), feito"}),
  lote("13a", "Releitura A de 47-50 (F55)", "47-50 A", ["13"], {st: "feita", est: 40, estTxt: "40 min", real: 70, realTxt: "~1 h 10, em duas sessões (limite de uso no meio)", tok: "~0,9 milhão (4 leitores A)", mod: "Sonnet 5.5 (A) e Opus 5.5 (conferência), feito", pq: "Walber respondeu Sim, reler 47-50 (F55)"}),
  {n: "14", nome: "Nomes e critério para Tosaka (D): lista e decisões de Walber", curto: "Nomes", quem: "b", st: "feita", dep: ["13a"], est: 60, estTxt: "1 h", real: 50, realTxt: "~50 min (3 perguntas, F56 a F58)", tok: "100–200 mil", mod: "Opus 5.5 (feito)", k: "opus", pq: "Perguntas uma por vez; aplicar as respostas nos 50 capítulos e na tabela da leitura fluida"},
  {n: "15", nome: "Revisão independente de uma amostra", curto: "Revisor", quem: "c", st: "feita", dep: ["14"], est: 40, estTxt: "40 min", real: 40, realTxt: "~40 min (2 revisores em paralelo)", tok: "~0,4 milhão (2 revisores × ~200 mil)", mod: "Fable 5.2 (feito)", k: "fable", pq: "Leitura sem a conversa de quem revisou; acha o que a mesma cabeça deixa passar"},
  {n: "16", nome: "Balanço atualizado, registro e commit final", curto: "Registro", quem: "c", st: "feita", dep: ["15"], est: 30, estTxt: "30 min", real: 30, realTxt: "~30 min", tok: "~150 mil", mod: "Opus 5.5 (feito)", k: "sonnet", pq: "Documentação pedida pela F21"},
  {n: "17", nome: "Oito pontos do revisor independente decididos por Walber (F59 a F66)", curto: "8 pontos", quem: "b", st: "feita", dep: ["16"], est: 0, estTxt: "fora do plano", real: 15, realTxt: "~15 min", tok: "~150 mil", mod: "Opus 5.5 (feito)", k: "opus", pq: "Oito perguntas, uma por vez; 47 trocas"},
  {n: "18", nome: "Pontos dos lotes e sobras do revisor decididos por Walber (F67 a F82)", curto: "Pontos lotes", quem: "b", st: "feita", dep: ["17"], est: 0, estTxt: "fora do plano", real: 190, realTxt: "~3 h 10, com as 16 respostas de Walber", tok: "~1,5 milhão (sessão + 1 subagente de pronomes)", mod: "Opus 5.5 (feito)", k: "opus", pq: "Triagem resolveu 19 pontos; 15 perguntas e uma extra; varredura de pronomes por subagente, conferida antes de aplicar"},
  {n: "19", nome: "ordenança passa a ordenação (ሥርዓት), pela regra do glossário", curto: "Ordenação", quem: "c", st: "feita", dep: ["18"], est: 0, estTxt: "fora do plano", real: 5, realTxt: "~5 min", tok: "~50 mil", mod: "Opus 5.5 (feito)", k: "opus", pq: "7 unidades divergiam do glossário; Walber disse sim"},
  {n: "20", nome: "Aprovação integral de Walber", curto: "Aprovação", quem: "w", st: "proxima", dep: ["19"], est: 60, estTxt: "~1 h de leitura, a critério dele", tok: "—", mod: "—", k: "", pq: "Ler a leitura fluida ou o HTML e aprovar ou mandar ajustes; as 185 [?] seguem para o outro projeto (F28)"},
];
const FERRAMENTAS = [
  {nome: "Python 3.14 com PyMuPDF", tipo: "Programa", etapas: ["2", "3", "5", "6", "7", "8", "9", "10", "11", "12", "13", "13a", "14"], quando: "Varredura, imagens das páginas, geração", porque: "Ge'ez só por script em UTF-8, nunca pelo terminal"},
  {nome: "CSCO510, CSCO511, Leslau (PDF em 01-fontes)", tipo: "Fonte", etapas: ["3", "5", "6", "7", "8", "9", "10", "11", "12", "13", "13a"], quando: "Cada [?] e cada correção", porque: "Imagem aberta e página citada (AGENTS.md)"},
  {nome: "Geradores gerar-html-jubileus.py e leitura-fluida/gerar.py", tipo: "Programa", etapas: ["3", "5", "6", "7", "8", "9", "10", "11", "12", "13", "13a", "14"], quando: "Fim de cada lote", porque: "Markdown, HTML e leitor saem dos dados"},
  {nome: "Agentes (subagentes)", tipo: "Ferramenta do Claude", etapas: ["15"], quando: "Revisão independente", porque: "Outro modelo, sem a conversa de quem revisou"},
  {nome: "plano-em-etapas", tipo: "Skill", etapas: ["1", "16"], quando: "Ao fim de cada etapa", porque: "Mantém este plano"},
];
const RECOMENDADAS = [
  {nome: "Nada novo a instalar", tipo: "Avaliado", para: "Todo o plano", porque: "Python, PyMuPDF, as fontes e as skills já estão nesta máquina.", como: "Nada a fazer."},
  {nome: "Lexicon Linguae Aethiopicae de Dillmann (1865)", tipo: "Fonte possível", para: "Dúvidas sem verbete no Leslau", porque: "O balanço aponta formas sem verbete; só se alguma dúvida pedir.", como: "Pedido a Walber pela F14 e F25 antes de baixar."},
];
const MUDANCAS = [
  {data: "10/12/2026", oque: "Etapas 17 a 19 acrescentadas depois do balanço: pontos do revisor (F59 a F66), pontos dos lotes (F67 a F82) e ordenação", porque: "O balanço deixou para Walber os pontos sem troca de cada lote e do revisor; Walber pediu para decidir todos", tipo: "Escopo", quem: "Walber", impacto: [{em: "Qualidade", txt: "47 + 386 trocas registradas, mais 16 de ordenação; nenhum ponto de lote aberto", sentido: "+"}, {em: "Tempo", txt: "cerca de 3 h 30 a mais", sentido: "-"}]},
  {data: "10/12/2026", oque: "Nome tradicional entre parênteses na primeira ocorrência de mais 272 nomes (F57); Tosaka (acréscimo) (F56); nomes aprovados (F58)", porque: "A F13 só estava aplicada nos capítulos 1-5; Walber escolheu as três recomendações", tipo: "Escopo", quem: "Walber", impacto: [{em: "Qualidade", txt: "estudo de acordo com a F13 no livro inteiro", sentido: "+"}]},
  {data: "09/12/2026", oque: "Frente A estendida aos capítulos 47-50 (F55)", porque: "O contador de e achou quedas reais em 48:4 e 50:5; Walber respondeu Sim, reler 47-50", tipo: "Escopo", quem: "Walber", impacto: [{em: "Qualidade", txt: "40 trocas, 22 de 67 versículos mudados", sentido: "+"}, {em: "Tempo", txt: "cerca de 1 h 10 a mais", sentido: "-"}]},
  {data: "09/12/2026", oque: "Método do AGENTS.md com lista de conferência, regra do [?] e leitor independente por lote (F52); contagem de ወ contra e na conferência", porque: "Walber pediu um jeito de evitar os erros que a revisão achou", tipo: "Processo", quem: "Walber", impacto: [{em: "Qualidade", txt: "traduções futuras já saem com a conferência que esta revisão faz"}]},
  {data: "09/12/2026", oque: "O ወ volta sempre como e, também no início de frase e na apódose (F51); dois lotes por rodada", porque: "Walber respondeu à parada da F49: seguir assim, sem nova parada até o 50; dez leitores A e dois C por rodada aproveitam o paralelo", tipo: "Método", quem: "Walber", impacto: [{em: "Tempo", txt: "dois lotes em ~2 h 30 em vez de ~3 h", sentido: "melhor"}, {em: "Qualidade", txt: "critério único para o ወ", sentido: "melhor"}]},
  {data: "09/12/2026", oque: "Lotes com cinco leitores em paralelo, triagem por script e Sonnet na releitura (F50)", porque: "Walber achou lentos os leitores e perguntou pelo servidor Ubuntu com Ollama; o servidor não tem Ollama nem GPU, e modelos abertos leem mal ge’ez", tipo: "Método", quem: "Walber", impacto: [{em: "Tempo", txt: "lote de ~1 h 30 para ~40 min", sentido: "melhor"}, {em: "Tokens", txt: "~1,5 milhão por lote", sentido: "pior"}]},
  {data: "09/12/2026", oque: "Escopo da revisão: A, B, C e D", porque: "Walber marcou as quatro opções; a recomendação era A + B", tipo: "Escopo", quem: "Walber", impacto: [{em: "Escopo", txt: "as 244 dúvidas [?] e os nomes entram nesta revisão", sentido: ""}, {em: "Tempo", txt: "cerca de 10 lotes em vez de uma releitura só", sentido: "pior"}]},
];
const LICOES = [
  {fase: "Pontos dos lotes", data: "10/12", titulo: "Triar antes de perguntar; varredura de pronome precisa de conferência", texto: "Mais de 40 pontos viraram 15 perguntas e uma extra; 19 fecharam sem pergunta. A varredura da F70 deu 239 propostas; a conferência mudou 5 (o subjuntivo de 1ª pessoa é igual ao de 3ª) e estendeu [ele] chamou a 4 unidades sem proposta.", mudou: "L099. Contar os pontos antes de anunciar o número (anunciados 14, perguntados 15)."},
  {fase: "Balanço", data: "10/12", titulo: "Revisão F49 concluída: 185 [?] em 165 unidades, 614 de 1308 unidades mudadas", texto: "Balanço refeito por script contra o rascunho de 09/12 (de93a72). Estado rascunho revisto; aprovação integral e as dúvidas [?] seguem com Walber.", mudou: "O número de retificações do balanço antigo (297) não tinha critério registrado; agora a tabela sai de numeros.py."},
  {fase: "Revisor", data: "10/12", titulo: "Leitor sem a conversa ainda achou troca em 14 de 50 unidades", texto: "Sufixo escrito numa letra só (ያልህቀ, ያውድቀ), e ele chamou (28:11-22), entre mim e entre ti, honra e salário pela coerência, notas atrasadas. Cada achado foi estendido ao livro por busca.", mudou: "L098: fechar cada livro com amostra sorteada lida por outro modelo."},
  {fase: "Frente D", data: "10/12", titulo: "Regra fixada no início pode ser esquecida no meio do livro", texto: "A F13 estava em 35 nomes, quase todos dos capítulos 1-5; 272 nomes não tinham o nome tradicional. Nenhum lote olhava o livro inteiro.", mudou: "L097: ao fechar um livro, conferir por script cada regra de forma do primeiro ao último capítulo."},
  {fase: "Releitura 47-50", data: "10/12", titulo: "A frente C não substitui a releitura palavra por palavra", texto: "A releitura A de 47-50 trocou o texto em 22 de 67 versículos, quase todos por e, preposição ou pronome caídos. Em 48:10 o ሰ de ፈውሰ era do nome, não a partícula porém.", mudou: "L095: não dispensar a frente A; antes de ler um ሰ final como porém, conferir se ele pertence ao radical."},
  {fase: "Lote 46-50", data: "09/12", titulo: "Capítulos sem releitura ainda têm e caído", texto: "Os capítulos 47-50 ficaram fora da frente A (F49). O contador de e, rodado só como sinal, achou quedas reais em 48:4 e 50:5. Marcas [?] do livro: 193 para 185.", mudou: "Ponto para Walber: estender a frente A aos capítulos 47-50 antes do balanço."},
  {fase: "Lotes 26-35", data: "09/12", titulo: "O contador de e achou o que o leitor deixou passar", texto: "Depois da aplicação, contar_e.py achou dois e caídos (30:22 ወእመሰ, 33:16 primeiro membro de lista); cinco títulos de nota ainda tinham a palavra trocada.", mudou: "Depois de aplicar, abrir cada aviso do contador no ge’ez e procurar nos títulos as palavras que saíram (L092)."},
  {fase: "Lotes 16-25", data: "09/12", titulo: "Termo escrito com outra ordem da letra escapa da varredura", texto: "ሠረወ escrito ይሤሮ ficou arrancar em 20:4, 24:31 e 24:33; em 24:33 a nota dizia ዐ, e a imagem mostrou ፀ (gravado).", mudou: "Varredura pela raiz com todas as grafias da letra; nota de transcrição não dispensa reabrir a imagem (L090)."},
  {fase: "Lotes 6-15", data: "09/12", titulo: "Marca [?] por verbete não achado fecha quando se acha a raiz", texto: "21 das 67 marcas de 6-15 fecharam; quase todas diziam verbete não localizado. O leitor achou a raiz certa (ወ de wafaṭa, ś de śarrawa, mabbala). 137 + 94 trocas; só 2 recusadas.", mudou: "Antes de pôr [?] por falta de verbete, procurar a raiz sem afixos e com as letras fracas dentro dela (L089)."},
  {fase: "Lote 1-5", data: "09/12", titulo: "Leitor independente achou erro em 90 de 163 versículos", texto: "Cinco leitores com roteiro comum e imagens das fontes acharam palavra caída, forma verbal trocada e 3 erros de transcrição que a releitura de 08/12 não achou. 4 propostas recusadas na conferência.", mudou: "A releitura completa continua nos lotes seguintes; cada proposta só entra depois de conferida contra o ge’ez (L088)."},
  {fase: "Termos", data: "09/12", titulo: "Varredura por raiz acha deriva de termos entre lotes", texto: "A comparação forma por forma deu 245 casos de ruído; por raiz consonantal, 115 pares legíveis e deriva real (ተምዐ, ፈነወ, ሠረወ). ", mudou: "Consultar o glossário pela grafia ge’ez durante a tradução; rodar a varredura ao fim de cada livro (L087)."}
];
// ======================================================================================
