# Revisão de Jubileus, lote 46-50 (F49, frente A no capítulo 46, frente C nos capítulos 46 a 50)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Último lote das frentes A e C da F49.

## Escopo

Pela F49, a frente A (releitura palavra por palavra) cobre os capítulos 1 a 46; aqui ela foi só no capítulo 46. A frente C (reabrir as marcas [?]) cobre o livro inteiro; aqui, os capítulos 46 a 50. Os capítulos 47 a 50 não tiveram frente A. Ver "Pontos para Walber".

## Como foi feito

1. Roteiro comum: [ROTEIRO-LOTES.md](../ROTEIRO-LOTES.md), com a triagem de [triagem-46-50.md](../triagem-46-50.md) (capítulo 46: 3 unidades com sinal). Frente A: um leitor Sonnet no capítulo 46. Frente C: um leitor Opus para as 27 marcas dos capítulos 46, 48, 49 e 50 (47 não tem marca). Esse leitor travou sem gravar nada e foi substituído por dois leitores Opus, um para 46 e 48 e outro para 49 e 50, com gravação por capítulo.
2. A sessão principal conferiu cada proposta contra o ge’ez e decidiu em [aceitas.json](aceitas.json). Nenhuma recusa. Páginas abertas pela sessão para a conferência: CSCO510 p.237-239/PDF254-256; Leslau p.337/PDF389 (maḥaṣa I, məḥṣat, para 49:15).
3. Achado da sessão: 46:13, ወእመ ፡ አኮሰ, o -ሰ de አኮሰ sem par; passou a "e, se não, porém," como ወእመሰ em 30:22 (CSCO510 p.239/PDF256, linha 8). O leitor A não o apontou. Em [propostas-46-S.json](propostas-46-S.json), aplicado com `aplicar_s.py`.
4. `../simular.py`: 42 trocas, nenhum choque entre A e C. `aplicar_lote.py` aplicou; registro em [aplicadas.json](aplicadas.json).
5. `../contar_e.py 46` apontou 46:3, 46:8 e 46:9; os três são falso alarme, todos de numeral: o ወ de ወሰብዐተ (dezessete), de ወስድስቱ (quadragésimo sexto) e de ወሰብዐቱ (quadragésimo sétimo). 46:3 tinha o "e" caído do ወ que abre o numeral, que o leitor A achou.
6. Títulos de nota (L092): 46:6 (de dia passou a no dia), 48:10 (Os males passou a O mal) e 49:23 (atravessastes passou a atravessaram) vieram da frente C. Nenhum outro título repete palavra trocada.
7. Análises (L091): as de 46, 48, 49 e 50 ganharam um adendo com as leituras que valem agora (`adendo_analise.py`); o texto anterior fica como histórico.
8. Pendências sincronizadas: 46:14, 48:9, 48:10, 49:15, 49:21 e 50:11 saíram.
9. Glossário e REVISAO-PENDENTE acertados por `../gloss_46_50.py` e `../rp_46_50.py`.
10. Livro e leitor gerados de novo; `verificar.py`: 1308 registros, 0 falhas.

## Números

- Unidades relidas na frente A: 16 (46:1 a 46:16). Marcas reabertas na frente C: 27, em 22 unidades.
- Propostas: 50 (8 A, 41 C, 1 da sessão principal).
  - Aplicadas: 43 trocas, 13 no português, 27 nas notas e 3 em títulos de nota.
  - Recusadas: nenhuma.
  - Sem troca (achado só registrado ou marca mantida): 7.
- Versículos com o texto português mudado: 12 de 83 (capítulo 46: 5; 47: 0; 48: 3; 49: 3; 50: 1).
- Trocas por tipo: [?] reformular 22; [?] fechar 18; palavra caída 2; termo 1.
- Marcas [?]: de 27 para 19 no lote (46: 6 para 5; 48: 9 para 5; 49: 9 para 7; 50: 3 para 2); no livro, de 193 para 185.

## Correções de sentido mais importantes

