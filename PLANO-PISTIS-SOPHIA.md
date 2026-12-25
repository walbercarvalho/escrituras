# Plano: Pistis Sophia em copta, Códice Askew (F114, F115)

Página do plano: https://claude.ai/artifact/7TqBGdPtkJ5b8cdLwPrhxZ (privada). Dados em plano/pistis-sophia/dados.js; montagem com `montar_plano.py` do modelo em C:/Users/walbe/.claude/modelos/. Ao fim de cada etapa, atualizar os dados, montar, publicar o mesmo arquivo e atualizar este Markdown. Depois de montar, repor na página a linha `<meta name="claude:search" ...>` logo abaixo do título, que o modelo não traz.

## Objetivo

Traduzir direto do copta saídico, em rascunho conferido, a Pistis Sophia inteira (Códice Askew, Biblioteca Britânica Add MS 5114: livros 1 a 4 e pós-escrito, 148 capítulos, 119.506 palavras na fonte), com leitor e balanço. É o maior livro do projeto até aqui.

Pronto quando:

- os 148 capítulos e o pós-escrito estiverem traduzidos pelo método do AGENTS.md (análise, Azevedo com página, conferência palavra por palavra, leitor independente por lote), com o estilo do capítulo 1 aprovado por Walber;
- cada capítulo estiver conferido contra a imagem da Brill (texto de Schmidt), com a página de Schmidt anotada e as diferenças de leitura registradas (F37);
- os termos coptas forem os mesmos do Evangelho de Tomé no GLOSSARIO.md, sem duas formas para a mesma palavra;
- glossário, REVISAO-PENDENTE, leitor do livro e estante estiverem gerados a cada lote, e DIARIO, PROGRESSO, LICOES e balanço escritos, com commit por lote.

## Escopo

Dentro: capítulos 1 a 148 e pós-escrito, no texto digital do Coptic Scriptorium sobre o Projeto Marcion, que segue Petermann 1851 (CC-BY 4.0, F114), conferido nas imagens da edição Brill de Schmidt e MacDermot; o capítulo como unidade, com a frase numerada da fonte dentro dele; lotes de até cinco capítulos e cerca de 2.500 palavras; os salmos e as Odes de Salomão citados, como estão no copta do códice; nomes e termos pelo GLOSSARIO.md, alinhados com o Evangelho de Tomé; leitor (F45) e estante a cada lote.

Fora: Livros de Jeú e Texto sem Título (Códice Bruce, copta só em imagem, na fila); a tradução e as notas inglesas de MacDermot e as inglesas antigas que vêm dentro do arquivo (Mead, Horner), que só servem para achar omissão (F15); edição crítica própria (onde Petermann e Schmidt divergem, a diferença vai em nota); sistema de validação das dúvidas (F28).

Fontes: 01-fontes/copta-outros/coptic-scriptorium-pistis-sophia/FONTE.md.

## Etapas

Estimativas de ordem de grandeza. O ritmo previsto dos livros (cerca de 7 minutos por 100 palavras da fonte) vem do tempo real da busca e da amostra deste livro e da página 32 do Evangelho de Tomé; o capítulo 1 levou cerca de 2 horas com as ferramentas feitas na hora, e a previsão dos livros se refaz depois do primeiro lote. As contagens de palavras da fonte são de partes de palavra e sinais (911 no capítulo 1, para 397 palavras escritas).

