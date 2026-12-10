# Releitura A dos capítulos 47-50 de Jubileus (F55), 09-10/12/2026

Walber respondeu "Sim, reler 47-50" (F55): a frente A da F49 foi estendida aos capítulos 47 a 50, que no lote 46-50 tiveram só a frente C.

## Método

- Fonte: CSCO510, p.239-255 (PDF256-272), texto e aparato em imagem; Leslau nas páginas citadas nas propostas.
- Quatro leitores Sonnet, um por capítulo, releram palavra por palavra pelo critério F51 e gravaram propostas com página e linha (propostas-NN-A.json/.md). A sessão principal julgou cada uma contra o ge’ez (folha-NN-A.md).
- Montagem: montar_aceitas.py e montar_s.py; aplicação: aplicar_lote.py e aplicar_s.py; registro em aplicadas.json.

## Resultado

- Propostas: 56 (47: 3, todas achados sem troca; 48: 11; 49: 26; 50: 14, mais 2 da sessão).
- Trocas aplicadas: 40 (26 no português, 12 nas notas, 2 em títulos). Recusadas: 2.
- Versículos com o texto mudado: 22 de 67 (47: 0 de 12; 48: 7 de 19; 49: 10 de 23; 50: 5 de 13).
- Marcas [?]: nenhuma entrou ou saiu; o livro segue com 185.
- verificar.py: 1308 registros, 0 falhas.

Principais trocas:
- "e" de lista, de apódose e preposição repetida que faltavam: 48:4, 48:5, 48:14, 48:16, 48:18, 49:6, 49:9, 49:17, 49:18, 50:5, 50:7, 50:9, 50:10.
- 48:7: vieram à terra (ውስተ), era sobre.
- 48:10: O mal, porém, ... e a cura. ፈውሰ é o acusativo de ፈውስ; o ሰ final não é a partícula, e o -ሰ está em እከየሰኬ. O -ኬ fica sem par.
- 49:1: que [a] faças (ትግበር sem sufixo no impresso).
- 49:2: criada (ላእኪት, como ለአኪት), era serva; título acompanha.
- 49:13 e 49:14: não convém que (ኢይከውን), como 49:12.
- 49:21: e, se não (ወእመ ፡ አኮ), como 46:13; a nota diz que o sentido é ou.
- 49:23: a fizestes (sufixo -ዋ de ገበርክምዋ).
- 50:2: e o ano dele, porém (ወዓመቶሰ).
- Sessão: título de 49:9 desarraigado passou a extirpado (L092), e a nota registra o ወ de apódose.

Recusadas: 50:12, as duas propostas de e seja. ወእመሂ ... ወእመሂ é correlação disjuntiva (seja ... seja); o livro verte ወእመኒ disjuntivo por ou, sem e, em 20:4, 30:7 e 50:8.

## Conferências

- contar_e.py 47-50: avisos restantes abertos um a um; todos são numeral (47:1, 48:1, 48:15, 48:16, 48:18, 49:1, 49:10), ወ da raiz (47:9, 47:10, 48:14, 49:8, 49:12, 50:11), jussivo (49:22), nem (49:21), ou de ወእመኒ (50:8), seja de ወእመሂ (50:12) ou tempo e tempo explicado em nota (50:13).
- Títulos de nota conferidos contra as trocas (L092).
- Análises de 48, 49 e 50 com adendo "Releitura A (F55)" (L091), por adendo_analise.py.
- GLOSSARIO e REVISAO-PENDENTE: gloss_47_50.py e rp_47_50.py. HTML e leitor gerados de novo.

## Pontos para Walber, sem troca

- ወእመሂ e ወእመኒ disjuntivos sem e (50:8, 50:12).
- -ሂ e -ኒ depois de ዘ e de pronome (50:8, 50:12, 49:7, 49:15, 49:22).
- ሕዝብ singular com verbo plural (48:14, 49:16).
- 48:18 ተቀንዩ (serviram ou foram sujeitados); o -ኬ de 48:10.
- 47:4, 47:8, 47:12: pronome ela/ele sem colchetes.
- 48:12 apesar de por በ; 49:9 እንዘ ፡ ንጹሕ por relativo; 49:13 existencial por jussivo; 50:8 e 50:12 perfeito por futuro do subjuntivo.

## Não conferido

- CSCO511 não foi aberto nesta releitura, exceto pelo que as notas já citavam.
- Leslau: só qny I (p.437/PDF489) foi reaberto; os demais verbetes vêm do glossário.

## Falta no livro

Frente D (nomes e critério para Tosaka), revisor independente e balanço.
