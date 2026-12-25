# Plano: Evangelho de Tomé em copta, Códice II de Nag Hammadi (F111 a F113)

Página do plano: https://claude.ai/artifact/LS4eBoEzkt6KDGC4xhNxA1 (privada). Dados em plano/tome/dados.js; montagem com `montar_plano.py` do modelo em C:/Users/walbe/.claude/modelos/. Ao fim de cada etapa, atualizar os dados, montar, publicar o mesmo arquivo e atualizar este Markdown.

## Objetivo

Traduzir direto do copta, em rascunho conferido, o Evangelho de Tomé inteiro (Códice II de Nag Hammadi, páginas 32 a 51, prólogo e 114 ditos), com os fragmentos gregos de Oxirrinco em nota onde mudam o sentido, leitor e balanço. É o primeiro texto copta do projeto.

Pronto quando:

- as 20 páginas estiverem traduzidas pelo método do AGENTS.md (análise, Azevedo com página, conferência palavra por palavra, leitor independente por lote), com o estilo da página 32 aprovado por Walber;
- cada linha tiver página e linha do códice, e o texto digital de Dilley estiver conferido na imagem Brill, com as letras restauradas entre colchetes e as trocas registradas (F37);
- as diferenças dos fragmentos gregos (P. Oxy. 1, 654 e 655) que mudam o sentido estiverem só em nota;
- glossário, REVISAO-PENDENTE, leitor do livro e estante estiverem gerados a cada lote, e DIARIO, PROGRESSO, LICOES e balanço escritos, com commit por lote.

## Escopo

Dentro: NHC II 32,10 a 51,28, no texto digital de Paul Dilley (Coptic Scriptorium 6.2.0, CC-BY 4.0, F112), conferido nas imagens da edição de Layton (Brill, NHC II,2-7, vol. I, PDF 57 em diante); a página do códice como unidade (F113), com o dito marcado onde começa; notas com os fragmentos gregos de Oxirrinco, que estão no mesmo volume; nomes e termos pelo GLOSSARIO.md, na forma grega em que o copta os recebeu (F13); leitor (F45) e estante por lote.

Fora: os outros tratados de Nag Hammadi (ficam na fila; só o Tomé tem copta digital livre encontrado); tradução dos fragmentos gregos como texto próprio; tradução e notas inglesas de Layton, Lambdin e Attridge (direitos reservados); sistema de validação das dúvidas (F28).

Fontes: 01-fontes/copta-nag-hammadi/coptic-scriptorium-tome/FONTE.md.

## Etapas

Estimativas de ordem de grandeza, tiradas de 1QS e de 1 Enoque em ge'ez. O Tomé tem 670 linhas e 6.521 palavras na fonte.

| Nº | Etapa | Quem | Previsto | Real | Tokens | Modelo | Estado |
|---|---|---|---|---|---|---|---|
| 0 | Tratado escolhido (F111) | os dois | sem previsão | ~25 min | ~250 mil | Opus 5.5 | feita |
| 1 | Fonte baixada (F112) e unidade de trabalho (F113) | os dois | sem previsão | ~15 min | ~100 mil | Opus 5.5 | feita |
| 2 | Plano em etapas | Claude | 20 min | ~10 min | 60–100 mil | Opus 5.5 | feita |
| 3 | Preparar: arquivo de trabalho por página, com dito e lema; mapas de página do Azevedo e do Brill; fragmentos gregos localizados | Claude | 1 h | ~15 min | 200–350 mil | Sonnet 5.5 | feita |
| 4 | Página 32 (prólogo, ditos 1 e 2, começo do 3): imagem Brill, análise, Azevedo, tradução, conferência, grego de P. Oxy. 654 em nota, leitor independente | Claude | 1 h 30 | ~1 h 30 (1 h do leitor independente) | 300–500 mil | Opus 5.5 (Fable 5.2 no leitor) | feita |
| 5 | Walber ajusta o estilo da página 32 | Walber | 15 min | ~5 min | | | feita: aprovado sem ajuste (F116) |
| 6 | Lote 1: páginas 33 a 37 | Claude | 5 h | ~1 h (~16 min do leitor independente) | 1,5–2,5 mi (previsto; não medido) | Opus 5.5 e 5.6 (Fable 5.2 no leitor) | feita |
| 7 | Lote 2: páginas 38 a 42 | Claude | 4 h 30 | ~50 min (~18 min do leitor independente) | 1,5–2,5 mi (previsto; não medido) | Opus 5.6 (Fable 5.2 no leitor) | feita |
| 8 | Lote 3: páginas 43 a 47 | Claude | 1 h 15 (era 4 h 30) | ~1 h (~20 min do leitor independente) | 1,5–2,5 mi (previsto; não medido) | Opus 5.6 (Fable 5.2 no leitor) | feita |
| 9 | Lote 4: páginas 48 a 51 e título final | Claude | 1 h (era 3 h 30) | ~40 min (~16 min do leitor independente) | 1–2 mi (previsto; não medido) | Opus 5.6 (Fable 5.2 no leitor) | feita |
| 10 | Conferência final por script | Claude | 45 min | ~15 min | 200–400 mil (previsto; não medido) | Opus 5.6 | feita |
| 11 | Balanço, lições, registros e commit | Claude | 45 min | ~5 min | 150–300 mil (previsto; não medido) | Opus 5.6 | feita |
| 12 | Aprovação de Walber | Walber | ~30 min | ~10 min | | | feita: aprovado (F132) |

