# Léxico grego Liddell-Scott-Jones: texto digital do Perseus

- Obra: Henry George Liddell e Robert Scott, A Greek-English Lexicon, revisto e aumentado por Sir Henry Stuart Jones, com a assistência de Roderick McKenzie. Oxford, Clarendon Press, 1940 (9ª edição, chamada LSJ).
- Texto digital: Perseus Digital Library, Tufts University (http://www.perseus.tufts.edu/). Cabeçalho dos arquivos: preparado sob a supervisão de Lisa Cerrato e David Smith; Gregory Crane, responsável; financiamento do National Endowment for the Humanities.
- Origem: repositório https://github.com/PerseusDL/lexica, pasta CTS_XML_TEI/perseus/pdllex/grc/lsj/, commit b1f73c0867bd8e8be0bd6ca4e97b5f36df935827 (última alteração da pasta, de 26/10/2026).
- Endereço exato de cada arquivo: https://raw.githubusercontent.com/PerseusDL/lexica/b1f73c0867bd8e8be0bd6ca4e97b5f36df935827/CTS_XML_TEI/perseus/pdllex/grc/lsj/ seguido do nome do arquivo.
- Arquivos: 27 arquivos TEI XML, um por letra ou grupo de letras, 283.628.944 bytes no total (lista com SHA-256 no fim), mais README-perseus.md, que é o README.md da pasta de origem.
- Licença: Creative Commons Atribuição-CompartilhaIgual 4.0 (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/). O aviso dos arquivos pede: dar crédito ao Perseus Digital Library em formato bibliográfico, com o endereço http://www.perseus.tufts.edu/; identificar cada texto reutilizado e apontar o repositório de origem; oferecer as correções ao Perseus.
- Baixado em 24/12/2026, com a autorização de Walber (F120 de DECISOES.md). O tamanho de cada arquivo foi conferido contra a lista do repositório no mesmo commit.
- Fora do git: os 27 arquivos XML ficam só nesta pasta, pelo tamanho (regra no .gitignore). Este FONTE.md entra no histórico.

## Para que serve

Dicionário do grego fora do Novo Testamento: as palavras gregas dentro dos textos coptas (Pistis Sophia, Nag Hammadi) e os livros gregos. O Abbott-Smith e o Strong continuam sendo os dicionários do grego do Novo Testamento. O texto traz 5.565 vezes a sigla LXX, isto é, cita a Septuaginta nos verbetes.

## Como consultar

    python -I ferramentas/lsj_achar.py saida.txt χώρημα παραστάτης

A busca ignora acentos e espíritos. O arquivo de saída traz, para cada verbete, o arquivo, o identificador (por exemplo n115202) e o texto inteiro. O grego dentro do verbete está em Beta Code, como no arquivo: letras latinas no lugar das gregas (q = teta, c = csi, x = qui, y = psi, w = ômega, h = eta, f = fi), / \ = para os acentos, ) ( para os espíritos e | para o iota subscrito.

Citação nas notas: LSJ, número do arquivo e identificador do verbete (LSJ, arquivo 25, n115202). Não há página: o texto digital não guarda a paginação do impresso.

## Limites

- É leitura do texto digital, não da imagem do impresso; erros de digitação do Perseus são possíveis.
- O verbete resume o uso em autores gregos antigos. O vocabulário dos escritos cristãos e gnósticos pode faltar ou vir com outro sentido: προβολή não traz o uso da Pistis Sophia, e χαραγμή só aparece como pão, num papiro tardio.
- A forma copta de uma palavra grega pode diferir do lema: buscar também a forma vizinha (τριδύναμις não tem verbete; τριδύναμος tem).
- Dicionário é referência sujeita a erro (F28): o verbete não prova sozinho o sentido no contexto.

## Arquivos

| Arquivo | Bytes | SHA-256 |
|---|---|---|
| grc.lsj.perseus-eng1.xml | 42924010 | 96c89b299bd3a81ee8707bd7092e42878d172b3f301da0adfa41d8d09dfbfde9 |
| grc.lsj.perseus-eng2.xml | 5015362 | e711d36e733f6c199afb84819e86ea0f607b92cbaea4ee8a915e77ebc4662ced |
| grc.lsj.perseus-eng3.xml | 4183229 | 2853d7882df86225df5824e63b579f1ac84f72a89f2ae75961a77a443b4958fa |
| grc.lsj.perseus-eng4.xml | 14589047 | dbe9a65694887bac4e99c41155e48926ab4b840157ce955479642925bdfc029b |
| grc.lsj.perseus-eng5.xml | 40083320 | ea63fc316565059bc05c338f369f72b1366dc464e3b3d761e1f9ad447416eb3f |
| grc.lsj.perseus-eng6.xml | 16114 | ce0111eb40d9b9d720e59e0d6caaa97b3386ff72f46b195d7a238756d1348479 |
| grc.lsj.perseus-eng7.xml | 1233933 | 5340dd231acf6bc79d134e57def4c459c71ed9afbcd0ef3ad4457ebcab164c17 |
| grc.lsj.perseus-eng8.xml | 2872655 | 94ea07a228bb7a25f1d2cf93fe0f3fa4b72e6b17553fca069ad06ae5bb78f518 |
| grc.lsj.perseus-eng9.xml | 4732105 | 7f274c8dce5f6837c55f3f3db5c8e86c84c70c42631bb07b761b196d5c0d4f86 |
| grc.lsj.perseus-eng10.xml | 4600809 | 51e496289761bab5fb0c4346eded476f12266ce203a30ed2d0fb7500193a9a81 |
| grc.lsj.perseus-eng11.xml | 23622707 | aefc985475f565798afc59ead25d6afa7175dfbc2ab858ef26cc0f3742b84809 |
| grc.lsj.perseus-eng12.xml | 6753569 | 6f58010f38711cdcd2812ec9baaedc6d51f2cc39adb24ae9941371c0f2cc2543 |
| grc.lsj.perseus-eng13.xml | 12285945 | 983c54dbb094763cb2b92a130656fdd73454b9e85bcfbd121c578c7f4795d58c |
| grc.lsj.perseus-eng14.xml | 4142602 | 8190b1823958783f4820fa7dbeef590cb7f46a50f366473d3008778dfd260c3c |
| grc.lsj.perseus-eng15.xml | 923195 | a5f8cc41fe8a05ad3dc45e105e647f20cadebd46ca5250256fe79913746eedb0 |
| grc.lsj.perseus-eng16.xml | 12280021 | 492ce0d174267544388f4938324a4137f21a8d7ae86e5d28dec5beaf1a496b7e |
| grc.lsj.perseus-eng17.xml | 38222361 | 4c02d9b465e684d4d83286c80049492e7c5e81250e3ed8e6b1ca1d3fb21a6dc5 |
| grc.lsj.perseus-eng18.xml | 677033 | 72f346e95bf9cb334d119103ff1cab89e39b0bb2fae1364de51428ac8655f727 |
| grc.lsj.perseus-eng19.xml | 670625 | 867386bbb250dc127d73ba105a92fd3a2115a94702ec3c1ffdea575c77bdca57 |
| grc.lsj.perseus-eng20.xml | 2250426 | b39478b6c607db3750ab71e5c4dc4ff40b688cac3d966f4afe62d5ec281e142b |
| grc.lsj.perseus-eng21.xml | 22839429 | 21e5b7e46964192e520c90a177b2dc5c7893e524afce356ccbf9054d43d03189 |
| grc.lsj.perseus-eng22.xml | 11627384 | 953b6c398e460cd633be2fefc144e17399a3a9f111d3388d032023227380149b |
| grc.lsj.perseus-eng23.xml | 9108198 | 36ad46cab32dc131619a902d959893a407f1fcfc743c7e129ea9aee6fbde6597 |
| grc.lsj.perseus-eng24.xml | 8185812 | 6d3d8c83110b0a3b94c97cf2f9ddf8ced87a6d740a312de2b8a21a3b224677c7 |
| grc.lsj.perseus-eng25.xml | 6534845 | 5ba38f1e6f5886af6ee236028d6aee8e910aec89cb66954ae719a05a6866111d |
| grc.lsj.perseus-eng26.xml | 1597122 | 174f544c0afed660fb0aebf7457da4d78a26889b8d40922533473bdf0a6b5c9e |
| grc.lsj.perseus-eng27.xml | 1657086 | 23bea40e1fe0484c39df438112c9cf728df29f3c97d9c465f1b1aaa194840ab6 |
