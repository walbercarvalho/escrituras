# Plano: revisão do rascunho de Jubileus (F49)

Página do plano: https://claude.ai/artifact/7YfC3Um2bWKR8K36KPfWtC (privada). Dados em plano/revisao-jubileus/dados.js; montagem com `montar_plano.py` do modelo em C:/Users/walbe/.claude/modelos/.

## Objetivo

Revisar o rascunho integral de Jubileus (prólogo e capítulos 1 a 50, traduzido do ge’ez de VanderKam) para corrigir o que as lições posteriores mostraram, deixar os termos coerentes entre capítulos, fechar as dúvidas [?] que a evidência permitir e levar os nomes à decisão de Walber.

Pronto quando:

- a varredura de coerência dos termos estiver feita nos 50 capítulos, com cada variação corrigida ou justificada no glossário;
- os capítulos 1 a 46 estiverem relidos com L083 a L085, e as 244 dúvidas [?] reabertas com imagem, aparato e Leslau; as que não fecharem continuam [?] com nota;
- os nomes e o critério para Tosaka estiverem decididos por Walber;
- dados, jubileus-NN.md, HTML de estudo e leitura fluida estiverem gerados de novo, com DIARIO, PROGRESSO, LICOES, REVISAO-PENDENTE e balanço atualizados e commit por lote.

## Escopo

Dentro: B, varredura dos termos e leitura corrida; A, releitura de 1 a 46 com L083, L084 e L085; C, as 244 marcas [?], antecipando para Jubileus a etapa da F28; D, nomes e Tosaka para decisão de Walber; regeneração e documentação por lote.

Fora: nova conferência da transcrição (só quando uma dúvida pedir); obter outro dicionário (só pela F14 e F25); colação de outros manuscritos além do aparato; sistema de validação (F28); mudanças no leitor ou na estante.

## Etapas

| Nº | Etapa | Quem | Previsto | Real | Tokens | Modelo | Estado |
|---|---|---|---|---|---|---|---|
| 0 | Escopo, ordem e paradas (F49) | os dois | sem previsão | ~10 min | não medido | Opus 5.5 | feita |
| 1 | Plano em etapas | Claude | 15 min | ~20 min (aprox.) | 30–60 mil | Sonnet 5.5 | feita |
| 2 | Varredura de coerência dos termos (B) | Claude | 1 h 30 | ~2 h (aprox.) | 200–400 mil | Opus 5.5 | feita |
| 3 | Lote 1-5 (A + C), com parada | Claude | 1 h 30 | ~30 min (5 leitores em paralelo) | ~1,5 milhão | Opus 5.5 | feita |
| 4 | Walber ajusta o critério | Walber | 15 min | ~5 min (F51) | ~10 mil | — | feita |
| 5 | Lote 6-10 (A + C) | Claude | 40 min | ~1 h 30, junto com 11-15 | ~1,6 milhão | Sonnet 5.5 (A), Opus 5.5 (C e conferência) | feita |
| 6 | Lote 11-15 (A + C) | Claude | 40 min | ~1 h, junto com 6-10 | ~1,4 milhão | Sonnet 5.5 (A), Opus 5.5 (C e conferência) | feita |
| 7 | Lote 16-20 (A + C) | Claude | 40 min | ~25 min, junto com 21-25 | ~1,3 milhão | Sonnet 5.5 (A), Opus 5.5 (C e conferência) | feita |
| 8 | Lote 21-25 (A + C) | Claude | 40 min | ~25 min, junto com 16-20 | ~1,5 milhão | Sonnet 5.5 (A), Opus 5.5 (C e conferência) | feita |
| 9 | Lote 26-30 (A + C) | Claude | 40 min | ~40 min, junto com 31-35 | ~1,4 milhão | Sonnet 5.5 (A), Opus 5.5 (C e conferência) | feita |
| 10 | Lote 31-35 (A + C) | Claude | 40 min | ~40 min, junto com 26-30 | ~1,4 milhão | Sonnet 5.5 (A), Opus 5.5 (C e conferência) | feita |
| 11 | Lote 36-40 (A + C) | Claude | 40 min | ~30 min, em sessão nova | ~1,5 milhão | Sonnet 5.5 (A), Opus 5.5 (C e conferência) | feita |
| 12 | Lote 41-45 (A + C) | Claude | 40 min | ~50 min, em sessão nova | ~1,5 milhão | Sonnet 5.5 (A), Opus 5.5 (C e conferência) | feita |
| 13 | Lote 46-50 (A no 46; C em 46-50) | Claude | 35 min | ~1 h, em sessão nova | ~0,75 milhão | Sonnet 5.5 (A), Opus 5.5 (C e conferência) | feita |
| 13a | Releitura A de 47-50 (F55) | Claude | 40 min | ~1 h 10, em duas sessões | ~0,9 milhão | Sonnet 5.5 (A), Opus 5.5 (conferência) | feita |
| 14 | Nomes e critério para Tosaka (D) | os dois | 1 h | ~50 min | 100–200 mil | Opus 5.5 | feita |
| 15 | Revisão independente de amostra | Claude | 40 min | ~40 min | ~0,4 milhão | Fable 5.2 | feita |
| 16 | Balanço, registro e commit final | Claude | 30 min | ~30 min | ~150 mil | Opus 5.5 | feita |
| 17 | Oito pontos do revisor decididos (F59 a F66) | os dois | fora do plano | ~15 min | ~150 mil | Opus 5.5 | feita |
| 18 | Pontos dos lotes e sobras do revisor decididos (F67 a F82) | os dois | fora do plano | ~3 h 10, com as respostas | ~1,5 milhão | Opus 5.5 | feita |
| 19 | ordenança passa a ordenação (ሥርዓት) | Claude | fora do plano | ~5 min | ~50 mil | Opus 5.5 | feita |
| 20 | Aprovação integral de Walber | Walber | ~1 h de leitura | | — | — | próxima |

