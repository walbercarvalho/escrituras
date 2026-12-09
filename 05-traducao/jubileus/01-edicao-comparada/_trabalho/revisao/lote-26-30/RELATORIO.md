# Revisão de Jubileus, lote 26-30 (F49, frentes A e C)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Segue sem parada, pela F49 e pela F51.

## Como foi feito

1. Roteiro comum: [ROTEIRO-LOTES.md](../ROTEIRO-LOTES.md), com a triagem de [triagem-26-35.md](../triagem-26-35.md). Frente A: um leitor Sonnet por capítulo. Frente C: um leitor Opus para as 18 marcas [?] dos cinco capítulos (F50).
2. A sessão principal conferiu cada proposta contra o ge’ez e decidiu em [aceitas.json](aceitas.json), com três ajustes:
   - 27:6, ባሕቱ: e se ele me enviar, só então irei;
   - 27:26, ወቀዲሙሰ ፡ ባሕቱ: e antes, porém, contudo, o nome da região [era] Luza;
   - 27:11: te abençoe, [te] faça crescer, porque ያልህቀ não tem sufixo de objeto.
   ባሕቱ foi conferido no Leslau, bāḥəttu, p.92/PDF144 em imagem: only, but, however.
3. `../simular.py`: 82 trocas, nenhum choque. `aplicar_lote.py` aplicou; registro em [aplicadas.json](aplicadas.json).
4. `../contar_e.py` apontou 25 versículos depois das trocas. Ao abri-los, 24 eram falso alarme (ወ da raiz, números, ወባሕቱ, ወእደ "por onde"). Em 30:22, ወእመሰ continuava "Mas se". A sessão principal pôs "E se, porém" e registrou a análise na nota, por [propostas-30-S.json](propostas-30-S.json) e `aplicar_s.py`.
5. Pendências sincronizadas.
6. Glossário e REVISAO-PENDENTE acertados por `../gloss_26_35.py` e `../rp_26_35.py`, inclusive os títulos das notas de 26:8, 27:6 e 30:13.
7. Livro e leitor gerados de novo; `verificar.py`: 1308 registros, 0 falhas.

## Números

- Unidades relidas: 138 (26:1 a 30:26).
- Propostas: 97 (66 A, 29 C, 2 da sessão principal).
  - Aplicadas: 84 trocas, 58 no português e 26 nas notas.
  - Recusadas: nenhuma.
  - Sem troca (achado só registrado ou marca mantida): 13.
- Versículos com o texto português mudado: 46 de 138 (capítulo 26: 10; 27: 10; 28: 7; 29: 10; 30: 9).
- Trocas por tipo: palavra caída 38; [?] fechar 17; nota 10; termo 7; [?] reformular 7; colchetes 3; análise não seguida 2.
- Marcas [?]: de 18 para 10 no lote.

## Correções de sentido mais importantes

- 26:8: como quem faz o mal (era escarnece[?]). O impresso tem አ breve, grafia de ʾastaʾakaya (CSCO510 p.144/PDF161; Leslau p.17/PDF69).
- 26:16 e 30:14: e se (era ou se); ወእመ é e se.
- 26:22: a fragrância, sem marca (lema do aparato መዐዛ; Leslau p.328/PDF380).
- 26:34: extirpará (ሠረወ; era arrancará); inteiramente, sem marca.
- 27:6, 27:15, 27:24, 29:18: abandonar (ኀደገ com pessoa; era deixar). 27:6 e 28:16: primeira pessoa, sem marca (k assimilado; Dillmann §54 e §102).
- 27:21: de pé nela (era sobre ela).
- 28:3: [por] criada e que ela [era] Rahel, sem marca.
- 29:6: contou (era contou[-o]; o sufixo está no ge’ez).
- 29:7 e 29:13: neste dia (era naquele, nesse).
- 30:13: desprezível [demais] para[?] Esrael. O texto-base tem a comparação com እም; o "para" sozinho traduzia a variante ለ.
- Partículas repostas: -ሰ porém em 26:3, 26:25, 29:9, 29:13, 29:14, 30:2 e 30:22; -ኒ também em 27:27; o "e" das listas de nomes e de bens em 27:23, 29:10, 30:15, 30:16, 30:18, 30:23 e 30:24.

## Pontos para Walber

- -ኒ depois de pronome: 30:11; e 27:6, ወእመኒ sem par no português.
- ይኩን jussivo traduzido por será em 26:28 e 26:33.
- ባሕቱ: só em 27:6, contudo em 27:26; o livro não tinha forma fixa (mas, porém, contudo).
- 29:14: -ስ de በዝኢዮቤልውስ vertido por porém; o contraste é fraco.
- Achados sem troca: 26:22 (ወዐዛ no texto, መዐዛ no lema; F37, forma recebida mantida); 29:6 (ከመ vertido pelo infinitivo); 30:5 (-ዎሙ); 30:25 (segundo እምእለ).

## Limites

- Não é validação filológica.
- 29:14: a imagem do aparato não separa አ de ኣ; a forma ኣመ vem do CSCO511.
- 27:11: a terceira letra de ያልህቀ, ሀ ou ህ, continua sem leitura segura; o sentido não muda.
- 26:15: a variante do ms. 9 não ficou legível.
- 30:8: a página Leslau PDF692 citada na nota não está em jubileus-30-consultas.md.
- O Lexicon de Dillmann não está na pasta; o que se diz dele vem do CSCO511.
