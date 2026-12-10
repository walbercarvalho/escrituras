# Frente D da revisão de Jubileus: nomes e Tosaka, 10/12/2026

Escopo pela F49: levar a Walber as propostas de nomes e o critério para nomes que o texto explica, como Tosaka. Três perguntas, uma por vez, com recomendação; as três respostas seguiram a recomendação.

## Decisões

- F56, Tosaka: fica na forma do texto, com o sentido entre parênteses na primeira ocorrência do livro, Tosaka (acréscimo), em 32:27. Base: Leslau, wassaka, tawsāk 'addition', p.619/PDF671, imagem aberta; a forma ቶሳከ não está impressa no verbete. Os poços de 24:19-20, o Poço do Juramento e Filho da Minha Dor (32:33) continuam traduzidos, porque no ge’ez são palavras comuns; os nomes de pessoa explicados pelo texto (Set, Yared, Sala, Falek, Ragew, Seruk, Tara, Abram e Abreham, Sara, Nabewot, Benyam) ficam transliterados, com nota.
- F57, nomes tradicionais no estudo: a F13 só tinha sido aplicada em 35 nomes, quase todos dos capítulos 1 a 5 (e Saytan em 10:11). O nome tradicional entrou entre parênteses na primeira ocorrência do livro de mais 272 formas, como Kanaan (Canaã) em 7:10. Ficaram de fora títulos e termos (Egziabher, Amlak, Egzio, Saday, Fasika, Paska) e as formas iguais ao nome português (Efrata, Elim). Grafias diferentes do mesmo nome recebem cada uma os seus parênteses (Sora, Soray, Saray, todas Sarai). Em 11:8 a glosa fica antes da marca: Kaladawiyan (caldeus)[?], porque a dúvida é a construção.
- F58: a regra única (F37) e as formas atuais dos nomes de Jubileus ficam aprovadas para o livro.

## Execução

- aplicar_f13.py: lê a tabela de nomes do leitor com a classe Nomes do gerador (regras de capítulo e exceções) e grava cada inserção em f13-aplicados.tsv (272 linhas).
- aplicar_f56.py: 32:27, texto e nota; registro de termos do capítulo 32 sem o pendente.
- O leitor tira as glosas do estudo (tira_glosa) e não mudou: parênteses antigos lidos 317; nenhum nome duplicado na leitura fluida.
- gerar-html-jubileus.py e leitura-fluida/gerar.py rodados; verificar.py: 1308 registros, 0 falhas; marcas [?]: 185.

## Falta no livro

Revisor independente (amostra) e balanço.