- 46:3: E dezessete anos (o ወ que abre o numeral).
- 46:5: nos dias em que saíssem (በመዋዕል ፡ አመ, como 28:9 e 49:19; era no tempo em que).
- 46:6: sepultá-lo no dia[?] (era de dia[?]; durante o dia seria outra palavra, maʿālta, Leslau p.603/PDF655).
- 46:13: e, se não, porém, eles também se juntarão (-ሰ).
- 46:14: chefes de trabalhadores, sem marca (Leslau liqa gabbār, taskmaster, p.178/PDF230).
- 48:9: feitiçarias, sem marca (ሥራያት, plural de ሥራይ; Leslau p.536/PDF588).
- 48:10: O mal deixamo-los fazer (era Os males[?]; እከየ, acusativo singular de እከይ, Leslau p.17/PDF69).
- 48:14: cem miríades e ousados, sem marca (Leslau ʾəlf p.19/PDF71; dalaga I p.131/PDF183, como 37:6).
- 49:15: para ferir, sem marca (ምሕፀት em 12 17 44 47 63; Leslau maḥaṣa I p.337/PDF389).
- 49:21: nela, sem marca (ወስቴቱ lido como ውስቴቱ, como ወስተ de 16:30).
- 49:23: até que atravessaram[?] o mar (ተዐድዉ, terceira pessoa do plural; era atravessastes).
- 50:11: que seja aceita, sem marca (tasaṭwa, Leslau p.519/PDF571; ይሰጠው no manuscrito 20).

## Pontos para Walber

- **Capítulos 47 a 50 sem frente A.** A F49 limita a releitura aos capítulos 1 a 46. Só como sinal, `contar_e.py` deu 30 avisos em 47 a 50, e os que abri têm "e" caído de verdade: 48:4 (ወላዕለ três vezes, "sobre toda a sua casa, sobre os seus servos e sobre o seu povo", um "e" só) e 50:5 (lista de quatro ወ, "fornicação, impureza, contaminação, pecado e desvio", um "e" só). Há também falso alarme de numeral (48:15, 49:1). É razão forte para ampliar a frente A aos capítulos 47 a 50 (cerca de 67 versículos); não ampliei sem decisão.
- 48:10: as partículas -ሰ e -ኬ de እከየሰኬ ficam sem par, e ወፈውሰ está como mas a cura, contra o "e ..., porém" fixado. O -ኬ já era ponto pendente (44:5).
- 48:18: o editor dá ተቀንዩ como passivo (they were made to work); o português tem serviram. Sem troca: o capítulo não teve frente A.
- 49:21: o fechamento de nela estende o precedente de 16:30 (ወ impresso lido como ው); a letra do impresso fica.
- Achados do leitor A no 46, sem troca: 46:1 እኅዋሁ tem forma de plural e o português dá o seu irmão; 46:2 እለ, relativo plural, ligado a Yosef; 46:7 e ele voltou, pronome sem colchetes; 46:13 ሕዝበ com verbos plurais e ወእሙንቱኒ, -ኒ depois de pronome (pendente desde 36:6); 46:15 ላዕሌሆሙ vertido só pelo pronome os.
- Fora do lote: 23:31 tem አእላፍ milhares, e 48:14 fixa እልፍ miríade.

## Limites

- Não é validação filológica.
- O leitor A não abriu o Leslau nem o CSCO511 de 46:9 a 46:16; as páginas citadas nas notas vêm das consultas antigas.
- O leitor de 49 e 50 não abriu o CSCO511; o que as notas dizem dele vem das notas antigas e do arquivo de apoio. O de 46 e 48 não abriu o CSCO511 de 46:1, 46:6, 46:10 e 46:14.
- 49:20: a letra do meio da variante do manuscrito 25 não ficou segura na ampliação.
- O Lexicon de Dillmann não está na pasta; o que se diz dele vem do CSCO511.
- Relatos dos leitores: [propostas-46-A.md](propostas-46-A.md), [propostas-C-46-48.md](propostas-C-46-48.md), [propostas-C-49-50.md](propostas-C-49-50.md).
