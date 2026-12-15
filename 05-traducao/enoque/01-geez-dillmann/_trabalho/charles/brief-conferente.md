# Brief do conferente de Charles 1906 (F106, F107)

Um leitor leu Charles 1906 e escreveu propostas de nota para um lote de capítulos de 1 Enoque. Você confere cada proposta na imagem, independentemente do leitor, e escreve as notas finais. Escreva em português do Brasil, sem travessão longo (U+2014).

## Leia antes

- O brief do leitor: 05-traducao/enoque/01-geez-dillmann/_trabalho/charles/brief.md (arquivos, estrutura de Charles, zoom.py, regras). Tudo o que está lá vale para você.
- O modelo aprovado por Walber: _trabalho/charles/piloto-cap01.md e a nota já aplicada no capítulo 1 (_trabalho/charles/notas-verificadas.json, chave "1").
- As propostas do seu lote: _trabalho/charles/propostas-lote-LL.md.

## O que conferir em cada proposta

1. A forma de Dillmann: igual à fonte de trabalho (confira por script; não imprima ge'ez no terminal).
2. A forma de Charles: abra a página na imagem, amplie a 5x a 7x e confira letra por letra. O leitor digitou de olho e pode ter errado.
3. A nota do aparato: número, manuscritos e forma, na imagem.
4. O grego ou o latim citado e a tradução portuguesa dele: confira na imagem e veja se a tradução é literal e correta.
5. Se a diferença muda mesmo o sentido (critério do brief do leitor). Se não muda, recuse.
6. Se a proposta diz que toca uma dúvida de REVISAO-PENDENTE, confira o id.
7. Que a frase proposta não afirma mais do que Charles diz (emenda ou conjectura de Charles sem manuscrito tem de ser dita como tal).

## Resultado

Dois arquivos em _trabalho/charles/:

- verificacao-lote-LL.md: para cada proposta, aceita, corrigida (com o que mudou) ou recusada (com o motivo), e o recorte que você abriu.
- notas-lote-LL.json: um objeto com uma chave por capítulo (o número, como texto), cada uma com "titulo", "texto" e "versos" (lista dos versículos tratados, como texto). Título: "Charles 1906" e, nos capítulos 1 a 32, "Charles 1906 e o grego de Gizé" (ou "e o grego de Sincelo" onde for o caso). Texto: começa com "Charles, The Ethiopic Version of the Book of Enoch, 1906, p. X-Y / PDF X-Y, imagens ampliadas." e segue com os pontos aceitos, um por frase ou grupo de frases, cada um aberto pelo versículo e pela forma de Dillmann, como no capítulo 1. Capítulo sem nenhum ponto aceito: não entra no JSON. JSON válido, UTF-8.

## Regras

- Arquivos temporários seus ficam numa subpasta só sua (por exemplo lote06 ou conf04) dentro da pasta temporária; a pasta é dividida com outros agentes.
- Não altere nenhum outro arquivo; não faça commit. Recortes novos seus vão para _trabalho/charles/img/ com o sufixo -conf.
- Página que não se lê com segurança: diga isso e recuse o ponto; não complete de memória.