Sessão nova recomendada nos lotes 21-25 e 36-40, ou antes se a conversa passar de ~500 mil tokens; a sessão nova começa por este arquivo e pelo DIARIO.md.

## Mudanças

- 10/12, Walber: etapas 17 a 19 depois do balanço. Os pontos sem troca do revisor (F59 a F66) e de cada lote (F67 a F82) foram decididos, e ordenança passou a ordenação. Impacto: 47 + 386 trocas registradas, mais 16 de ordenação; cerca de 3 h 30 a mais.
- 09/12/2026, Walber: escopo A, B, C e D (recomendação era A + B). As 244 dúvidas e os nomes entram; cerca de dez lotes em vez de uma releitura só.
- 09/12, F50: lotes com cinco leitores em paralelo, triagem por script e Sonnet na releitura. Motivo: Walber achou lentos os leitores e perguntou pelo servidor Ubuntu com Ollama; o servidor não tem Ollama nem GPU, e modelos abertos leem mal ge’ez. Impacto: lote de ~1 h 30 para ~40 min; ~1,5 milhão de tokens por lote.
- 09/12, Walber, F51: o ወ volta sempre como e, também no início de frase; sem nova parada até o capítulo 50. Na prática, também o ወ de apódose; dois lotes por rodada (dez leitores A e dois C). Impacto: dois lotes em ~2 h 30.
- 09/12, Walber, F52: método do AGENTS.md com lista de conferência, regra do [?] e leitor independente por lote; contagem de ወ contra e na conferência da sessão.

## Lições

- 10/12, pontos dos lotes: a triagem fechou 19 de mais de 40 pontos sem pergunta; a varredura de pronomes (F70) deu 239 propostas, e a conferência mudou 5 (subjuntivo de 1ª pessoa igual ao de 3ª) e estendeu [ele] chamou a 4 unidades. Contar os pontos antes de anunciar o número (L099).
- 09/12, lote 46-50: os capítulos 47-50 ficaram fora da frente A (F49), e o contador de "e", rodado só como sinal, achou quedas reais (48:4, 50:5). Marcas [?] do livro: 193 para 185. Ponto para Walber: estender a frente A a 47-50 antes do balanço.
- 10/12, releitura A de 47-50 (F55): 40 trocas, 22 de 67 versículos mudados, 2 recusadas; [?] sem mudança (185). Em 48:10 o ሰ de ፈውሰ era do nome, não a partícula (L095).
- 10/12, frente D: Tosaka (acréscimo) (F56); a F13 só estava nos capítulos 1-5, e entraram mais 272 nomes tradicionais entre parênteses (F57); nomes aprovados (F58). Lição L097.
- 10/12, revisor independente: 50 unidades sorteadas, 38 trocas, texto mudado em 14 delas; cada achado estendido ao livro (L098).
- 10/12, balanço: revisão F49 concluída; 185 [?] em 165 unidades (eram 244 em 208), 614 das 1308 unidades com o português mudado; estado rascunho revisto. [Balanço](05-traducao/jubileus/01-edicao-comparada/balanco.md).
- 09/12, termos: a varredura por raiz consonantal achou deriva real entre lotes (ተምዐ, ፈነወ, ሠረወ); a comparação forma por forma só dava ruído. Consultar o glossário pela grafia ge’ez durante a tradução e rodar a varredura ao fim de cada livro (L087).
- 09/12, lote 1-5: cinco leitores independentes acharam erro de texto em 90 de 163 versículos e 3 erros de transcrição que a releitura de 08/12 não achou; 4 propostas recusadas na conferência (L088).
- 09/12, lotes 6-15: 21 das 67 marcas [?] fecharam, quase todas postas por verbete não localizado; o leitor achou a raiz certa (L089). 231 trocas, só 2 recusadas.
- 09/12, lotes 26-35: depois da aplicação, contar_e.py achou dois "e" caídos que os leitores deixaram passar (30:22, 33:16), e cinco títulos de nota ainda tinham a palavra trocada. Abrir cada aviso do contador no ge’ez e conferir os títulos (L092).
- 09/12, lotes 16-25: ሠረወ escrito com ሤ escapou da varredura de termos (20:4, 24:31, 24:33); em 24:33 a nota dizia ዐ e a imagem mostrou ፀ (gravado). Varredura pela raiz com todas as grafias; nota não dispensa reabrir a imagem (L090). 150 trocas, 2 recusadas.