## Ferramentas

- Python 3.14 com PyMuPDF (.etapa0-deps): TEI, imagens, contagens, geração. Copta só por script em UTF-8.
- thomas_gospel.xml (Dilley): texto-base, com lema e classe de cada palavra.
- Brill, NHC II,2-7, vol. I (Layton): conferência de cada página em imagem, colchetes, aparato e fragmentos gregos.
- Azevedo (saídico): dicionário do projeto para o copta, aberto em imagem. Takla (boáirico) só como apoio.
- Nag Hammadi Library em inglês (02-apoio-ingles): conferência de omissões.
- Gerador do leitor (ferramentas/leitura-fluida); agentes um por vez (F109) como leitor independente.

A avaliar: Coptic Dictionary Online (CC-BY-SA), se a página 32 mostrar verbetes faltando no Azevedo; depende de decisão de Walber e da F14.

## Mudanças

- 24/12/2026, Walber, F111 a F113: Evangelho de Tomé; download do copta de Dilley; página do códice como unidade.

## Mudanças e lições, 24/12/2026

- gerar.py do leitor passou a aceitar página em algarismos; ferramentas/gerar-html-tome.py faz a versão de estudo. Leitores dos outros livros conferidos: saíram idênticos.
- L136: contar no arquivo antes de afirmar o que a fonte digital marca; cada afirmação de nota aponta a página que a diz.
- Lote 1 (páginas 33 a 37): cerca de 1 h, contra 5 h previstas. As previsões dos lotes 2 a 4 ficam como estão até o segundo lote confirmar o ritmo.
- L137: ler o leitor em texto corrido depois de gerar; nome composto com linha própria na tabela; hífen não fica no fim da linha. A glosa citada de um dicionário é a que ele dá.
- Escolhas de Walber para o lote 1, todas feitas: solitários em 36,4-5 (F117); Pai com maiúscula (F119); copta de Layton em 34,15, 34,24-25, 35,2 e 36,15 (F121); um só em 37,29-30 (F122).
- Lote 2 (páginas 38 a 42): cerca de 50 min, contra 4 h 30 previstas. O ritmo do lote 1 se confirmou; as previsões dos lotes 3 e 4 caem para 1 h 15 e 1 h.
- L142: antes do leitor independente, listar por script cada palavra copta com o português que recebeu nas páginas novas e nas anteriores.
- Escolhas de Walber para o lote 2: Filho com maiúscula em 40,1 e 40,28 (F125) e Espírito Santo em 40,29 (F126).
- Lote 3 (páginas 43 a 47): cerca de 1 h de trabalho, contra 1 h 15 prevista, sem contar uma pausa de 2 h 30. A previsão do lote 4 fica em 1 h.
- L144: palavra que o editor explica por outro dialeto se procura no dicionário pela forma desse dialeto, antes de aceitar a correção de outros editores.
- Escolha de Walber para o lote 3: senhor com minúscula em 46,8 (F128).
- 25/12/2026, lote 4 (páginas 48 a 51 e título final): cerca de 40 min, contra 1 h prevista. O texto inteiro do tratado está em rascunho.
- L147: em dito com paralelo nos evangelhos, desconfiar da frase que soa conhecida; o verbete aberto decide. Na imagem, conferir também se falta uma palavra inteira.
- Escolhas de Walber para o lote 4: Deus em 49,30 (F129), filho do homem com minúscula em 48,2 (F130) e pai e mãe com minúscula em 49,32-50,1 e 50,17 (F131).
- 25/12/2026, conferência final: cerca de 15 min, contra 45 min previstos. Quatro linhas mudadas (36,28, 36,35, 40,32 e 42,35) e 16 linhas novas no glossário; 0 erros de forma no fim.
- L149: conferir por script, ao fim de cada lote, que cada termo novo tem linha no glossário; ler em sequência o fim de uma página e o começo da outra.
- 25/12/2026, balanço: cerca de 5 min, contra 45 min previstos. Duas notas da página 32 e o registro de 49,20 corrigidos; o texto português não mudou. Falta só a aprovação de Walber.
- L151: levar a resposta de Walber à nota que fazia a pergunta; conferir na fonte cada frase do balanço.
- 25/12/2026, Walber, F132: texto, termos e nomes aprovados. Plano encerrado. As 14 dúvidas em REVISAO-PENDENTE seguem para a revisão futura (F28).
