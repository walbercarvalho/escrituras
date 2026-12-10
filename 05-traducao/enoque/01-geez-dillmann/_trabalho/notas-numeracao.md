# 1 Enoque, Dillmann 1851: numeração dos versículos (etapa 3)

Data: 10/12/2026. Nada foi traduzido nesta etapa.

## O que foi feito

- Texto: o TXT de HaCohen (01-fontes/geez-enoque/hacohen-dillmann-1851/henoch-NNN-geez.txt), sem troca de letra nem de sinal.
- Numeração: a da margem de Dillmann 1851 (01-fontes/geez-enoque/Dillmann 1851 - Liber Henoch aethiopice.pdf), lida nas imagens das páginas renderizadas a 4x.
- Resultado: fonte/henoch-001.txt a fonte/henoch-108.txt, um versículo por linha, `N<TAB>texto`. São 1060 versículos em 108 capítulos.
- Conferência por script (scripts/verificar.py, relatório em verificacao.txt): em cada capítulo, juntando os versículos sai o TXT de HaCohen letra por letra e sinal por sinal. Só o espaço em branco é normalizado (quebra de linha vira espaço). Resultado: 108 capítulos sem erro, numeração de 1 a N sem salto.
- Tabela por capítulo (página PDF e impressa, versículos em Dillmann e em Charles): tabela-versiculos.md.

## Como os cortes foram achados

1. scripts/levantar.py mede cada página (linhas, sinais ፡ e ።, tinta na margem) e grava paginas.json.
2. scripts/mapear.py acha o cabeçalho "ክፍል : N ::" de cada capítulo, alinha as palavras impressas às de HaCohen e corta cada versículo no :: da linha que tem número na margem. Grava mapa.json.
3. Cada corte foi conferido em mosaico (scripts/conferir.py): a linha impressa com o número da margem e, embaixo, a palavra que fecha o versículo anterior e as que abrem o seguinte segundo o corte em HaCohen.
4. Onde o alinhamento errou, o início do versículo foi lido na imagem e registrado em correcoes.json (28 versículos), aplicado por mapear.py. Os 28 foram conferidos de novo em mosaico depois da correção.

Cabeçalhos de capítulo que o script não achou e que foram fixados na imagem: cap. 79 (PDF 73, linha 20), cap. 90 (PDF 90, linha 19), cap. 94 (PDF 97, linha 21), cap. 105 (PDF 109, linha 25).

Páginas repetidas no PDF de Dillmann: as páginas PDF 55 a 66, 88, 89, 100 e 101 repetem outras ou têm a mão do digitalizador sobre o texto; usa-se a outra cópia. A página impressa 49 vem do PDF 67. A lista está em scripts/mapear.py (ORDEM e REPETIDAS).

## Margem ilegível [?]

Nenhuma. Os números da margem seguem em sequência em todos os capítulos conferidos.

## Diferenças com Charles 1906

Total igual (1060), com duas diferenças de contagem, ambas conferidas nas duas imagens:

- Cap. 6: Dillmann 8, Charles 7. Dillmann tem ፰ na margem (PDF 9, linha 31) em እሉ እሙንቱ ሀበይቶሙ ...; Charles (PDF 52) mantém esse trecho em 6:7.
- Cap. 28: Dillmann 2, Charles 3. Charles (PDF 106) abre 28:3 em ያስተርኢ; Dillmann (PDF 23, linha 31) não tem ፫ na margem, e o trecho fica em 28:2.

A comparação foi de contagem por capítulo. Dentro de um capítulo com a mesma contagem, o ponto de corte pode ser outro: por exemplo, Charles abre 61:11 em በይእቲ ዕለት, e Dillmann em ወይነሥኡ, depois de በይእቲ ዕለት ::. Não foi feita a concordância versículo a versículo.

## Números da LET

LET (capítulos 1 a 7): das 41 marcas de versículo, 20 caem no início de um versículo de Dillmann; as outras dividem de outro modo (1:2, 1:4, 2:2, 2:3, 5:2, 5:9, 6:3 a 6:8, 7:2 a 7:6), e no capítulo 5 a LET subdivide 6 e 7 em 6አ, 6ብ, 7አ, 7ብ e 7ች, em vez de saltar de 5 para 8 como registrado antes. Tabela em let-numeros.md (scripts/let_numeros.py). A numeração de trabalho é a de Dillmann.

## Observações para a etapa 4 (HaCohen x impresso)

Trocas de letra: 87 trocas de letra aplicadas a fonte/ (scripts/trocas.py): as 85 do registro da etapa 4 decididas pela LET, D32 (ወ inserido antes de በህየ em 52:2) e 40:2 ርኢኢኩ para ርኢኩ (impressão no PDF 28 e aparato). As 10 decididas por HaCohen e a dúvida D75 ficam como HaCohen. verificar.py confere a junção contra HaCohen com essas trocas: 1060 versículos, 0 erros.

Ficam anotados os pontos em que o sinal de HaCohen no fim do versículo não é o :: do impresso:

- HaCohen tem ፡ onde Dillmann imprime :: no fim de 14:1, 26:3, 30:1 e 61:10.
- 103:1, 108:2, 108:7 e 108:8 terminam em ፤ também no impresso; o versículo seguinte começa depois do ፤, numa linha com número na margem e sem ::.

Os outros 1051 versículos terminam em ።.

## Arquivos

- scripts/: render.py, pagina.py, levantar.py, hacohen.py, alinhar.py, mapear.py, conferir.py, linhas_pag.py, mosaico.py, grade.py, ver_corte.py, charles_ocr.py, charles_versos.py, charles_topo.py, cortar.py, verificar.py, tabela.py.
- Dados: paginas.json, mapa.json, correcoes.json, charles-eventos.json, verificacao.txt, tabela-versiculos.md.
- As imagens de conferência (img/) e a camada OCR de Charles (charles-ocr.json) ficam só na pasta local: saem de novo pelos scripts.
