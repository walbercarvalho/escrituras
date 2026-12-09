# Revisão de Jubileus, lote 31-35 (F49, frentes A e C)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Segue sem parada, pela F49 e pela F51.

## Como foi feito

1. Roteiro comum: [ROTEIRO-LOTES.md](../ROTEIRO-LOTES.md), com a triagem de [triagem-26-35.md](../triagem-26-35.md). Frente A: um leitor Sonnet por capítulo. Frente C: um leitor Opus para as 15 marcas [?] dos cinco capítulos (F50).
2. A sessão principal conferiu cada proposta contra o ge’ez e decidiu em [aceitas.json](aceitas.json).
   - Ajuste: 35:12, "não nos deixou faltar nem coisa alguma". Depois de negação, o ወ fica "nem".
   - Recusa: 35:26 #8, pelo mesmo critério.
3. `../simular.py`: 53 trocas, nenhum choque. `aplicar_lote.py` aplicou; registro em [aplicadas.json](aplicadas.json).
4. `../contar_e.py` apontou 14 versículos depois das trocas; 13 eram falso alarme (ወ da raiz, números, ወእደ "onde").
   - Em 33:16, ሥርዓት ፡ ወኵነኔ ፡ ወሕግ tinha perdido o primeiro "e". A sessão principal pôs "a ordenança e o julgamento e a lei", por [propostas-33-S.json](propostas-33-S.json) e `aplicar_s.py`.
5. Pendências sincronizadas.
6. Glossário e REVISAO-PENDENTE acertados por `../gloss_26_35.py` e `../rp_26_35.py`.
7. Livro e leitor gerados de novo; `verificar.py`: 1308 registros, 0 falhas.

## Números

- Unidades relidas: 137 (31:1 a 35:27).
- Propostas: 66 (43 A, 22 C, 1 da sessão principal).
  - Aplicadas: 54 trocas, 37 no português, 15 nas notas e 2 em títulos de nota.
  - Recusadas: 1.
  - Sem troca (achado só registrado ou marca mantida): 11.
- Versículos com o texto português mudado: 31 de 137 (capítulo 31: 7; 32: 7; 33: 6; 34: 4; 35: 7).
- Trocas por tipo: palavra caída 27; [?] reformular 9; [?] fechar 9; forma verbal 3; termo 2; análise não seguida 2; colchetes 1; nota 1.
- Marcas [?]: de 15 para 11 no lote.

## Correções de sentido mais importantes

- 31:3 e 31:8: ali, repondo ህየ.
- 31:15: chefes, sem marca. Leslau malʾak p.303/PDF355: governor, prince, chief; como em 15:20.
- 32:6: ao amanhecer (era [cada manhã] que amanhecia[?]). Leslau ʾənta ṣəbḥat, at dawn, p.545/PDF597.
- 32:10: a nota citava ዳግመ, mas o texto tem ካዕበ; a variante é ዓሥራተ.
- 32:12: de colher[?] a semente do ano. ሐሪፍ é infinitivo com objeto.
- 32:13: e o que envelhecer. O relativo de ወዘይበሊ foi reposto.
- 32:18: muitíssimo, muito (ፈድፋደ ፡ ጥቀ).
- 33:15: vida, sem marca (raiz ḥyw; Leslau p.252/PDF304).
- 34:5: arrebataram, sem marca. ተማሠጡ, com ā, é ativo; o passivo é dos mss. 21 e 38.
- 34:13: neste dia (era naquele; o impresso tem ዛቲ).
- 35:1: a respeito do seu pai e a respeito do seu irmão.
- 35:14: e são dos que são extirpados (repõe o segundo እሙንቱ).
- 35:21: o que me disseres (ዘትቤልኒ, imperfeito; era disseste).
- 35:27: três jubileus e uma semana e um ano.
- Partículas repostas: -ሰ porém em 31:7, 32:33 e 35:7; -ኒ também em 35:22; o "e" das listas em 31:2, 31:7, 31:11, 31:14, 31:15, 32:4, 32:6, 32:31, 34:3, 34:7 e 33:16.

## Pontos para Walber

- -ኒ depois de pronome: 35:15 e 35:17 (ወአንቲኒ sem "também").
- 32:18: no impresso, አልሀቀከ parece ter ሀ, o que daria o perfeito. A forma recebida fica até a F37 ser concluída. Pode valer também para 15:4, 15:8 e 15:20.
- 35:12: ዘባረከ está na terceira pessoa, e o português tem "por teres abençoado", como o CSCO511.
- 34:5: o passivo continua defensável, se Walber preferir a variante de 21 e 38.
- Achados sem troca:
  - 31:17-18: ሕዝብ singular com verbos plurais;
  - 31:28: o -ሰ de ከመሰ;
  - 34:2: os sete reis, por ሰብዐቲሆሙ, "os sete deles"; a nota agora explica;
  - 34:13: ከመ vertido por dois-pontos;
  - 34:15: perecera ao lado de pereceu;
  - 35:13: multiplicou o mal nas suas obras, com palavras sem colchetes.

## Limites

- Não é validação filológica.
- 32:6: o Leslau transcreve ጽ, e o impresso tem ጸ.
- 32:18: a comparação de ሀ e ህ foi feita com um ህ em outra fonte.
- 34:4: a primeira letra de ኦመ (ኦ ou አ) não ficou separada no aparato, que está em resolução baixa.
- 35:12: no aparato, ከ ou ኩ não ficou seguro.
- O Lexicon de Dillmann não está na pasta; o que se diz dele vem do CSCO511.
