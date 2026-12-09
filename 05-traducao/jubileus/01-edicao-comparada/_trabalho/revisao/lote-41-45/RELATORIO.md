# Revisão de Jubileus, lote 41-45 (F49, frentes A e C)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Segue sem parada, pela F49 e pela F51.

## Como foi feito

1. Roteiro comum: [ROTEIRO-LOTES.md](../ROTEIRO-LOTES.md), com a triagem de [triagem-41-45.md](../triagem-41-45.md) (39 unidades com sinal). Frente A: um leitor Sonnet por capítulo. Frente C: um leitor Opus para as 14 marcas [?] dos cinco capítulos, em 12 unidades (F50).
2. A sessão principal conferiu cada proposta contra o ge’ez e decidiu em [aceitas.json](aceitas.json).
   - Recusa: 43:1 #0. ወደየ é o verbo pôr (wadaya), com o ወ da raiz, como ወደየ ፡ ሎሙ em 42:7; não havia "e" caído.
   - Ajuste: 43:16, "e enquanto os olhos do meu irmão Benyam também estão vendo". O leitor propôs "e os olhos ... também, enquanto estão vendo", que muda a construção circunstancial de እንዘ.
3. Retificação de transcrição (F37): ዝየስ para ዝየሰ em 41:14 e 41:15, em [retificacao-41.json](retificacao-41.json), com `../retificar.py`. Os quatro passos:
   - imagem ampliada a 14x (CSCO510 p.218/PDF235, linhas 3 e 6): a última letra é ሰ, como a de ሰብአ na linha 5, e não ስ, como a de ተስእልኩ;
   - lema do aparato de 41:15: "-ሰ] om. 38";
   - dicionário: ዝየ, here (Leslau zəya p.646/PDF698, col. b); ዝየስ não é forma do dicionário;
   - página e linha anotadas.
   O leitor A tinha chegado à mesma leitura, com confiança média; a sessão reabriu a imagem e o aparato. A análise de 41 passou a ter ዝየሰ (L091).
4. `../simular.py`: 62 trocas, nenhum choque entre A e C (41:15 e 44:33 tinham propostas das duas frentes, em campos diferentes). `aplicar_lote.py` aplicou; registro em [aplicadas.json](aplicadas.json).
5. `../contar_e.py` apontou 17 versículos depois das trocas; todos falso alarme. Os motivos:
   - numerais: ወኀምስቱ, ወአርባዕቱ, ወሰዱሱ, ወክልኤተ, ወሰብዓተ;
   - ወ da raiz: ወርቅ, ወሬዛ, ወሪደ, ወልዶ, ወይነ, ወርኅ;
   - o ወ jussivo de 41:26, agora "que".
   Nenhum "e" caído ficou.
6. Títulos de nota e notas com a palavra trocada (L092), corrigidos pela sessão em `propostas-41-S.json`, `propostas-42-S.json` e `propostas-43-S.json`, com `aplicar_s.py`:
   - 42:17: "Sem escolha difícil" passou a "Por causa da fome";
   - 43:19: "Como pai; governar" passou a "Como pai do Faron; dominar";
   - notas de 41:14 e 41:15: registram a retificação.
   Os títulos de 43:2, 44:19 e 44:27 vieram da frente C. A sessão também pôs entre colchetes o objeto de 42:7 (não [o] souberam), como 41:2, 41:23 e 41:24.
7. Pendências sincronizadas: 43:2, 44:19 e 44:27 saíram.
8. Glossário e REVISAO-PENDENTE acertados por `../gloss_41_45.py` e `../rp_41_45.py`.
9. Livro e leitor gerados de novo; `verificar.py`: 1308 registros, 0 falhas.

## Números

- Unidades relidas: 127 (41:1 a 45:16).
- Propostas: 95 (70 A, 20 C, 5 da sessão principal).
  - Aplicadas: 67 trocas, 43 no português, 19 nas notas e 5 em títulos de nota, mais 2 retificações de transcrição.
  - Recusadas: 1.
  - Sem troca (achado só registrado ou marca mantida): 27.
