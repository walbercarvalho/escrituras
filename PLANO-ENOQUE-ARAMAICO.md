# Plano: 1 Enoque aramaico, testemunho 4Q201 (F83, F84)

Página do plano: https://claude.ai/artifact/AJGaUM7vzkqdDQHgAN3w9a (privada). Dados em plano/enoque-aramaico/dados.js; montagem com `montar_plano.py` do modelo em C:/Users/walbe/.claude/modelos/. Ao montar de novo, repor a linha `<meta name="claude:search" ...>` logo depois do `<title>` antes de publicar.

## Objetivo

Traduzir direto do aramaico, em rascunho conferido, o testemunho 4Q201 (Enoque a), a cópia mais antiga do livro em Qumran: seis colunas com os capítulos 1 a 11 de 1 Enoque, os Vigilantes que Jubileus retoma, com notas de variante dos paralelos 4Q202 e 4Q204, leitor e balanço.

Pronto quando:

- as seis colunas de 4Q201 estiverem traduzidas pelo método do AGENTS.md (análise, Jastrow com página, conferência palavra por palavra, leitor independente), com o estilo da coluna i aprovado por Walber;
- as reconstruções do editor estiverem entre colchetes, com nota, e a letra conservada conferida na transcrição diplomática de Milik; os paralelos de 4Q202 e 4Q204 só em nota;
- glossário, REVISAO-PENDENTE, leitor do livro e estante estiverem gerados, e DIARIO, PROGRESSO, LICOES e balanço escritos, com commit por lote.

## Escopo

Dentro: 4Q201 colunas i a vi, texto da Study Edition (p.398-405 / PDF423-430), conferido nas imagens da edição e de Milik (p.139-163, 340-343, pranchas I-V); notas de variante com 4Q202 (ii, iii, iv) e 4Q204 (i, ii) onde mudam o sentido; nomes dos Vigilantes e demais termos pelo GLOSSARIO.md, com as formas já fixadas em 1QapGen e Jubileus quando o original for o mesmo; leitor (F45) e estante no fim do lote.

Fora: os outros testemunhos como textos próprios (cada um depende de nova escolha de Walber); 1 Enoque em ge'ez e os fragmentos gregos, que não estão na pasta (F15); o Livro dos Gigantes (4Q203, opção H da FILA); completar lacunas ou misturar leituras no corpo do texto; o sistema de validação das dúvidas (F28).

Levantamento dos testemunhos: CATALOGO.md, seção 10.

## Etapas

| Nº | Etapa | Quem | Previsto | Real | Tokens | Modelo | Estado |
|---|---|---|---|---|---|---|---|
| 0 | Livro e testemunho escolhidos (F83, F84) | os dois | sem previsão | ~5 min | não medido | Opus 5.5 | feita |
| 1 | Levantamento dos 11 testemunhos com páginas; conferência do Jastrow | Claude | 1 h | ~1 h (aprox.) | ~250 mil | Opus 5.5 | feita |
| 2 | Plano em etapas | Claude | 20 min | ~20 min (aprox.) | 50–80 mil | Opus 5.5 | feita |
| 3 | Preparar a fonte: 4Q201 i-vi linha a linha, conservado marcado pela transcrição diplomática de Milik | Claude | 45 min | ~40 min | 150–250 mil | Sonnet 5.5 (feito com Opus 5.5) | feita, 10/12 |
| 4 | Coluna i: análise, Jastrow, tradução, conferência, comparação com o apoio | Claude | 1 h | ~1 h 30 | 200–350 mil | Opus 5.5 | feita, 10/12 |
| 5 | Walber ajusta o estilo da coluna i | Walber | 15 min | ~10 min | ~10 mil | | feita, 10/12, aprovado (F86) |
| 6 | Lote ii-vi: análise, Jastrow, tradução e conferência | Claude | 3 h | ~40 min (aprox., três consulentes do Jastrow em paralelo) | 0,8–1,2 milhão (gasto ~1 milhão com os subagentes, aprox.) | Opus 5.5 | feita, 10/12 |
| 7 | Leitor independente do lote, propostas conferidas antes de entrar | Claude | 40 min | ~15 min (aprox.) | 200–400 mil (leitor ~245 mil) | Fable 5.2 no leitor, Opus 5.5 na conferência | feita, 10/12: 18 propostas, 18 aplicadas |
| 8 | Notas de variante com 4Q202 e 4Q204 (em paralelo com a 7) | Claude | 45 min | ~20 min (aprox.) | 150–250 mil | Opus 5.5 | feita, 10/12: 13 diferenças, 24 restaurações confirmadas |
| 9 | Glossário, tabela de nomes, leitor do livro e estante | Claude | 30 min | ~20 min (aprox.) | 60–100 mil | Sonnet 5.5 (feito com Opus 5.5) | feita, 10/12 |
| 10 | Balanço, lições, registros e commit | Claude | 30 min | ~20 min (aprox.) | 80–150 mil | Sonnet 5.5 (feito com Opus 5.5) | feita, 10/12 |
| 11 | Aprovação de Walber | Walber | ~30 min de leitura | ~1 min | | | feita, 10/12: aprovado (F87) |

