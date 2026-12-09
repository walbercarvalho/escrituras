# Revisão de Jubileus, lote 11-15 (F49, frentes A e C)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Segue sem parada, pela F49 e pela F51.

## Como foi feito

1. Roteiro comum: [ROTEIRO-LOTES.md](../ROTEIRO-LOTES.md). Frente A: um leitor Sonnet por capítulo; frente C: um leitor Opus para as 25 marcas [?] dos cinco capítulos (F50). Propostas em `propostas-NN-A.json` e `propostas-NN-C.json`.
2. A sessão principal conferiu cada proposta contra o ge’ez (`folha.py`), e acrescentou as suas próprias em `propostas-11-S.json` e `propostas-13-S.json`, escritas por `montar_s.py`: 11:15 e listas de 13:6, 13:14, 13:23 e 13:26. Decisões em [aceitas.json](aceitas.json); C entrou por `montar_c.py`.
3. `../simular.py`: 94 trocas, nenhum choque. `aplicar_lote.py` aplicou; registro em [aplicadas.json](aplicadas.json).
4. Pendências acertadas; livro e leitor gerados de novo; `verificar.py`: 1308 registros, 0 falhas.

## Números

- Unidades relidas: 142 (11:1 a 15:34).
- Propostas: 121 (82 A, 6 da sessão principal, 33 C). Aplicadas: 94 trocas, 63 no português e 31 nas notas, uma com ajuste da sessão principal (15:32). Recusadas: nenhuma. Sem troca (achado só registrado ou marca mantida): 27.
- Versículos com o texto português mudado: 45 de 142 (capítulo 11: 10; 12: 7; 13: 12; 14: 6; 15: 10).
- Por tipo: palavra caída 40; [?] fechar 17; nota 11; [?] reformular 10; forma verbal 9; termo 3; análise não seguida 3; colchetes 1.
- Marcas [?]: de 25 para 16 no lote.
- Transcrição: nenhuma retificação. Em 15:3 o impresso parece ter እምላከ e o ge’ez de trabalho አምላከ; ficou a forma recebida (F37). Em 13:15, ዘሜጦ não foi conferido com cuidado.

## Correções de sentido mais importantes

- 11:3: nomeou o nome dela (ሰመየ).
- 11:13, 11:21: se conseguiram salvar; se voltaram.
- 11:15: antes que fosse concebido o filho de sua filha (ይፀነስ, passivo; CSCO510 p.70/PDF87, linha 3; Leslau taḍansa p.151/PDF203).
- 11:23, 11:24: viga do arado (era armação[?]) e ponta do arado, sem marca; não temiam mais.
- 12:6: que me ordenaram servir.
- 12:19: nesta noite.
- 13:1, 13:6: carvalho e balan, sem marca; árvore de balan.
- 13:18: porque o filho de seu irmão se separou dele.
- 13:29: para que não estejas dizendo.
- 14:9: cabra, sem marca.
- 15:22: e Egziabher subiu, com o ወ de apódose.
- 15:23: prepúcio, sem marca.
- 15:32: E sobre Esrael, porém, não deu poder a ninguém (-ሰ).
- 15:33: deixarão sobrar (era deixarão [sobra][?]).
- 15:34: para que perdoe; desta [ordenação] eterna, sem marca.

## Notas corrigidas

- 13:13: a nota dizia que o sufixo de ሄዶ podia antecipar Soray; o sufixo é masculino e Soray, feminino.
- 14:17: a nota citava ስፍሕ; o impresso tem ስፋሔ (CSCO510 p.85/PDF102, linha 11, ampliação).

## Pontos para Walber

- Entradas novas no glossário: ድጕር ፡ ዕርፍ, viga do arado, e ከተማ ፡ ዕርፍ, ponta do arado.
- A citação de ኰነነ como dominar foi corrigida no glossário: 1:19-20 e 12:29; 12:20 tem ይሴለጡ e 19:28 tem ይመብሉ, outras raízes.

## Limites

- Não é validação filológica.
- O Lexicon de Dillmann, base do apoio em 14:12, 15:23 e 15:32, não está na pasta.
- 15:23 fechou como prepúcio pelo verbete do Leslau (maksab, foreskin) e por 15:14, contra a nota do apoio, que diz que o termo etíope significa circuncisão. A confiança é média.
