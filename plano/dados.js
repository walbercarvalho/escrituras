// ============================ DADOS (troque só este bloco) ============================
// Plano do leitor para todos os livros (F45), projeto Escrituras, a partir do modelo C:/Users/walbe/.claude/modelos/plano-em-etapas.html.
// Campos explicados no LEIA-ME do modelo (C:/Users/walbe/.claude/modelos/LEIA-ME-plano-em-etapas.md).
const CONFIG = {
  kicker: "Projeto Escrituras · leitor para todos os livros (F45) · plano em etapas",
  titulo: "Leitor e estante dos livros traduzidos",
  objetivo: {
    texto: "Levar o leitor de Jubileus, no estilo Kindle, a todos os livros traduzidos, com uma estante que leva a cada um, para que cada livro novo (Enoque, Nag Hammadi e os seguintes) já saia com o seu leitor ao fim de cada lote.",
    pronto: [
      "Jubileus, Regra da Comunidade (1QS) e Gênesis Apócrifo abrem no leitor, cada um no seu arquivo",
      "Nomes na forma portuguesa com o original entre parênteses na primeira vez de cada capítulo ou coluna; nomes de Deus pela F45",
      "A estante mostra as capas e leva a cada livro",
      "Teste em celular e computador passou, e o gerador aceita um livro novo só com uma ficha e uma tabela de nomes",
    ],
  },
  escopo: {
    dentro: [
      "Gerador único, com uma ficha por livro: título, pasta, formato dos dados e tabela de nomes",
      "Leitor comum (modelo, CSS e JS) para todos os livros",
      "Jubileus no gerador novo, mantendo as exceções de nomes já registradas (Sala Sadimaw, Robel em 34:8)",
      "1QS e Gênesis Apócrifo (com os fragmentos 1Q20): tabelas de nomes e texto corrido por linha do rolo, com parágrafo no vacat e na troca de coluna",
      "Estante com as capas dos livros",
      "Passo 7 do método no AGENTS.md (já autorizado e feito)",
    ],
    fora: [
      "Traduzir Enoque e Nag Hammadi: entram pelo método, lote a lote, quando forem traduzidos",
      "Nomes de Deus em copta e grego: decididos quando os primeiros textos dessas línguas forem traduzidos",
      "Mudar a versão de estudo ou o glossário: o leitor só muda a apresentação",
      "Publicar os leitores na internet: são arquivos locais",
      "Rever traduções ou fechar dúvidas [?]: ficam para o projeto de revisão (F28)",
    ],
  },
  linhas: ["Principal", "Em paralelo"],
  notaTabela: "Modelo sugerido pela matriz canônica do vault (nota 11), sempre com a versão: Opus 5.5 no julgamento, Sonnet 5.5 na execução, Haiku 5.5 no que é mecânico e dá para conferir, Fable 5.2 como revisor independente. Desvio = real menos previsto.",
  econNota: "Propostas neste plano, 08/12/2026",
  otimizacoes: [
    {tag: "Tempo", titulo: "Estante em paralelo", texto: "A estante só depende do gerador novo; pode ser feita enquanto as tabelas de nomes dos rolos são montadas."},
    {tag: "Tokens", titulo: "Tabelas de nomes a partir do glossário", texto: "Os nomes, a transliteração e a forma original saem do GLOSSARIO.md por script; só a forma portuguesa e as exceções pedem julgamento."},
    {tag: "Tokens", titulo: "Revisor num modelo diferente", texto: "A revisão final roda em Fable 5.2, sem herdar a leitura de quem construiu."},
  ],
  rodape: "Estimativas de ordem de grandeza, tiradas do leitor de Jubileus (F44). O tempo real vem dos horários dos arquivos e da conversa. Versão em Markdown: PLANO.md na pasta do projeto.",
};
const TAREFAS = [
  {n: "0", nome: "Decisões da F45 (organização, nomes, rolos, nomes de Deus, método, escopo)", curto: "Decisões", quem: "b", st: "feita", est: 0, estTxt: "sem previsão", real: 15, realTxt: "~15 min", tok: "não medido", mod: "Opus 5.5 (feito)", k: "opus", pq: "Seis perguntas, uma por vez; respostas registradas na F45 e passo 7 do AGENTS.md alterado com autorização"},
  {n: "1", nome: "Gerador único com ficha por livro e leitor comum", curto: "Gerador", quem: "c", st: "feita", est: 60, estTxt: "1 h", real: 60, realTxt: "~1 h (estimado)", tok: "150–250 mil", mod: "Opus 5.5", k: "opus", pq: "Desenho que vai servir a todos os livros; erro aqui se repete em cada um"},
  {n: "2", nome: "Jubileus no gerador novo, conferido contra o arquivo atual", curto: "Jubileus", quem: "c", st: "feita", dep: ["1"], est: 20, estTxt: "20 min", real: 10, realTxt: "~10 min (estimado)", tok: "40–80 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "Execução e comparação: o texto tem de sair igual ao de hoje"},
  {n: "3", nome: "Tabela de nomes da Regra da Comunidade (1QS)", curto: "Nomes 1QS", quem: "c", st: "feita", dep: ["2"], est: 45, estTxt: "45 min", real: 25, realTxt: "~25 min, junto com a etapa 5", tok: "100–180 mil", mod: "Opus 5.5", k: "opus", pq: "Escolha da forma portuguesa e das exceções em hebraico; nomes de Deus pela F45"},
  {n: "4", nome: "Leitor de 1QS: texto corrido por linha, vacat e colunas", curto: "Leitor 1QS", quem: "c", st: "feita", dep: ["3"], est: 30, estTxt: "30 min", real: 10, realTxt: "~10 min", tok: "60–100 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "Aplicação do formato já decidido"},
  {n: "5", nome: "Tabela de nomes do Gênesis Apócrifo (aramaico)", curto: "Nomes GenAp", quem: "c", st: "feita", dep: ["4"], est: 45, estTxt: "45 min", real: 25, realTxt: "~25 min, junto com a etapa 3", tok: "100–180 mil", mod: "Opus 5.5", k: "opus", pq: "Nomes aramaicos, títulos divinos (Mareh, Elyon) e grafias variantes"},
  {n: "6", nome: "Leitor do Gênesis Apócrifo, com os fragmentos 1Q20", curto: "Leitor GenAp", quem: "c", st: "feita", dep: ["5"], est: 30, estTxt: "30 min", real: 10, realTxt: "~10 min", tok: "60–100 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "Mesmo formato de 1QS; colunas com lacunas grandes"},
  {n: "7", nome: "Estante com as capas dos livros", curto: "Estante", quem: "c", st: "feita", linha: 1, dep: ["1"], est: 30, estTxt: "30 min", real: 10, realTxt: "~10 min", tok: "40–80 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "Página simples, gerada a partir das fichas"},
  {n: "8", nome: "Teste em celular e computador e revisão independente", curto: "Teste", quem: "c", st: "feita", dep: ["6", "7"], est: 40, estTxt: "40 min", real: 30, realTxt: "~30 min, com o revisor", tok: "80–150 mil", mod: "Fable 5.2 no revisor; Sonnet 5.5 no teste", k: "fable", pq: "Playwright em 400 e 1400 px; revisor sem a leitura de quem construiu"},
  {n: "9", nome: "Walber confere os três livros e a estante no Chrome", curto: "Conferência", quem: "w", st: "feita", dep: ["8"], est: 15, estTxt: "15 min", real: 10, realTxt: "~10 min", tok: "~10 mil", mod: "—", k: "", pq: "Aprovação do resultado"},
  {n: "10", nome: "Registro (DIARIO, PROGRESSO, CATALOGO, LICOES) e commit", curto: "Registro", quem: "c", st: "feita", dep: ["9"], est: 15, estTxt: "15 min", real: 15, realTxt: "~15 min", tok: "30–50 mil", mod: "Sonnet 5.5", k: "sonnet", pq: "Documentação pedida pela F21"},
];
const FERRAMENTAS = [
  {nome: "Python 3.14", tipo: "Programa", etapas: ["1", "2", "3", "4", "5", "6", "7"], quando: "Gerador e tabelas", porque: "Hebraico, aramaico e ge'ez só por script em UTF-8, nunca pelo terminal"},
  {nome: "Playwright", tipo: "Conector", etapas: ["8"], quando: "Teste", porque: "O painel de navegador do app não redesenha a página oculta; o Playwright testa cliques e toques reais"},
  {nome: "Agentes (subagentes)", tipo: "Ferramenta do Claude", etapas: ["8"], quando: "Revisão", porque: "Revisor num modelo diferente, sem a conversa de quem construiu"},
  {nome: "ponytail", tipo: "Skill", etapas: ["1"], quando: "Gerador", porque: "Pedida pelo AGENTS.md nas tarefas técnicas: a solução mais simples que resolve"},
  {nome: "plano-em-etapas", tipo: "Skill", etapas: ["0", "10"], quando: "Ao fim de cada etapa", porque: "Mantém este plano"},
];
const RECOMENDADAS = [
  {nome: "Nada novo a instalar", tipo: "Avaliado", para: "Todo o plano", porque: "Python, Playwright e as skills já estão nesta máquina.", como: "Nada a fazer."},
];
const MUDANCAS = [
  {data: "08/12/2026", oque: "Sétima pergunta: termos preservados dos rolos (shamayim, irin, ruach)", porque: "As tabelas dos rolos tinham termos com glosa, não só nomes", tipo: "Conteúdo", quem: "Walber", impacto: [{em: "Texto", txt: "céus, vigilantes, gigantes em português; ruach, maskil, mevaqqer e tsiruq transliterados", sentido: ""}]},
  {data: "08/12/2026", oque: "Etapas 3 a 6 feitas juntas", porque: "As duas tabelas usam a mesma lógica nova do gerador (artigo no plural, contexto da linha anterior)", tipo: "Execução", quem: "Claude", impacto: [{em: "Tempo", txt: "cerca de 1 h a menos que o previsto nas etapas 3 a 6", sentido: "melhor"}]},
];
const LICOES = [
  {fase: "F45", data: "08/12/2026", titulo: "Nos rolos a frase atravessa a linha", texto: "Linha que abre com nome no meio da frase ganhava maiúscula e artigo errados (Os céus).", mudou: "O gerador olha a linha anterior para decidir início de frase e artigo."},
  {fase: "F45", data: "08/12/2026", titulo: "Glosa terminada em preposição carrega parte da frase", texto: "Em \"Mareh (מרה, Senhor da) grandeza\" o \"da\" só existia na glosa; ao tirá-la, a frase quebrava.", mudou: "A preposição final da glosa fica no texto quando a frase não a traz."},
  {fase: "F44", data: "08/12/2026", titulo: "O painel de navegador do app não serve para testar o leitor", texto: "A página fica marcada como oculta e a imagem não se atualiza depois de virar a página.", mudou: "Os testes visuais passam a ser feitos no Playwright, com um servidor local."},
  {fase: "F44", data: "08/12/2026", titulo: "Mudar a aparência fazia a leitura recuar", texto: "O ponto de leitura era recalculado a cada nova paginação e andava para trás.", mudou: "O leitor guarda o versículo escolhido e volta a ele em toda mudança de aparência."},
];
// ======================================================================================
