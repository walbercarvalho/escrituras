# Revisão de Jubileus, lote 16-20 (F49, frentes A e C)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Segue sem parada, pela F49 e pela F51.

## Como foi feito

1. Roteiro comum: [ROTEIRO-LOTES.md](../ROTEIRO-LOTES.md), com a triagem automática de [triagem-16-25.md](../triagem-16-25.md). Frente A: um leitor Sonnet por capítulo. Frente C: um leitor Opus para as 16 marcas [?] dos cinco capítulos (F50). Propostas em `propostas-NN-A.json` e `propostas-NN-C.json`.
2. A sessão principal conferiu cada proposta contra o ge’ez (`folha.py`). As decisões estão em [aceitas.json](aceitas.json), montado por `montar_aceitas.py` e `montar_c.py`.
3. `../simular.py`: 76 trocas, nenhum choque. `aplicar_lote.py` aplicou; registro em [aplicadas.json](aplicadas.json).
4. Conferência nova (F52): `../contar_e.py` compara, por versículo, os ወ conjunção do ge’ez com os "e" e "nem" do português. Depois das trocas, os 14 versículos apontados foram vistos um a um: todos eram falso alarme (números compostos, ወ da raiz como ወለት e ወሀበ, e o erro tipográfico ወስተ).
5. Pendências acertadas (`sincronizar_pend.py`); livro e leitor gerados de novo; `verificar.py`: 1308 registros, 0 falhas.

## Números

- Unidades relidas: 112 (16:1 a 20:13).
- Propostas: 79 (A e C). Aplicadas: 76 trocas, 51 no português e 25 nas notas. Recusadas: nenhuma. Sem troca (achado só registrado ou marca mantida): 3.
- Versículos com o texto português mudado: 42 de 112 (capítulo 16: 10; 17: 8; 18: 6; 19: 11; 20: 7).
- Por tipo: palavra caída 41; [?] reformular 15; nota 7; [?] fechar 6; termo 3; forma verbal 2; análise não seguida 1; colchetes 1.
- Marcas [?]: de 16 para 13 no lote.
- Transcrição: nenhuma retificação. 16:28 እስወ, 16:30 ወስተ e 17:1 ደስሐቅ são erros tipográficos do impresso; a letra fica no ge’ez de trabalho e a nota dá a leitura (F37).

## Correções de sentido mais importantes

- 16:20: a Egziabher, que o libertara, e àquele que o alegrava (ወለ, preposição repetida).
- 16:24: igualmente igualado (ዕሩየ ፡ ተዐርዮ), em lugar de em partes iguais, que acrescentava partes.
- 16:28, 16:30, 17:1: pois, em, Yeshaq, sem marca.
- 19:13, 19:14: Yaaqob, porém; e Esaw, porém (-ሰ).
- 19:18: povo protetor[?] (era duradouro, sentido de outra palavra da página do Leslau).
- 19:20: sobre ele, o amado[?] (era com amor, leitura de manuscritos variantes; o texto-base tem o particípio ፍቁር).
- 20:4: a descendência de Kanaan será extirpada (ሠረወ; era arrancada).
- Listas com o "e" em cada membro: 16:5, 16:23, 16:24, 19:12, 19:24, 19:27 e outras (F51).

## Notas corrigidas

- 19:1 e 19:2: a observação de Charles sobre a cronologia estava na nota de 19:1 e é de 19:2.
- 16:28: a nota citava CSCO511 p.100/PDF137; o versículo está em p.101/PDF138.

## Pontos para Walber

- 19:22 ይትኌለቁ, plural, com descendência: o português tem será contada. Mesmo ponto de 8:12 e 10:9.
- 17:1: o lema do aparato prova ይስሐቅ; se Walber quiser, a forma pode entrar como retificação do ge’ez de trabalho, e não só como leitura na nota.

## Limites

- Não é validação filológica.
- O Lexicon de Dillmann não está na pasta.
- 19:19 e 19:20 se apoiam em análise da construção (acusativo de ጽድቅ; sufixo seguido de ለ e nome), comparada com 18:12 e 19:10, sem gramática aberta.
