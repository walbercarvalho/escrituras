# Revisão de Jubileus, lote 1-5 (F49, frentes A e C)

Data: 09/12/2026. Estado: rascunho revisto; sem aprovação de Walber. Parada combinada na F49 depois deste lote.

## Como foi feito

1. Roteiro comum: [ROTEIRO.md](ROTEIRO.md). Cinco leitores independentes, um por capítulo (o prólogo com o 1), releram cada unidade palavra por palavra contra o ge’ez, com L083, L084 e L085, e reabriram cada [?] com a imagem do CSCO510 (texto e aparato), o CSCO511 e o Leslau. Eles só escreveram propostas: `propostas-NN.json` e `propostas-NN.md`, com página e linha de cada evidência.
2. A sessão principal conferiu cada proposta contra o ge’ez da unidade (`folha.py` → `folha-NN.md`), aceitou, ajustou ou recusou, e registrou tudo em [aceitas.json](aceitas.json).
3. Os três achados de transcrição foram conferidos de novo na imagem ampliada pela sessão principal antes de mudar o ge’ez de trabalho (CSCO510 p.19/PDF36 e p.23/PDF40).
4. `aplicar_lote.py` aplicou as trocas aceitas aos dados e às pendências; cada trecho antigo tinha de casar uma única vez. Registro em [aplicadas.json](aplicadas.json). `md01.py` levou as trocas do capítulo 1 ao `jubileus-01.md`, mantido à mão.
5. Livro gerado de novo; `verificar.py`: 1308 registros, 0 falhas (português e nota de cada registro no Markdown e no HTML; nenhum travessão longo).

## Números

- Unidades relidas: 163 (prólogo e 1:1 a 5:32).
- Propostas: 234. Aplicadas: 204 trocas, 135 no português e 69 nas notas. Recusadas: 4. Aceitas com ajuste da sessão principal: 6 (1:4 e sua nota, 3:1 e sua nota, nota de 3:19, 3:35). Sem troca (marca mantida ou achado só registrado): 26.
- Versículos com o texto português mudado: 90 de 163 (capítulo 1: 12; 2: 22; 3: 17; 4: 25; 5: 14).
- Por tipo, nas trocas aplicadas: palavra caída 88 (a maior parte ወ, e, entre orações; também -ሂ e -ኒ, também, -ሰ, porém, ማእከለ, entre, ውስተ, em, preposições repetidas); nota 36; [?] reformular 26; termo 15; forma verbal 14; [?] fechar 10; análise não seguida 10; colchetes 4.
- Marcas [?]: no lote, de 46 em 40 unidades para 43 em 39; no livro, de 244 para 241. Retiradas: 1:11, 1:15, 4:23 (foi retirado), 5:23 (dele). Nova: 3:25. Detalhe em REVISAO-PENDENTE.md, seção da revisão F49.
- Transcrição: três retificações novas no ge’ez de trabalho, nenhuma achada na releitura de 08/12: 3:19 እምኔሁ, que faltava; 3:23 ወተምዕዖ por ወተምዕዎ; 4:14 ወበፍጻሜ por ወበፍጸሜ. Registradas nas retificações de cada capítulo.

## Correções de sentido mais importantes

- 1:8: um deus estrangeiro, singular da base (deuses estrangeiros vinha do manuscrito 38).
- 1:11: se prostraram, plural; para o erro.
- 2:2: todo espírito que serve diante dele (era é enviado).
- 2:6: as águas se retiraram (era se reuniram; a raiz é outra).
- 2:20, 2:21: nele, feminino singular; descansarão, imperfeito.
- 2:25-27: tornar impuro e contaminar, dois verbos, como no resto do livro (o capítulo tinha profanar para os dois).
- 3:1: nos seis dias, forma plural da base, com [?].
- 3:6, 3:25: se levantou, te levantaste, com [?]; o ge’ez tem levantar-se, não o passivo de Gênesis.
- 3:29: o lugar que foi criado, singular.
- 4:22: transgrediram; estes.
- 4:23: partiu (era foi retirado).
- 4:24: foi dado [como] sinal (era colocado, do inglês placed).
- 4:27: Edna, sua mulher, palavra que faltava.
- 5:23: Egziabher o fechou por fora dele (era a fechou, leitura de alguns manuscritos).
- 5:25: faziam subir, imperfeito.

## Recusadas ou ajustadas

- 1:4: aceito repor o ወ, mas como e da lei e do testemunho, sem o idiomatismo tanto... como.
- 1:7: E tu também, recusada; -ኒ é realce do pronome.
- 2:29: estejam fazendo, recusada; ይኩኑ com infinitivo tem valor de dever.
- 3:1: seis dias aceito, mas a marca [?] fica.
- 3:19: Não é morte o que morrereis, recusada; o idiomatismo fica no texto e o literal na nota.
- 3:35: porém, como 3:3 e 5:10, em vez de por sua vez.
- 4:17: troca de segundo as ordenações de cada um de seus meses, recusada.

## Pontos para Walber

Registrados no GLOSSARIO.md, seção do lote 1-5: ኀደገ em 3:7 (deixa); ካልእ próximo ou companheiro; ኰነነ dominar; ነገር e ነገረ; ordenado para duas palavras em 5:19; estacte [?]; profanar em 50; critério para o ወ inicial de frase (aceito em todos os casos neste lote).

## Medida para os lotes seguintes

Neste lote, mais da metade dos versículos tinha ao menos um erro de texto, quase sempre palavra pequena caída. A releitura completa se justifica nos lotes seguintes (resposta à pergunta de Walber sobre o valor da revisão). A triagem por script (`../triagem.py`) sinalizou 106 das 163 unidades aqui, ruído demais para dispensar a leitura inteira; serve só como ordem de leitura.

## Limites

- Não é validação filológica. As dúvidas reservadas pela F28 continuam abertas onde a evidência não fechou.
- Os leitores não reabriram todos os verbetes já citados nas notas; o que não foi aberto está dito em cada `propostas-NN.md`.
- O Lexicon de Dillmann, citado no CSCO511, não está na pasta e não foi consultado.
