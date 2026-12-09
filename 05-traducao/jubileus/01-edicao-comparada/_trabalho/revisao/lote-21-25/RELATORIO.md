# Revisão de Jubileus, lote 21-25 (F49, frentes A e C)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Segue sem parada, pela F49 e pela F51.

## Como foi feito

1. Roteiro comum: [ROTEIRO-LOTES.md](../ROTEIRO-LOTES.md), com a triagem de [triagem-16-25.md](../triagem-16-25.md). Frente A: um leitor Sonnet por capítulo. Frente C: um leitor Opus para as 30 marcas [?] dos cinco capítulos (F50).
2. A sessão principal conferiu cada proposta contra o ge’ez (`folha.py`) e acrescentou uma sua, `propostas-24-S.json`: o título da nota de 24:29 ainda dizia arrancará. Decisões em [aceitas.json](aceitas.json), com as recusas e o motivo.
3. `../simular.py`: 74 trocas, nenhum choque. `aplicar_lote.py` aplicou; registro em [aplicadas.json](aplicadas.json). O título da nota de 22:22 foi acertado por `../rp_16_25.py`.
4. Retificação de transcrição (F37) em 24:33, por `../retificar.py` com [retificacoes.json](retificacoes.json).
5. `../contar_e.py`: os 6 versículos apontados depois das trocas eram falso alarme (números, ወ da raiz, ወስተ). Em 22 o leitor A achou só um "e" caído; a contagem confirmou que não havia outro.
6. Pendências acertadas, com a nova marca de 22:22 acrescentada por `sincronizar_pend.py`; livro e leitor gerados de novo; `verificar.py`: 1308 registros, 0 falhas.

## Números

- Unidades relidas: 144 (21:1 a 25:23).
- Propostas: 104 (63 A, 1 da sessão principal, 40 C). Aplicadas: 74 trocas, 50 no português, 23 nas notas e 1 no título de nota. Recusadas: 2. Sem troca (achado só registrado ou marca mantida): 28.
- Versículos com o texto português mudado: 39 de 144 (capítulo 21: 10; 22: 3; 23: 13; 24: 12; 25: 1).
- Por tipo: palavra caída 28; [?] fechar 18; [?] reformular 7; termo 6; forma verbal 6; análise não seguida 3; nota 3; colchetes 3.
- Marcas [?]: de 30 para 22 no lote (9 fecharam, 1 nova em 22:22).
- Transcrição: 24:33, recebido ወተቈርዐ, impresso ወተቈርፀ (CSCO510 p.138/PDF155, linha 5, ampliação feita pela sessão principal; lema do aparato com a mesma letra; Leslau qaraṣa p.444/PDF496). A nota antiga dizia que o impresso tinha ዐ; a imagem mostra o traço interno de ፀ.

## Correções de sentido mais importantes

- 21:10: e não se diga mais, sem marca.
- 21:19: faz a terra pecar, sem marca.
- 21:22: na mão da tua transgressão (እደ, singular).
- 22:22: como os filhos de Sadom se levantaram[?] da terra, assim se levantarão (era foram tirados ... serão tirados; o impresso tem ተንሥኡ, levantar-se, e não o passivo de tomar).
- 22:29: não o abandones; 23:11: o conhecimento os abandonará (ኀደገ com pessoa).
- 23:11: envelhecerão depressa (ይረስኡ, plural).
- 23:13: ferida sobre ferida (era ódio sobre ódio[?]; ጽልዓን tem ʿayin, raiz ṣlʿ, wound).
- 23:20: para os fazerem voltar (ይሚጥዎሙ, plural).
- 23:27: dia após dias, como a nota já dizia.
- 24:13: e a tudo o que [é] dele (era ou a qualquer coisa sua; ወ é e).
- 24:23: o altar anterior, que Abreham construíra (era o primeiro[?]).
- 24:31, 24:33: extirpar (ሠረወ; era arrancar).
- 24:33: gravado, sem marca, pela retificação.
- 25:10: confia que farei (ተአመኒ, imperativo feminino sem objeto; o em mim não tinha palavra no ge’ez).

## Recusas

- 21:22 #10: ወለከይደ ፡ አሰሮሙ continua nem pises nas pegadas deles. O literal, [no] pisar, já está na nota, e [no] marcaria como acréscimo um ለ que está no texto.
- 23:32 #16: E tu, Muse, continua sem também. O -ኒ depois de pronome é ponto pendente para Walber; o livro varia.

## Pontos para Walber

- -ኒ depois de pronome (23:32; também 24:3).
- ሊቃናት (23:19) e አዕሩግ (23:16) saem ambos anciãos.
- 25:4-10: os verbos negados de primeira pessoa têm ይ-, como 10:8.
- 24:14: e houve para ele muitos bens (ኮነ ሎቱ, como 6:24 e 41:25), aceito por coerência; teve é a alternativa corrente.
- 24:4: Dei-te (era Dei-ta, com um a que o ge’ez não tem).
- Achados sem troca: 21:4 (ለ de ወለእለ), 21:20 (ትትዐቀብ), 22:13 (-ሃ de ወአዳምሃ), 22:21 (ይደምሰስ, talvez ይደመሰስ no impresso, F37 não concluída), 23:15, 23:16 (ወየማነ, talvez ን), 23:22, 23:25, 24:16 e 24:18 (-ዎ singular), 25:19.

## Limites

- Não é validação filológica.
- Em 22:22 a forma ተንሥኡ segue a transcrição; o leitor não separou com certeza ን de ነ pela forma da letra. A marca fica.
- 22:13: a imagem do aparato não separa ፉ de ፋ. 23:21: a grafia do ms. 44 não ficou legível.
- O Lexicon de Dillmann não está na pasta.
