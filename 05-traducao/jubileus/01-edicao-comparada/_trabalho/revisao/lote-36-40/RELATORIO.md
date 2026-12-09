# Revisão de Jubileus, lote 36-40 (F49, frentes A e C)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Segue sem parada, pela F49 e pela F51.

## Como foi feito

1. Roteiro comum: [ROTEIRO-LOTES.md](../ROTEIRO-LOTES.md), com a triagem de [triagem-36-40.md](../triagem-36-40.md) (27 unidades com sinal). Frente A: um leitor Sonnet por capítulo. Frente C: um leitor Opus para as 11 marcas [?] dos cinco capítulos (F50).
2. A sessão principal conferiu cada proposta contra o ge’ez e decidiu em [aceitas.json](aceitas.json).
   - Ajuste: 39:6, "as que [vinham] dentre as palavras de Abreham", como 27:8 (o leitor propôs "de dentro das").
   - Ajuste: 40:6, a nota diz que "fê-lo governar" ficou em 40:7 até esta revisão, que o trocou por "fê-lo dominar".
   - Recusa: 39:2 #1 e 40:12 #9, numeral composto com ወ ("dez e sete", "dez e oito centenas"). O livro tem "doze" para ዐሠርቱ ፡ ወክልኤቱ em 30:2 e 38, já mantido na revisão; a convenção vai a Walber.
   - Recusa: 40:9 #8. O ለ de ወለእለ marca o genitivo regido por በቅድመ, como በቅድሜሁ ፡ ለፈርዖን no mesmo versículo; "e dos que ouviam" fica.
3. `../simular.py`: 55 trocas, nenhum choque entre A e C (36:20 e 37:20 tinham propostas das duas frentes, em trechos diferentes). `aplicar_lote.py` aplicou; registro em [aplicadas.json](aplicadas.json).
4. `../contar_e.py` apontou 11 versículos depois das trocas; todos falso alarme: ወ da raiz (ወሰቀ, curvar o arco, Leslau p.620/PDF672, pela consulta da tradução; ወልደ, ወግር, ወርቅ, ወሀቦ, ወልታ) e numerais (ወኃምስ, ወክልኤቱ, ወሰብዐቱ, ወሰማኒተ). Nenhum "e" caído ficou.
5. Títulos de nota com a palavra trocada (L092): 37:1 (irritar-se), 37:2 (deixar), 37:6 (arrancar), 37:14 (ele, por sua vez), 40:7 (fazer governar), 40:8 (Governar). A nota de 37:18 ainda dizia "e a cada". Corrigidos pela sessão em [propostas-37-S.json](propostas-37-S.json) e [propostas-40-S.json](propostas-40-S.json), com `aplicar_s.py`. Os títulos de 37:18 e 39:18 vieram da frente C.
6. Pendências sincronizadas.
7. Glossário e REVISAO-PENDENTE acertados por `../gloss_36_40.py` e `../rp_36_40.py`.
8. Livro e leitor gerados de novo; `verificar.py`: 1308 registros, 0 falhas.

## Números

- Unidades relidas: 104 (36:1 a 40:13).
- Propostas: 76 (52 A, 17 C, 7 da sessão principal).
  - Aplicadas: 62 trocas, 30 no português, 24 nas notas e 8 em títulos de nota.
  - Recusadas: 3.
  - Sem troca (achado só registrado ou marca mantida): 11.
- Versículos com o texto português mudado: 25 de 104 (capítulo 36: 7; 37: 7; 38: 3; 39: 4; 40: 4).
- Trocas por tipo: nota 15; termo 14; palavra caída 14; [?] reformular 12; forma verbal 3; [?] fechar 3; colchetes 1.
- Marcas [?]: de 11 para 10 no lote; no livro, de 197 para 196.

## Correções de sentido mais importantes

- 36:9: será extirpado (ይሤሮ, ሠረወ com ሤ; era arrancado), e quem tenha buscado (ዘኀሠሠ, perfeito).
- 36:12: a torre [e] tudo: o texto-base não tem ወ antes de ኵሎ; o "e" é de outros manuscritos.
- 36:14: Vendi a ele, a Yaaqob (ሎቱ ፡ ለያዕቆብ, como 9:1).
- 37:1: iraram-se (ተምዐ; era irritaram-se). 37:2 e 38:8: abandonar (ኀደገ com pessoa por objeto).
- 37:7: Não vades nem façais (ወ depois de negação).
- 37:18: ao amanhecer, sem marca (era a cada manhã[?]). Leslau ʾənta ṣəbḥat, at dawn, p.545/PDF597, como 32:6.
- 37:20: da mãe delas[?] (እምእሞን tem o sufixo feminino plural).
- 38:11: e se os matariam (ወለእመ; era ou se).
- 39:6: o dativo ሎቱ volta para a oração relativa: julgamento de morte que foi ordenado para ele.
- 39:18: pois[?] (era embora[?]); como Yosef lhe dissera (ዘከመ).
- 40:7 e 40:8: dominar (መበለ, como 10:6 e 19:28; era governar); em toda a terra (ውስተ; era sobre) em 40:3, 40:6 e 40:8.
- Partículas repostas: -ሰ porém em 37:14, 39:2 e 39:5; o "e" em 36:23 (lista ወሰላመ ፡ ወርትዐ ፡ ወክብረ) e 37:21 (ወአሠንዮ).

## Pontos para Walber

- Numeral composto com ወ: o livro tem "dez e sete" em 3:17 e 5:31 e "doze", "dezessete" e "dezoito" em 30:2, 38, 39:2 e 40:12. Recusei as duas trocas para "dez e sete" e "dez e oito" até ele fixar a forma.
- ክረምት: anos em 40:11-12, invernos em 13:12 e 22:7 (Leslau p.292/PDF344: winter, year).
- 39:18: pois[?] segue a palavra do texto; se Walber preferir embora[?], a frente C deixou o caminho de volta na nota.
- -ኒ depois de pronome: 36:6 (አነኒ).
- Achados sem troca:
  - 36:20: o ዘ de ዘመዋዕለ sem par no português; a nota agora registra;
  - 37:3 "ele" e 38:1 "nós": pronomes sem par no ge’ez e sem colchetes;
  - 37:12: o subjuntivo ይምርሖሙ vertido por gerúndio;
  - 37:21: ወከመ ፡ ኢ depois de negação ficou "e para não";
  - 37:23: ይሠረዉ, ativo plural, traduzido sejam extirpados (leitura impessoal possível);
  - 38:14: ዘ como relativo, com [puseram], ou como genitivo; a nota agora registra as duas;
  - 40:9: ግብድ no impresso (F37, forma recebida mantida).

## Limites

- Não é validação filológica.
- 37:12: ኀ ou ኁ em እኀሁ não ficou legível na resolução da página.
- 37:20: as formas dos mss. 12 e 48 no aparato não foram lidas com segurança; a nota não as cita.
- 39:2: ኅ contra ኀ em ኅፅዉ não foi conferido na imagem; fica pelo lema do aparato.
- 39:9: o CSCO511 chama ዐጠቀቶ de causativo; o Leslau não explica por quê.
- 40:4: a distinção ምክያደ e ምከያደ nas variantes do aparato não ficou separada na imagem.
- O Lexicon de Dillmann não está na pasta; o que se diz dele vem do CSCO511.
