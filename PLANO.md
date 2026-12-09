# Plano: leitor e estante dos livros traduzidos (F45)

Página do plano: https://claude.ai/artifact/NeCsuC5bNggA7ZykAPYM61 (privada). Dados em plano/dados.js; montagem com `montar_plano.py` do modelo em C:/Users/walbe/.claude/modelos/.

## Objetivo

Levar o leitor de Jubileus, no estilo Kindle, a todos os livros traduzidos, com uma estante que leva a cada um, para que cada livro novo (Enoque, Nag Hammadi e os seguintes) já saia com o seu leitor ao fim de cada lote.

Pronto quando:

- Jubileus, Regra da Comunidade (1QS) e Gênesis Apócrifo abrem no leitor, cada um no seu arquivo.
- Nomes na forma portuguesa com o original entre parênteses na primeira vez de cada capítulo ou coluna; nomes de Deus pela F45.
- A estante mostra as capas e leva a cada livro.
- Teste em celular e computador passou, e o gerador aceita um livro novo só com uma ficha e uma tabela de nomes.

## Escopo

| Dentro | Fora |
|---|---|
| Gerador único, com uma ficha por livro | Traduzir Enoque e Nag Hammadi: entram pelo método, lote a lote |
| Leitor comum (modelo, CSS e JS) | Nomes de Deus em copta e grego: decididos nos primeiros textos dessas línguas |
| Jubileus no gerador novo, com as exceções já registradas (Sala Sadimaw, Robel em 34:8) | Mudar a versão de estudo ou o glossário |
| 1QS e Gênesis Apócrifo (com 1Q20): tabelas de nomes e texto corrido, com parágrafo no vacat e na troca de coluna | Publicar os leitores na internet |
| Estante com as capas dos livros | Rever traduções ou fechar dúvidas [?] (F28) |
| Passo 7 do método no AGENTS.md (feito) | |

## Etapas

| # | Etapa | Situação | Modelo | Previsto | Real | Tokens | Quem |
|---|---|---|---|---|---|---|---|
| 0 | Decisões da F45 | feita | Opus 5.5 | sem previsão | ~15 min | não medido | os dois |
| 1 | Gerador único com ficha por livro e leitor comum | feita | Opus 5.5 | 1 h | ~1 h (estimado) | 150–250 mil | Claude |
| 2 | Jubileus no gerador novo, conferido contra o arquivo atual | feita | Sonnet 5.5 | 20 min | ~10 min | 40–80 mil | Claude |
| 3 | Tabela de nomes de 1QS | feita | Opus 5.5 | 45 min | ~25 min | 100–180 mil | Claude |
| 4 | Leitor de 1QS | feita | Sonnet 5.5 | 30 min | ~10 min | 60–100 mil | Claude |
| 5 | Tabela de nomes do Gênesis Apócrifo | feita | Opus 5.5 | 45 min | ~25 min | 100–180 mil | Claude |
| 6 | Leitor do Gênesis Apócrifo, com 1Q20 | feita | Sonnet 5.5 | 30 min | ~10 min | 60–100 mil | Claude |
| 7 | Estante (em paralelo, depois da 1) | feita | Sonnet 5.5 | 30 min | ~10 min | 40–80 mil | Claude |
| 8 | Teste em celular e computador e revisão independente | feita | Fable 5.2 no revisor | 40 min | ~30 min, com o revisor | 80–150 mil | Claude |
| 9 | Walber confere no Chrome | feita | | 15 min | ~10 min | ~10 mil | Walber |
| 10 | Registro e commit | feita | Sonnet 5.5 | 15 min | ~15 min | 30–50 mil | Claude |

## Mudanças

Nenhuma até agora.

## Lições

- F44, 08/12/2026: o painel de navegador do app não redesenha a página oculta; os testes visuais passam a ser no Playwright, com servidor local.
- F44, 08/12/2026: mudar a aparência fazia a leitura recuar; o leitor guarda o versículo escolhido e volta a ele.

## Mudanças

- 08/12/2026, Walber: termos preservados dos rolos. Os de sentido único passam ao português (céus, vigilantes, gigantes); ruach, maskil, mevaqqer e tsiruq ficam transliterados.
- 08/12/2026, Claude: etapas 3 a 6 feitas juntas, com a mesma lógica nova do gerador; cerca de 1 h a menos que o previsto.

## Lições

- Nos rolos a frase atravessa a linha: o gerador olha a linha anterior para decidir início de frase e artigo.
- Glosa terminada em preposição ("Senhor da") carrega parte da frase: a preposição fica no texto quando a frase não a traz.
