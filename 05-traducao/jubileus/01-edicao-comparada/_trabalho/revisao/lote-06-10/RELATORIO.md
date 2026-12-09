# Revisão de Jubileus, lote 6-10 (F49, frentes A e C)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Segue sem parada, pela F49 e pela F51.

## Como foi feito

1. Roteiro comum: [ROTEIRO-LOTES.md](../ROTEIRO-LOTES.md). Frente A: um leitor Sonnet por capítulo releu cada unidade palavra por palavra contra o ge’ez (L083, L084, L085, F51). Frente C: um leitor Opus reabriu as 42 marcas [?] dos cinco capítulos com a imagem do CSCO510 (texto e aparato), o CSCO511 e o Leslau (F50). Eles só escreveram propostas: `propostas-NN-A.json` e `propostas-NN-C.json`.
2. A sessão principal conferiu cada proposta contra o ge’ez da unidade (`folha.py NN-A` → `folha-NN-A.md`; o mesmo para C), aceitou ou recusou, e registrou em [aceitas.json](aceitas.json), montado por `montar_aceitas.py` e `montar_c.py`. A vem antes de C.
3. `../simular.py` conferiu que cada trecho antigo casava uma única vez, na ordem da aplicação: 137 trocas, nenhum choque. `aplicar_lote.py` aplicou; registro em [aplicadas.json](aplicadas.json).
4. Retificação de transcrição de 6:18 conferida pela sessão principal nos quatro passos da F37 ([retificacoes.json](retificacoes.json), `../retificar.py`).
5. Pendências acertadas por `../sincronizar_pend.py`; livro e leitor gerados de novo; `verificar.py`: 1308 registros, 0 falhas.

## Números

- Unidades relidas: 158 (6:1 a 10:36).
- Propostas: 172 (118 A, 54 C). Aplicadas: 137 trocas, 102 no português e 35 nas notas. Recusadas: 2 (8:12, derramam e a nota que a acompanhava). Sem troca (achado só registrado ou marca mantida): 33.
- Versículos com o texto português mudado: 72 de 158 (capítulo 6: 19; 7: 20; 8: 11; 9: 9; 10: 13).
- Por tipo: palavra caída 72 (quase toda ወ, e, nas listas e entre orações; também ሎቱ, para si, -ሂ e -ኒ, também, -ሰ, porém, e preposições repetidas); [?] fechar 22; [?] reformular 13; nota 10; termo 7; colchetes 6; análise não seguida 4; forma verbal 3.
- Marcas [?]: de 42 para 30 no lote; no livro, de 241 para 220 com o lote 11-15.
- Transcrição: 6:18, recebido አማስኑ, impresso አማሰኑ (CSCO510 p.38/PDF55, linha 8, ampliação; ሰ igual ao de ሰብዓተ na linha 7; lema do aparato አማሰኑ; Leslau māsana p.366/PDF418). O português não muda.

## Correções de sentido mais importantes

- 6:1: e saiu da arca, com o ወ de apódose; construiu um altar neste monte (ውስተ é em).
- 6:7: em vossas almas[?] (era por vossas almas, de Gênesis 9:5).
- 6:11: ele te falou, sem marca.
- 6:17: para a nova aliança[?] (ሐዲስ é o adjetivo novo).
- 6:18: foi sendo celebrada no céu.
- 6:21: dupla, sem marca.
- 7:22: cada um devorava o outro.
- 7:26: os que andais em justiça.
- 7:33, 7:39: linhagens, linhagem (ትዝምድ).
- 8:5: gerou para si um filho.
- 8:11, 8:12: possuiriam, possuirá (ዘይእኅዝ, como 8:24 e 8:29).
- 8:15: inclina-se e ribanceira, sem marca.
- 8:24, 8:29: para si e para seus filhos (era ele e seus filhos, como sujeito).
- 8:30: a terra de Sem, porém; quente e mistura, sem marca.
- 9:1: para ele, para Fud; para ele, para Kanaan (ሎቱ dobrado).
- 9:9: a partir do ocidente (እምዐረብ).
- 10:3: me salvaste e também a meus filhos; dominem, sem marca.
- 10:22: nos disse, a nós (ለነ repetido).
- 10:30: serás extirpado (ሠረወ, como 6:12), sem marca.
- 10:35: e ela não lhe agradou diante dele; E Yafet, porém.

## Recusadas e decisões de critério

- 8:12, derramam: ይክዑ está no plural, mas derramam com o rio por sujeito não concorda e o sujeito (as águas ou impessoal) não está decidido. Fica o singular, com o achado registrado.
- ወ de apódose, depois de oração temporal ou de gerúndio, passa a ter o seu e (6:1, 8:10), como no capítulo 15. Exceção: ወ jussivo depois de ordem, que (6:20, 6:32).

## Pontos para Walber

Registrados no GLOSSARIO.md, seção dos lotes 6-10 e 11-15: ይክዑ em 8:12; ኢይክል em 10:8 (terceira pessoa, o português diz não posso); ይትረፉ no plural em 10:9; o relativo እንተ sem par em 8:12 e 8:14; ቅሩብ ፡ ውስተ em 9:4; አኀዘ como tomar ou possuir nas partes da terra (8:2, 9:9, 9:14 contra 8:11-29).

## Limites

- Não é validação filológica. As dúvidas reservadas pela F28 continuam abertas onde a evidência não fechou.
- 10:26 (ሰሞ): falta procurar a forma no dicionário, o último dos passos da F37; a marca fica.
- 10:20 (ይመርዩ): o Leslau não tem raiz mry; a marca de rebocavam fica.
- 6:32: os sentidos das variantes ያትርፉ e ያኀልፉ não foram conferidos no Leslau.
- As notas de 7:26, 7:30 e 10:11 falam em [?], mas o português dessas unidades não tem marca; é anterior a esta revisão e fica para a passada final.