Plano concluído em 10/12/2026: rascunho de 4Q201 aprovado por Walber (F87). Dúvidas [?] e nomes seguem para a revisão futura (F28).

## Ferramentas

- Python 3.14 com PyMuPDF (.etapa0-deps): extração, imagens das páginas, contagens e geração. Aramaico só por script em UTF-8.
- Study Edition e Milik (01-fontes/mar-morto): texto-base, imagens, transcrição diplomática e pranchas.
- Jastrow I-II (03-dicionarios): dicionário de aramaico do projeto; o corpus é outro, então conferir o uso em Qumran.
- Glossário aramaico-grego-etíope de Milik (p.367-407 / PDF382-422): apoio ao Jastrow nas palavras de Enoque.
- Gerador do leitor (ferramentas/leitura-fluida) e gerar-html-1qapgen.py como base do HTML de estudo.
- Subagentes: leitor independente noutro modelo.
- Nada novo a instalar. O ge'ez e o grego de 1 Enoque só entrariam por pedido a Walber (F14, F25); não são necessários para 4Q201.

## Mudanças

Nenhuma até agora.

## Lições

- 10/12/2026: a Study Edition não traz todas as peças de Milik (4Q201 vi com 12:4-6, 4Q204 vii, 4Q206 xx-xxi, 4Q212 i). Na etapa 3, perguntar a Walber se 4Q201 vi 12:4-6, de identificação incerta segundo o próprio Milik (p.163 / PDF178), entra em nota ou fica fora.
- 10/12/2026: a pergunta da F84 disse 11 unidades para 4Q204; a contagem da Study Edition dá 10. Números da pergunta saem do mesmo script da tabela (L099).

## Mudanças

- 10/12/2026, Walber, F85: as peças de 4Q201 vi lidas por Milik como 12:4-6 entram em nota da coluna vi, com [?]. Impacto: alguns minutos a mais na coluna vi; escopo igual.

## Lições das etapas 3 e 4

- Extrair o aramaico da Study Edition caractere a caractere, da direita para a esquerda, com os colchetes espelhados; a extração por palavras embaralha a linha.
- Study Edition e Milik não leem igual (i,6: גבור e גברו). Conferir cada linha nas duas; diferença vai para nota pela F37.

## Lições das etapas 6 e 7

- A extração caractere a caractere põe fora do lugar as letras impressas acima da linha e o vacat: seis casos no lote, todos achados na imagem. Conferir cada inserção acima da linha e cada vacat na imagem antes de traduzir.
- Dividir o Jastrow entre três consulentes em paralelo, com roteiro comum e imagem obrigatória, levou cerca de 20 minutos para 100 verbetes. O dicionário mudou nove escolhas (por exemplo אדיק, examinar; Ithpeel de רמי, lançar-se); ler o verbete antes de fechar o português.
- O leitor independente achou sobretudo páginas de Milik erradas (colunas iv-vi) e tratamentos desiguais da mesma forma (ד[ן, לכן, קלה). Conferir páginas pela camada de texto do PDF antes de citar.

## Lições da etapa 8

- O paralelo restaurado não é evidência: o editor costuma restaurá-lo a partir do próprio 4Q201. Só a letra fora de colchetes nos dois testemunhos conta.
- A faixa de versos do paralelo vem do cabeçalho inglês da Study Edition, não do número da coluna: 4Q202 iv, previsto no plano, não cruzava com 4Q201.
- Guardar o script de extração junto do material: o da etapa 3 não foi salvo e teve de ser refeito.

## Lições da etapa 9

- O gerador do leitor esperava colunas em romano maiúsculo; 4Q201 usa minúsculas. Um ajuste de uma linha resolveu, e os leitores dos outros livros saíram idênticos: conferir isso a cada livro novo.
