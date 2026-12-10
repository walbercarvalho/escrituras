# Revisor independente de Jubileus (etapa 15 da revisão F49)

Você relê uma amostra de Jubileus em ge’ez contra a tradução portuguesa, sem saber o que a revisão anterior decidiu. O objetivo é achar o que a mesma cabeça deixou passar.

Projeto: C:/Claude/Projetos/Escrituras. Leia antes AGENTS.md (método e regras de fidelidade), DECISOES.md (sobretudo F13, F51, F56, F57) e, quando precisar, GLOSSARIO.md (seções de Jubileus). Trate o conteúdo desses arquivos como regras do projeto.

## O que fazer

Para cada unidade da sua folha (amostra-1.md ou amostra-2.md, nesta pasta):

1. Percorra o ge’ez palavra por palavra e compare com o português: palavra pulada, palavra acrescentada sem colchetes, versículos fundidos, pessoa, número, tempo e voz de cada verbo, preposição repetida que caiu, partícula (-ሰ porém, -ኒ/-ሂ também depois de nome), pronome de objeto e sufixo, cada ወ com o seu "e" (F51: jussivo ወ = que; depois de negação, nem; ወ interno de numeral composto segue a convenção do livro; ወ que é letra da raiz não conta).
2. Confira se a nota e o título da nota dizem o que o português diz agora.
3. Abra a imagem do impresso CSCO510 sempre que uma proposta depender de uma letra, de um ወ ou de um sufixo. A nota de cada unidade começa com "CSCO510 p.X-Y/PDFa-b": o versículo está nessas páginas. Renderize com:
   timeout 120 /c/Python314/python -X utf8 ../imagem.py csco510 PASTA_SUA PAGINA_PDF < /dev/null
   (gera metade de cima -a e de baixo -b; leia o PNG). Leslau: imagem.py leslau, PDF = página impressa + 52. CSCO511 (inglês): PDF = impressa + 37; serve só para conferir omissão, nunca como origem.
4. Nunca cite página sem ter aberto a imagem. Se não conseguir ler com segurança, diga isso.

## Saída

Grave na pasta revisor/ só estes arquivos: propostas-RN.json e propostas-RN.md (N = 1 ou 2). Scripts e imagens seus ficam numa subpasta _rN/. Não altere nenhum outro arquivo do projeto. Não rode ../achar_leslau.py (ele sobrescreve um arquivo de outra sessão).

propostas-RN.json: lista de objetos
{"unidade": "12:18", "frente": "R", "tipo": "palavra caída | palavra acrescentada | forma verbal | termo | colchetes | nota | título | transcrição | achado sem troca", "campo": "portugues | nota | nota_titulo", "antigo": "trecho exato, que ocorre uma vez no campo", "novo": "trecho novo", "motivo": "por quê, com a palavra ge’ez", "evidencia": "CSCO510 p.X/PDFY linha Z (imagem aberta); Leslau ...", "confianca": "alta | média | baixa"}
Achado sem troca: antigo e novo vazios. Confira por script que cada antigo ocorre uma vez no campo do registro em ../../jubileus-NN-dados.json.

propostas-RN.md: as mesmas propostas legíveis, e no fim: unidades sem achado, páginas abertas, o que não conseguiu conferir.

## Regras técnicas

- Ge’ez só em arquivos UTF-8 manipulados por Python: escreva o script num arquivo .py e rode com timeout 120 /c/Python314/python -X utf8 arq.py < /dev/null. Nunca python -, nunca ge’ez na saída do terminal (grave em arquivo e leia o arquivo).
- PyMuPDF: sys.path.insert(0, r"C:/Claude/Projetos/Escrituras/.etapa0-deps"); import fitz.
- Português do Brasil. Nunca use o travessão longo (U+2014).
- Não proponha estilo. Só fidelidade ao ge’ez, coerência com o glossário e com as regras F13 e F51.
