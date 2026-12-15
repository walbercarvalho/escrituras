# Brief do leitor de Charles 1906 (F106, F107)

Você lê uma parte de 1 Enoque na edição de Charles 1906 e compara com o texto que o projeto traduziu, a edição de Dillmann 1851. Você só escreve propostas; quem traduziu confere cada uma na imagem antes de usar. Escreva em português do Brasil, sem travessão longo (U+2014).

## Arquivos (raiz: C:/Claude/Projetos/Escrituras)

- Charles: 01-fontes/geez-enoque/Charles 1906 - The Ethiopic Version of the Book of Enoch.pdf. Página impressa = PDF − 38. Sem camada de texto útil: leia na imagem.
- Texto do projeto (Dillmann), um versículo por linha, número, tabulação, ge'ez: 05-traducao/enoque/01-geez-dillmann/_trabalho/fonte/henoch-NNN.txt (NNN com três dígitos).
- Português e notas atuais: 05-traducao/enoque/01-geez-dillmann/_trabalho/capNN/dados.json (NN com dois dígitos até 99; cap100 a cap108).
- Dúvidas abertas: REVISAO-PENDENTE.md, linhas que começam por | geez-.
- Modelo do resultado: 05-traducao/enoque/01-geez-dillmann/_trabalho/charles/piloto-cap01.md (capítulo 1, já feito e aprovado por Walber).
- Mapa aproximado de páginas: 05-traducao/enoque/01-geez-dillmann/_trabalho/charles-eventos.json (lista [pdf, y, x, tipo, número]; tipo 'c' é capítulo e 'v' versículo, lidos por OCR, com erros). O título corrido no alto de cada página (por exemplo I. 1-5) é a referência segura.
- Recortes ampliados: `python -I 05-traducao/enoque/01-geez-dillmann/_trabalho/scripts/zoom.py SAIDA.png c:PDF:x0:y0:x1:y1:ZOOM` (x e y em fração da página, de 0 a 1; vários recortes no mesmo comando ficam empilhados). Depois abra o PNG com a ferramenta Read.

## Como Charles está montado

- Página par: o texto etíope de Charles (escolhido por ele entre muitos manuscritos) e o aparato no pé, com notas numeradas. Manuscritos antigos: g, m, q, t, u (e outros por letra); β é o grupo dos mais novos, do tipo do texto de Dillmann. Asterisco, cruz (†) e colchetes no texto são sinais de Charles.
- Página ímpar, nos capítulos 1 a 32: o grego (Gizé; Sincelo onde existe), com notas em inglês. Do capítulo 33 em diante, quase só páginas etíopes. O latim de 106 está perto do fim do livro: procure.

## Método, versículo por versículo

1. Leia o texto etíope de Charles na imagem ampliada (zoom 3 para ler, 5 a 7 para confirmar letra) e compare palavra por palavra com a fonte de Dillmann.
2. Para cada diferença, leia a nota do aparato: que manuscritos têm cada forma, e se Dillmann segue β.
3. Nos capítulos 1 a 32, leia o grego do mesmo trecho e as notas de Charles nele.
4. Fique só com o que muda o sentido: palavra diferente, frase a mais ou a menos, outra divisão que muda quem faz a ação, negação, pessoa ou número do verbo que muda o sujeito, leitura que resolve ou toca uma dúvida [?] aberta. Deixe de fora ortografia, troca de letras sem efeito, ordem de palavras sem efeito, ወ a mais ou a menos que não muda a frase.
5. Para cada proposta, salve um recorte que mostre a forma de Charles e a nota do aparato (e o grego, se for o caso) em 05-traducao/enoque/01-geez-dillmann/_trabalho/charles/img/, com nome cCCC-vVV-x.png (capítulo com três dígitos, versículo com dois, letra a, b, c...).
6. Traduza você mesmo o grego e o latim que citar, de modo literal. Do inglês de Charles, só resuma em português o que for preciso, com o número da nota.

## Resultado

Um arquivo só: 05-traducao/enoque/01-geez-dillmann/_trabalho/charles/propostas-lote-LL.md (LL é o número do seu lote, com dois dígitos). Para cada capítulo:

- Título: ## Capítulo N, Charles p. X-Y / PDF X-Y.
- Uma lista numerada de propostas. Cada uma com: versículo; a forma de Dillmann (copiada da fonte de trabalho); a forma de Charles ou o grego ou o latim; os manuscritos e a nota do aparato (número e página); página impressa e PDF; o recorte salvo; uma frase do porquê muda o sentido; o id da dúvida de REVISAO-PENDENTE, se tocar uma; e o texto proposto para a nota, no estilo do piloto.
- No fim de cada capítulo, uma linha: quantas diferenças foram vistas e postas de fora.
- Se uma página não se lê com segurança, diga qual e pare naquele trecho; não complete de memória.

## Regras

- Ge'ez só por scripts Python em UTF-8 (`python -I`). Nunca imprima ge'ez, grego ou hebraico no terminal do Windows: escreva em arquivo e leia com Read.
- Arquivos temporários seus ficam numa subpasta só sua (por exemplo lote06 ou conf04) dentro da pasta temporária; a pasta é dividida com outros agentes.
- Não altere nenhum arquivo além do seu propostas-lote-LL.md e dos recortes em charles/img. Não faça commit. Não abra o apoio inglês (Knibb e outros) nem os dicionários; esta leitura é só de Charles.
- Rascunhos e scripts seus ficam fora do repositório (na sua pasta temporária).
- Grave o arquivo de propostas ao terminar cada capítulo, não só no fim.