| Nº | Etapa | Quem | Previsto | Real | Tokens | Modelo | Estado |
|---|---|---|---|---|---|---|---|
| 0 | Busca da edição digital, download (F114) e amostra contra a Brill | os dois | sem previsão | ~15 min | ~300 mil | Opus 5.5 | feita |
| 1 | Decisão de traduzir agora (F115) | Walber | sem previsão | ~2 min | | | feita |
| 2 | Plano em etapas | Claude | 20 min | ~15 min | 80–120 mil | Opus 5.5 | feita |
| 3 | Preparar: arquivo de trabalho por capítulo e ferramentas de recorte, dicionário e montagem; mapa de páginas e índice do Azevedo ficam por capítulo, no glossário | Claude | 30 min | ~25 min | 150–300 mil | Sonnet 5.5 | feita |
| 4 | Capítulo 1 (51 frases, 397 palavras; Schmidt p. 1 a 4) | Claude | 1 h 30 | ~1 h 40 | 600 mil–1 mi | Opus 5.5 (Fable 5.2 no leitor) | feita |
| 5 | Walber ajusta o estilo do capítulo 1 | Walber | 20 min | ~5 min | ~10 mil | | feita (F118) |
| 6 | Livro 1: capítulos 2 a 62 (37.156 palavras), cerca de 15 lotes. Lote 1 feito em 24/12/2026: capítulos 2 a 6 (73 frases, 1.731 palavras da fonte). Lote 2 feito em 24/12/2026: capítulos 7 a 11 (68 frases, 3.434 palavras da fonte). Lote 3 feito em 25/12/2026: capítulos 12 a 16 (37 frases, 1.607 palavras da fonte). Lote 4 feito em 25/12/2026: capítulos 17 a 21 (61 frases, 1.873 palavras da fonte). Lote 5 feito em 25/12/2026: capítulos 22 a 26 (51 frases, 1.681 palavras da fonte). Lote 6 feito em 25/12/2026: capítulos 27 a 31 (45 frases, 3.170 palavras da fonte). Lote 7 feito em 25/12/2026: capítulos 32 a 36 (59 frases, 3.825 palavras da fonte) | Claude | ~13 h para o que falta (capítulos 37 a 62, 19.835 palavras; a previsão inicial da etapa era ~43 h) | ~1 h 30 no lote 1; ~1 h 05 no lote 2; ~25 min no lote 3; ~30 min no lote 4; ~25 min no lote 5; ~35 min no lote 6; ~45 min no lote 7 | 30–55 mi | Opus 5.5 (Fable 5.2 no leitor) | em andamento, sessão nova por lote |
| 7 | Livro 2: capítulos 63 a 101 (39.843 palavras), cerca de 16 lotes | Claude | ~46 h | | 30–60 mi | Opus 5.5 (Fable 5.2 no leitor) | pendente, sessão nova por lote |
| 8 | Livro 3: capítulos 102 a 135 (31.210 palavras), cerca de 13 lotes | Claude | ~36 h | | 25–45 mi | Opus 5.5 (Fable 5.2 no leitor) | pendente, sessão nova por lote |
| 9 | Livro 4: capítulos 136 a 148 e pós-escrito (10.386 palavras), cerca de 5 lotes | Claude | ~12 h | | 8–15 mi | Opus 5.5 (Fable 5.2 no leitor) | pendente, sessão nova por lote |
| 10 | Conferência final por script e uniformidade dos termos | Claude | 2 h | | 0,5–1 mi | Sonnet 5.5 | pendente |
| 11 | Balanço, lições, registros, nota do vault e commit | Claude | 1 h | | 200–400 mil | Opus 5.5 | pendente |
| 12 | Aprovação de Walber | Walber | a critério dele | | | | pendente |

Total previsto do que falta: cerca de 112 horas de trabalho do agente e de 100 a 180 milhões de tokens. Ritmo medido: 5,2 minutos por 100 palavras da fonte no lote 1, 1,9 no lote 2, 1,6 no lote 3, 1,6 no lote 4, 1,5 no lote 5, 1,1 no lote 6 e 1,2 no lote 7, contra 7 previstos; o resto do livro 1 foi refeito a 4; os livros 2 a 4 não mudaram.

## Ferramentas

- Python 3.14 com PyMuPDF (.etapa0-deps): extração, imagens das páginas, contagens.
- Fonte: 01-fontes/copta-outros/coptic-scriptorium-pistis-sophia (28 arquivos TEI, com lema e classe de cada palavra).
- Conferência: 01-fontes/copta-outros/Pistis Sophia.pdf (Brill). O número de Schmidt vem no alto da página copta; a página copta fica uma página do PDF antes da inglesa.
- Azevedo (saídico), aberto em imagem; página impressa = PDF menos 46. Abbott-Smith para as palavras gregas; página impressa = PDF menos 14.
- Liddell-Scott-Jones, texto digital do Perseus (03-dicionarios/lsj-perseus, F120), para as palavras gregas fora do Novo Testamento; busca por ferramentas/lsj_achar.py; cita-se arquivo e identificador do verbete.
- Steindorff, Koptische Grammatik, 1904 (03-dicionarios/steindorff-koptische-grammatik-1904, F123), aberta em imagem pelo parágrafo; página impressa = PDF menos 26.
- Gerador do leitor (ferramentas/leitura-fluida), no fim de cada lote.
- Leitor independente: um subagente por vez (F109, L088).

Avaliar depois, com decisão de Walber: Coptic Dictionary Online, se o Azevedo falhar em verbetes; Petermann 1851 em imagem, se as diferenças contra Schmidt pesarem no sentido.

## Mudanças

