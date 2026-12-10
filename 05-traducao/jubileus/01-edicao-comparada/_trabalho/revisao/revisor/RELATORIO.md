# Revisor independente de Jubileus (etapa 15 da revisão F49), 10/12/2026

## Método

- Amostra: uma unidade por capítulo, sorteada por sortear.py (semente 20261210): 50 unidades. amostra.json, amostra-1.md (1-25), amostra-2.md (26-50).
- Dois revisores Fable 5.2, sem a conversa da revisão, só com INSTRUCOES.md (AGENTS.md, F13, F51, F56, F57). Cada um gravou propostas com página e linha (propostas-R1, propostas-R2).
- A sessão julgou cada proposta contra o ge’ez (L088). Conferiu no impresso as duas de confiança alta: CSCO510 p.243/PDF260, aparato de 48:9 (ያውድቀከ no ms. 25; ያውድቅ em 47 58), e p.150/PDF167, aparato de 27:11 (ያልህቅ e ይባርክ no ms. 9). As demais páginas citadas foram abertas pelos revisores.
- aplicar.py grava as aceitas, com um ajuste (22:28), e as da sessão (propostas-S.json) que estendem o mesmo achado fora da amostra; registro em aplicadas.json. md01.py leva a troca de 1:5 ao Markdown do capítulo 1, que não sai do gerador.

## Resultado

- Propostas: 39 (R1: 15, das quais 8 com troca; R2: 24, das quais 20 com troca).
- Aceitas: 28 dos revisores, uma com ajuste; nenhuma recusada. Mais 10 da sessão. Total: 38 trocas (24 no português, 10 nas notas, 4 em títulos).
- Amostra: o texto mudou em 14 das 50 unidades (2:20, 3:31, 7:27, 15:11, 17:18, 21:18, 22:28, 27:11, 28:13, 36:14, 41:12, 43:20, 47:8, 48:9); 16 tiveram alguma troca. Fora da amostra: 1:5, 15:4, 15:9, 28:11, 28:14, 28:15, 28:18, 28:22 e 49:1.
- Marcas [?]: sem mudança, 185. verificar.py: 1308 registros, 0 falhas.

## Principais achados

- Sufixo -ከ assimilado ao ቅ final: ያልህቀ (27:11) e ያውድቀ (48:9) têm o sufixo; o te sai dos colchetes. A varredura dos [te] do livro não achou outro caso.
- ወጸውዐ masculino em 28:11-22: e ele chamou (era e chamou, que lia Leya como sujeito).
- ማእከሌየ ፡ ወማእከሌ-: entre mim e entre ti/vós em 1:5, 15:4, 15:9, 15:11.
- Coerência: ክብር honra também em 43:20 (era glória); ዐስብ salário em 47:8 (era paga, palavra de ደነስ).
- ወ depois de negação, nem: 17:18 e 21:18. ሞትኩ verbo: depois que eu morrer (7:27). ላዕለ ፡ ኵሎሙ: sobre todos (3:31). eu sem አነ retirado em 2:20. ሎቱ: concebeu para ele (41:12). nada a mais em 36:14.
- Notas e títulos: 35:9 (três formas), 49:12 e 49:1 (abater), 15:11 (voz de ተከሰቡ e ሮስ).

## Pontos para Walber, sem troca

- 6:38 e 35:9: እምድኅረ ፡ ሞትከ, depois da tua morte; ሞትከ pode ser o nome com sufixo ou o verbo (depois que morreres); sem troca.
- 8:10: ዘአሐዱ ፡ ሱባዔ, cardinal, vertido primeira.
- 9:5: Arara (አራራ), única ocorrência da grafia, sem nome tradicional; a nota não a identifica com Ararat.
- 10:7: ኵሎ singular vertido todos (ኵሎሙ só em 21 63).
- 20:9: እክል com quatro palavras no livro (pão, mantimento, grão, alimento); ሰገደ ፡ ለ vertido diante de, como በቅድሜሁ no mesmo versículo.
- 22:28: a construção ዘበኵሉ ፡ ልብየ ፡ ወዘበምሕረትየ; os dois com ficaram entre colchetes, e a redação fica para revisão.
- 27:11: አምላከ ፡ ሰዳይ em construto (Amlak de Saday), e o glossário fixa Amlak Saday.
- 40:1: ነቅሀ, despertou (7:10, 40:1) e acordou (32:1, 32:26, 33:4).
- 42:13: ዓመተ ፡ ዐባር com forma de singular, vertido os anos.
- 48:9 e outros: Faron sem artigo até o capítulo 41 e o Faron de 43 em diante.

## Leitura do resultado

Quase um terço das unidades sorteadas ainda tinha algo a trocar no texto depois das frentes A, B e C. Os achados são de três tipos: forma (sufixo, gênero do verbo, preposição repetida), coerência de termo entre capítulos distantes e nota que não acompanhou o texto. Nenhum muda o sentido do livro; vários mudam a fidelidade da palavra.

## Falta

Balanço do livro (etapa 16).