- Versículos com o texto português mudado: 36 de 127 (capítulo 41: 9; 42: 7; 43: 11; 44: 4; 45: 5).
- Trocas por tipo: palavra caída 31; nota 12; [?] fechar 9; [?] reformular 6; colchetes 4; termo 3; forma verbal 2.
- Marcas [?]: de 14 para 11 no lote; no livro, de 196 para 193.

## Correções de sentido mais importantes

- 41:5: não era sua (ኢኮነ, perfeito; era não seria).
- 41:7: não deixou que Selom, seu filho, casasse (ከመ e o subjuntivo ያውስብ).
- 41:14 e 41:15: Não há aqui, porém, fornicadora (ዝየሰ, retificação F37).
- 41:26: ordena aos filhos de Esrael que não haja impureza (ወ jussivo).
- 42:10: E Yosef também não existe, e Semon também não existe (-ኒ, -ሂ).
- 42:17 e 45:14: por causa da fome (እምቅድመ); duas partes sobre a terra (በዲበ).
- 43:2: disputa com eles, sem marca (era contende com eles[?]); ተጋአዘ como 24:19.
- 43:19: como pai do Faron (አቡሁ ፡ ለፈርዖን, genitivo); domine e domina em 43:19 e 43:23 (መበለ).
- 44:3: se ficaria e se desceria (ወለእመ; era ou se).
- 44:19 e 44:27: criada, sem marca (era serva[?]); ለአኪታ tem o ለ da raiz (Leslau p.303/PDF355), como 28:3.
- 45:16: para que os guardasse e para que os renovasse (ከመ repetido).
- Partículas repostas: -ሰ porém em 41:14-15, 42:4, 42:5, 43:4, 43:6, 43:10 (duas), 43:15, 45:3, 45:6 e 45:10; -ኒ e -ሂ também em 42:10, 43:5, 43:11 e 44:33; o "e" de apódose em 42:15 e 44:3.

## Pontos para Walber

- ወይእዜኒ fica "E agora", sem "também", em 45:3 e no livro todo; o leitor contou 13 ocorrências assim.
- -ሂ e -ኒ depois de pronome: 43:5 (ንሕነሂ, ወንሕነሂ) e 44:10 (ወይእቲኒ), sem troca, como 36:6.
- -ኬ enfático: 44:5 (አነኬ) sem par; o livro dá então em 42:10 e mas em 48:10.
- እመቦ ፡ ከመ: talvez em 42:11, se acaso em 14:22 e 44:3.
- እምቅድመ ፡ ገጸ ፡ ዐባር: diante da face da fome em 40:4, por causa da fome em 45:8.
- Numeral composto com ወ: 41:1, 42:1, 44 e 45 seguem a convenção atual (quarenta e cinco, doze, dezessete), sem troca.
- Achados sem troca:
  - 41:26: ኀደገ traduzido por afastará (a ira e o flagelo), fora dos três sentidos do glossário;
  - 43:9: com que nos defenderemos, com sem par no ge’ez e sem colchetes;
  - 43:11 e 43:13: ለነ depois de አቡነ sem par no português;
  - 45:2 (ያዕቆብሃ), 41:7 (ሴሎምሃ) e outros: o -ሃ do nome próprio sem par; não conferido no Leslau;
  - 44:1: a nota remete a 44:6 para Kebron, que só diz "nesta terra".
- Fora do lote: 37:2 ainda tem contenderam para ተጋአዘ, contra o glossário (disputar).

## Limites

- Não é validação filológica.
- O Leslau não foi reaberto pelos leitores A nos verbetes já citados nas notas; as páginas vêm das consultas antigas, salvo as citadas aqui e nas propostas.
- 41:2, 41:13, 41:17, 41:28: ሖ ou ሐ não se separam na resolução da página.
- 42:25: ኀ ou ኅ em ኅሊና não ficou legível.
- 44:20-27: o leitor A não abriu a metade de baixo de PDF249; o aparato de 44:27 foi lido pelo leitor C.
- 43:19: a leitura do genitivo é argumento de construção; o CSCO511 (p.287/PDF324) traduz a father to the pharaoh.
- O Lexicon de Dillmann não está na pasta; o que se diz dele vem do CSCO511.
