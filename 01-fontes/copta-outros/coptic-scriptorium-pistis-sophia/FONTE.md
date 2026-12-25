# Pistis Sophia (Códice Askew): texto copta digital

- Arquivos: 28 arquivos TEI XML, 7.293.480 bytes no total (lista com SHA-256 no fim).
- Origem: Coptic SCRIPTORIUM, repositório https://github.com/CopticScriptorium/corpora, pasta pistis-sophia/pistis.sophia_TEI/, commit 6fb51458e7156dd5387c2b2dca207aac1692e4d0 (ponta do ramo master em 24/12/2026). A última alteração da pasta pistis-sophia é o commit abf7dc25fce8dbd0ace3645af5fcaecfad35c7d0, de 25/11/2025, com a mensagem V6.2.0.
- Endereço exato de cada arquivo: https://raw.githubusercontent.com/CopticScriptorium/corpora/6fb51458e7156dd5387c2b2dca207aac1692e4d0/pistis-sophia/pistis.sophia_TEI/ seguido do nome do arquivo.
- Texto: republicado do Projeto Marcion (http://marcion.sourceforge.net/), que usou a edição de J. H. Petermann (Pistis Sophia: opus gnosticum, Berlim, 1851, sobre a cópia de M. G. Schwartze). O cabeçalho do corpus cita como edições coptas "J. H. Petermann (1851), Carl Schmidt & Violet MacDermot (1978)" e declara: as mudanças editoriais do Coptic Scriptorium se limitaram a repor texto que faltava e a mover para o início das palavras os zetas que marcavam a segmentação.
- Anotação (segmentação, classes gramaticais, lemas): Lance Martin, Amir Zeldes, Tamara Siuda, Caroline T. Schroeder. Segmentação conferida por pessoa; classes gramaticais e análise automáticas, segundo o cabeçalho.
- Versão: o cabeçalho de livro 1, parte 1, no formato TT traz 5.0.0, de 06/05/2024; a pasta foi alterada pela última vez no lançamento 6.2.0 do corpus (25/11/2025).
- Manuscrito: Códice Askew, Biblioteca Britânica, Additional MS 5114 (Trismegistos 107926). Língua: copta saídico. Data dada pelo corpus: entre 301 e 500.
- Licença: CC-BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Citar: Lance Martin, Amir Zeldes, Tamara Siuda, Caroline T. Schroeder, Pistis Sophia, Coptic SCRIPTORIUM, sobre o texto do Projeto Marcion.
- Baixado em 24/12/2026 com autorização de Walber (F114).

## O que os arquivos trazem e o que não trazem

- Cobertura: livros 1 a 4 e o pós-escrito. Capítulos (div1) de 1 a 148, a mesma numeração de capítulos da edição Brill; o pós-escrito vem como 148_postscript.
- Contagens medidas por script em 24/12/2026: 119.506 palavras (w) com lema e classe gramatical, 55.792 grupos de palavras (phr), 2.323 frases (s), 676.773 letras coptas.
- Quebras: 715 marcas pb, numeradas de AQ1 a AQ693 (as partes vizinhas repetem a marca da divisa). Pela amostra, AQ é a coluna do códice: AQ2 cai onde a Brill marca a coluna b da página 1 do manuscrito. A marca fica no começo da frase, não no ponto exato da quebra (na amostra, até três palavras de diferença).
- Não há quebra de linha. A referência de trabalho é capítulo e frase; a página e a linha de Schmidt se leem na imagem da Brill.
- Cada frase traz no atributo style uma tradução inglesa antiga (Mead 1896; Horner 1924). Ela não é fonte da tradução portuguesa (F15).
- Não marca lacunas, letras restauradas nem as notas de Schmidt. Elas se leem na imagem: 01-fontes/copta-outros/Pistis Sophia.pdf.

## Conferência de amostra contra a imagem da Brill (24/12/2026)

Imagem: Pistis Sophia.pdf (Schmidt e MacDermot, Brill, 1978), páginas renderizadas a 170 dpi. A página copta fica uma página do PDF antes da inglesa correspondente. O número de Schmidt vem no alto da página copta; o número no pé é o da Brill.

Amostra 1: capítulo 1, frases 1 a 14 do corpus, contra a página 1 de Schmidt, linhas 1 a 16 (página 2 da Brill, PDF 22).
- Todas as palavras presentes e na mesma ordem.
- 1 diferença de letra: linha 4 de Schmidt, a Brill imprime ⲙ̅ⲡϣⲣ̅ⲡ̅-ⲧⲱϣ; o corpus traz ⲛ̅ⲛ̅ϣⲣ̅ⲡ̅ⲧⲱϣ.
- 5 traços supralineares ausentes no corpus (por exemplo ϣⲁⲛⲧⲟⲡⲟⲥ por ϣⲁ ⲛ̅ⲧⲟⲡⲟⲥ, ⲙⲡⲕⲁⲧⲁⲡⲉⲧⲁⲥⲙⲁ por ⲙ̅ⲡⲕⲁⲧⲁⲡⲉⲧⲁⲥⲙⲁ) e 1 divisão de palavra diferente (ⲉⲧϩⲁⲧⲉ ϩⲏ por ⲉⲧϩⲁⲧⲉϩⲏ).

Amostra 2: capítulo 136, frases 1 a 9 do corpus, contra a página 353 de Schmidt, linhas 1 a 25 (página 706 da Brill, PDF 726).
- Todas as palavras presentes e na mesma ordem, com três diferenças:
  - linha 1: a Brill imprime ⲛ̅ⲧⲉⲣⲟⲩⲥ⳨ⲟⲩ, com o sinal da cruz (⳨) dentro do verbo; o corpus traz ⲛ̅ⲧⲉⲣⲟⲩⲥⲟⲩ̅, sem o sinal;
  - linha 2: a Brill imprime ⲛⲉⲧⲙⲟⲟⲩⲧ; o corpus traz ⲛⲉⲧⲙⲟⲟⲧ;
  - linha 22: a Brill imprime ⲓ̈ⲁⲱ três vezes, com nota de que um foi escrito acima da linha; o corpus traz dois e um asterisco.
- Além disso, diferenças de traço supralinear e de pontuação, e ⲱⲓ̈ⲁ e ⲯⲓⲛⲱⲑⲉⲣ unidos num grupo só.

Conclusão da amostra: o texto serve como base de trabalho, mas tem de uma a três falhas ou diferenças de letra por página de Schmidt nas duas páginas vistas. Não foi verificado se cada diferença vem de Petermann, do Projeto Marcion ou de emenda de Schmidt; a edição de Petermann não foi aberta. Na tradução, cada unidade deve ser conferida contra a imagem da Brill, e as trocas seguem a F37.

Arquivos recebidos: somente leitura. Trocas de leitura ficam registradas nas notas de trabalho (F37), nunca aqui.

## Lista dos arquivos

| Arquivo | Capítulos (div1) | Colunas AQ | Bytes | SHA-256 |
|---|---|---|---|---|
| pistis.sophia_book_1_part1.xml | 1 a 10 | 1-32 | 292309 | 7625e19012ec2ffef63301f08ab0b431390f0c8f3ba0df59142481889d59c580 |
| pistis.sophia_book_1_part2.xml | 10 a 23 | 32-62 | 302797 | 7fdcfcc9658b9ad7cfe31870ba54df6ccbc34a0ead9cb85a75b257edce9d3017 |
| pistis.sophia_book_1_part3.xml | 23 a 32 | 62-89 | 286395 | 36a51cad325afca519c55f6a21e3d4d4390d54530b1868121b9b5f8c9cc2decf |
| pistis.sophia_book_1_part4.xml | 32 a 39 | 89-119 | 297064 | fb61248f8b61c4eb7765301d24b226daefa8a8401d827f50976b1bac2d73dec7 |
| pistis.sophia_book_1_part5.xml | 39 a 46 | 119-145 | 285740 | 813e19bb31323477fbff054142bb4d180f78667294486ae51b5bc88043c38539 |
| pistis.sophia_book_1_part6.xml | 46 a 51 | 145-174 | 297794 | 2afc668d9bd76d9421ba0526dc3eb8377491ddba0f6e1a0a633d98611f136d20 |
| pistis.sophia_book_1_part7.xml | 51 a 58 | 174-205 | 305175 | b0fbe0999ad4187434a8977ca193e7d5f64afa3c5af8832af877d683d4315b07 |
| pistis.sophia_book_1_part8.xml | 58 a 62_note | 205-228 | 228908 | 3f52c4646ffaf939a82c1d7dc41de9d54a865f0ab363937801b4332ec8dc754a |
| pistis.sophia_book_2_part1.xml | 63 a 67 | 229-260 | 299904 | 9a8008d3c1ebeca43f9f3f18df19212b3ca914fbc3df1e727a35a3ed32c3d32f |
| pistis.sophia_book_2_part2.xml | 67 a 71 | 260-291 | 292237 | 27ff58ee5e81903b63d1b17c2c82630ccf16adbb1033f6c9a94c0751c856060f |
| pistis.sophia_book_2_part3.xml | 71 a 78 | 291-322 | 309683 | 48a5583062b463bb5e77a06fbd5102e862f7f313e3b853ce792225fd957d74d8 |
| pistis.sophia_book_2_part4.xml | 78 a 85 | 322-350 | 287429 | f39b975467d80dd80d156ab13c37760a6939ef1a0449062736f3d01a135691fd |
| pistis.sophia_book_2_part5.xml | 85 a 91 | 350-379 | 287010 | fe195fd66ea284f4b83008d455061d277c6e4cb631f8726a5da8b547cea2d70a |
| pistis.sophia_book_2_part6.xml | 91 a 95 | 379-405 | 272787 | 6915ab8ef46237a61c284cb0a69532f74d51d0c126c6fb1baf7f0a6d116160c9 |
| pistis.sophia_book_2_part7.xml | 95 a 97 | 406-434 | 287787 | 447c23e7a315c8e2446a83ee204b668551605f10f836039a41bb21018d9f0397 |
| pistis.sophia_book_2_part8.xml | 97 a 100 | 434-459 | 285553 | da47f4f82feddc935e27aadb58cdedf3f045ba67a4c254be4c412b5a18481e15 |
| pistis.sophia_book_2_part9.xml | 100 a 101 | 459-468 | 106295 | 935940c85e53f6b3a3a8a442249348a1ced9a41c8afb8044e613ad14a74bdf6f |
| pistis.sophia_book_3_part1.xml | 102 a 106b | 469-498 | 312823 | c037e96c2242b97fd948d58b19156ced50be58d24032c277f7ed361dfddab080 |
| pistis.sophia_book_3_part2.xml | 107 a 111 | 498-523 | 275127 | ab92391d63865baf8e23f313c20696771cd747d43f5812e3230afd3951685b67 |
| pistis.sophia_book_3_part3.xml | 112 a 115 | 523-545 | 277768 | d2766cfc4d953de28ad862b5a7da3fd05178604da3fde2414acd0c28c77f7b89 |
| pistis.sophia_book_3_part4.xml | 116 a 124 | 545-569 | 295301 | 618fb9bb8bf1e5718025b2e15f2c177c294082a5da11b0495fb625ee34700a49 |
| pistis.sophia_book_3_part5.xml | 125 a 130 | 569-595 | 284998 | 59359d297a6b5604532a12ed37c9e5a6c63ac2877df74362d1a441e9cc41e232 |
| pistis.sophia_book_3_part6.xml | 130 a 132 | 595-620 | 280748 | c4a71406d507b682fd60893f6bcfffa5418410a5dc057477d0383b8362c9305a |
| pistis.sophia_book_3_part7.xml | 132 a 135 | 620-636 | 195036 | cd11a5cad714c9a62b9c08d6c587e881353b918e00970cfdac3a3119cdddcb78 |
| pistis.sophia_book_4_part1.xml | 136 a 141 | 637-661 | 286936 | c2aa36cb35d85e5a884ae28fdc8fe292a3515c265b0d9f934a0ecc44240c62dd |
| pistis.sophia_book_4_part2.xml | 141 a 147 | 661-687 | 294793 | 1dcc0fa5d21dcf7748eb54fb1e59e63bb08ea137eb6d05a6cb72352a47ad0843 |
| pistis.sophia_book_4_part3.xml | 147 a 148 | 687-692 | 55672 | a4611081265dc63a3e0482ad4acfa7ec126bace8a9cef45441a3d72d1ddf6b8b |
| pistis.sophia_Postscript_part1.xml | 148_postscript a 148_postscript | 693-693 | 9411 | cfc98905015bbae945831b3e29da9f00b9846d6d3614729f28d83831d34fd207 |