- 24/12/2026, Walber: F114 (baixar o copta do Coptic Scriptorium) e F115 (traduzir agora, em paralelo com o Evangelho de Tomé).
- 24/12/2026, Walber: F118, estilo do capítulo 1 aprovado sem ajuste.
- 24/12/2026, Walber: F120, baixar o léxico grego Liddell-Scott-Jones do Perseus. Três marcas [?] retiradas do capítulo 1; cerca de 15 min, fora das etapas.
- 24/12/2026, Walber: F123, baixar a gramática copta de Steindorff (1904). Uma dúvida de análise fechada; uma divergência aberta sobre o tempo segundo; cerca de 20 min, fora das etapas.
- 24/12/2026, Walber: F124, tempo segundo traduzido por foi ... que no livro inteiro, contra a leitura de passado simples de Steindorff.
- 24/12/2026, Claude: o preparo ficou por capítulo, sem índice geral do Azevedo nem mapa geral de páginas; a página de cada palavra entra no glossário quando é aberta.

## Lições

- Listar o repositório antes de buscar na web: a lista de pastas do Coptic Scriptorium mostrou pistis-sophia; a busca na web não.
- Edição declarada no cabeçalho não é a edição do texto: o cabeçalho cita Petermann e Schmidt, a nota diz Marcion sobre Petermann, e a amostra confirmou diferenças.
- Na Brill, o número de Schmidt vem no alto da página copta; o do pé é o da Brill.
- A contagem de palavras do corpus é de partes de palavra: 911 unidades e 397 palavras escritas no capítulo 1.
- O leitor independente derrubou notas, não tradução: um verbete dado como ausente estava no Abbott-Smith, uma nota de aparato estava ligada à linha errada e uma troca mudava o número.
- Palavra grega com verbete no léxico não perde o [?] sozinha: o verbete precisa trazer o sentido usado (προβολή e χαραγμή não trazem).
- Abrir a gramática antes de escrever que a função de uma forma não foi conferida: Steindorff cita a própria frase 1:18.
- Registros compartilhados com outra sessão: reler o fim do arquivo antes de gravar e levar só o próprio trecho no commit.
- Ritmo medido no lote 1 (capítulos 2 a 6): 5,2 minutos por 100 palavras da fonte, com 23 minutos do leitor independente; é um lote só, de narrativa simples, e por isso só o resto do livro 1 foi refeito.
- O leitor independente acerta onde a releitura não acerta: sujeito copta posto no fim e seguido de relativa (6:11), nota que diz nenhum dicionário sem abrir o boáirico (4:16), relativa no presente levada ao passado (4:7). Procurar esses três casos antes de chamar o leitor.
- Ritmo medido no lote 2 (capítulos 7 a 11): 1,9 minuto por 100 palavras da fonte, com 17 minutos do leitor independente. O resto do livro 1 foi refeito a 4, porque os salmos ainda não começaram.
- Remissões escritas de memória saem erradas: conferir por script antes do leitor. Nota que conta uma correção do manuscrito escreve a forma antes e a forma depois.
- Ritmo medido no lote 3 (capítulos 12 a 16): 1,6 minuto por 100 palavras da fonte, com 8 minutos do leitor independente. A previsão do resto do livro 1 fica em 4.
- Em copta, todos concorda com o nome a que se liga (15:5, a força de todos eles): procurar por script antes do leitor.
- Ritmo medido no lote 4 (capítulos 17 a 21): 1,6 minutos por 100 palavras da fonte, com 8 minutos do leitor independente. A previsão do resto do livro 1 fica em 4.
- Seu cola no sujeito mais próximo: quando o possessivo copta é de outra pessoa ou número que o sujeito, escrever dele ou deles (21:7).
- Ritmo medido no lote 5 (capítulos 22 a 26): 1,5 minutos por 100 palavras da fonte, com 6 minutos do leitor independente. A previsão do resto do livro 1 fica em 4.
- Em copta a negação passa aos verbos seguintes; em português o não se repete quando o sujeito muda (26:6).
- Ritmo medido no lote 6 (capítulos 27 a 31): 1,1 minutos por 100 palavras da fonte, com 9 minutos do leitor independente. A previsão do resto do livro 1 fica em 4.
- O verbo copta diz ele ou ela; quando há dois sujeitos possíveis, o português escreve o pronome (30:6 e 30:8).
- Ritmo medido no lote 7 (capítulos 32 a 36, os primeiros com salmos): 1,2 minutos por 100 palavras da fonte, com 9 minutos do leitor independente. A previsão do resto do livro 1 fica em 4.
- Remissão a outra frase se procura por script antes de escrever; de memória, cerca de quinze saíram erradas (L153).
