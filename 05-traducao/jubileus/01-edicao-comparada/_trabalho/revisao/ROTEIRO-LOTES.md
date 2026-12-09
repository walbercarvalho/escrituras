# Roteiro da releitura dos lotes 6-10 a 46-50 (revisão F49, frentes A e C; método F50, critério F51)

Projeto: tradução de Jubileus para o português do Brasil, direto do ge’ez (texto de VanderKam, CSCO510, pela transcrição de HaCohen). O livro inteiro está em rascunho. Walber, o dono do projeto, decide; ele não lê ge’ez. A frente B (coerência de termos) e o lote 1-5 já foram feitos e não devem ser desfeitos.

Cada leitor recebe uma tarefa: **A** (releitura de UM capítulo, palavra por palavra) ou **C** (as marcas [?] de um lote de capítulos). **Não altere nenhum arquivo existente.** Escreva só os arquivos de saída da sua tarefa, na pasta do lote que o pedido indicar (`J/_trabalho/revisao/lote-AA-BB/`). Quem aplica as propostas é a sessão principal, depois de conferir cada uma.

## Arquivos (raiz C:/Claude/Projetos/Escrituras; pasta do livro J = 05-traducao/jubileus/01-edicao-comparada)

- `J/_trabalho/jubileus-NN-dados.json`: fonte única. É um objeto com a chave `registros`, uma lista de registros com `unidade`, `geez`, `portugues`, `nota_id`, `nota_titulo`, `nota`, `estado`, `texto_base`.
- `J/_trabalho/jubileus-NN-analise.md`: a análise palavra por palavra feita antes da tradução.
- `J/_trabalho/jubileus-NN-consultas.md` e `.json`: verbetes do Leslau já consultados, com página.
- `J/_trabalho/jubileus-NN-retificacoes-transcricao.json`: trocas já feitas na transcrição recebida.
- `J/_trabalho/revisao/triagem-AA-BB.md`: triagem por script (palavras pequenas do ge’ez sem par aparente no português). Serve só como ordem de atenção: ela erra para mais e para menos. Leia todas as unidades.
- `GLOSSARIO.md` (raiz): formas fixadas. Procure pela grafia ge’ez, não pela palavra portuguesa. Leia as seções "Jubileus: revisão da coerência dos termos, 09/12/2026" e "Jubileus: revisão do lote 1-5, 09/12/2026" e "Jubileus: revisão dos lotes 6-10 e 11-15, 09/12/2026" e "Jubileus: revisão dos lotes 16-20 e 21-25, 09/12/2026" e "Jubileus: revisão dos lotes 26-30 e 31-35, 09/12/2026" e "Jubileus: revisão do lote 36-40, 09/12/2026" e "Jubileus: revisão do lote 41-45, 09/12/2026". Não proponha voltar atrás no que elas fixaram. Os "pontos levantados e não decididos" do fim da seção do lote 1-5 (ካልእ, ኰነነ, ነገር/ነገረ, ordenado, estacte, profanar) ficam como estão: não proponha troca; se achar ocorrência relevante, registre como achado sem troca.
- `LICOES.md` (raiz): L083, L084, L085 e L088, resumidas abaixo, e L089 (para a tarefa C: marca posta por verbete não localizado costuma fechar quando se procura a raiz sem prefixos e sufixos e com as letras fracas ወ, የ, አ dentro dela).
- Exemplos dos lotes 6-10, 11-15, 16-20, 21-25, 26-30, 31-35, 36-40 e 41-45: `J/_trabalho/revisao/lote-NN-NN/RELATORIO.md`.
- L090 (frente A): termo fixado no glossário se procura pela raiz com todas as grafias da letra (ሠ/ሤ/ሥ, ጸ/ፀ); arrancar por ሠረወ escapou em 20:4, 24:31 e 24:33. Nota que afirma a leitura do impresso não dispensa reabrir a imagem.
- L092 (frente A): conte cada ወ da lista e do começo de oração; em 30:22 (ወእመሰ, "Mas se") e 33:16 (primeiro membro de uma lista) o "e" caído escapou ao leitor e só o contador achou.
- Conferência da sessão principal: `contar_e.py CAP...` aponta versículos com menos e que ወ conjunção; só sinal (números e ወ da raiz dão falso alarme).
- `REVISAO-PENDENTE.md` (raiz): as dúvidas [?] registradas por capítulo.
- Exemplo de propostas boas e de recusas: `J/_trabalho/revisao/lote-01-05/RELATORIO.md` e `J/_trabalho/revisao/lote-01-05/aceitas.json` (chave `recusadas`, com o motivo).

## Imagens das fontes

Script: `J/_trabalho/revisao/imagem.py`. Rode assim (Git Bash), com a sua pasta de saída própria:

    /c/Python314/python -X utf8 C:/Claude/Projetos/Escrituras/05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/imagem.py FONTE PASTA PAGINA_PDF [...] < /dev/null

- `csco510`: texto etíope com o aparato crítico no pé da página. Página PDF = página impressa + 17. Página PDF onde começa cada capítulo (N:1), pela camada de texto: 6: 51; 7: 59; 8: 67; 9: 74; 10: 77; 11: 83; 12: 89; 13: 95; 14: 100; 15: 104; 16: cerca de 110; 17: 116; 18: 119; 19: 122; 20: 128; 21: 131; 22: 136; 23: 142; 24: 149; 25: 155; 26: 160; 27: 166; 28: 170; 29: 176; 30: 180; 31: 186; 32: 192; 33: 198; 34: 203; 35: 207; 36: 213; 37: 218; 38: 223; 39: 227; 40: 230; 41: 233; 42: 237; 43: 241; 44: 246; 45: 251; 46: 254; 47: 256; 48: 259; 49: 262; 50: 268. Confirme pelo número do versículo na margem.
- `csco511`: tradução inglesa de VanderKam, com notas. PDF = impressa + 37. Localize o capítulo pela camada de texto (busque "N:1" por script e confira na imagem); as notas de rodapé citam outros versículos, então a primeira ocorrência pode enganar.
- `leslau`: Comparative Dictionary of Ge’ez, 1987. PDF = impressa + 52. Sai em duas colunas (a, b). Para achar o verbete, `J/_trabalho/revisao/achar_leslau.py` busca na camada de texto (leia o script antes; a camada de texto é imperfeita, confirme sempre na imagem).

Abra o PNG com a ferramenta Read. Para ler uma linha pequena, recorte e amplie a região da página com PyMuPDF (`fitz`, em `C:/Claude/Projetos/Escrituras/.etapa0-deps`, com `sys.path.insert`). Pasta de saída: `C:/Users/walbe/AppData/Local/Temp/claude/s/508528947949/scratchpad/` + a subpasta que o pedido indicar (crie).

## Regras técnicas

- Ge’ez nunca pela saída do terminal do Windows (corrompe). Leia arquivos com a ferramenta Read; para filtrar, escreva um script Python em UTF-8 na sua pasta de rascunho que grave o resultado em arquivo, e leia o arquivo.
- Python: `/c/Python314/python -X utf8 arquivo.py < /dev/null`. Nunca `python -` nem `python3 -` com heredoc ou `-c` longo (trava).
- Nunca use o travessão longo (U+2014) em nada que escrever.
- Português do Brasil.

## Tarefa A: releitura de um capítulo contra o ge’ez

Para cada unidade, percorra o ge’ez palavra por palavra contra o `portugues`:

1. L083: palavras pequenas que caem: conjunções (ወ, እስመ, አላ, ከመ), preposições (እም, በ, ለ, ዲበ, ውስተ, ማእከለ), pronomes de objeto e dativos (ሊተ, ሎቱ), partículas (ኪያ, -ሂ, -ኒ, -ሰ), advérbios (ወትረ, ዳግመ), verbos auxiliares, preposição repetida (ለ... ወለ...: para... e para...).
2. **Critério da F51:** todo ወ do ge’ez tem o seu "e" no português, inclusive o que abre a frase. Proponha repor cada "e" que caiu. Vale também para o ወ de apódose, depois de oração temporal ou de gerúndio (6:1, 15:22: "e saiu", "e Egziabher subiu"). Exceções que não são queda: o ወ jussivo depois de ordem, vertido por que (6:20, 6:32); o ወ que liga ao verbo seguinte numa construção que o português já marca de outro modo e a nota explica.
3. L084: compare a análise (`analise.md`) item por item com o português. O que a análise marcou (perífrase, modo, advérbio, construção, sufixo pronominal) tem de estar no português, ou a nota explica por quê.
4. L085: leia prefixo e desinência de cada verbo na forma impressa (pessoa, número, gênero, perfeito/imperfeito/subjuntivo/imperativo, passivo, causativo/reflexivo). Não aceite a leitura corrente dos tradutores, de Gênesis ou do inglês se a forma do texto diz outra coisa. Exemplos do lote 1-5: ተንሥአ é levantar-se, não ser tomado; ተውህበ é foi dado, não foi colocado; ተጽሕፈ é foi escrito.
5. Palavra acrescentada para fechar a frase em português tem de estar entre colchetes. Nada parafraseado, nada explicado dentro do texto. Repetição do original fica repetida.
6. ኀደገ: abandonar (objeto pessoa, aliança, lei), deixar (largar, permitir), remitir (perdoar dívida/pecado). Confira o sentido de cada ocorrência.
7. Termo que contraria o GLOSSARIO.md (procure pela grafia ge’ez).
8. Nota que diz algo que o texto já não faz, ou que cita página não registrada.
9. Não decida as marcas [?]: elas são da tarefa C. Mas palavra caída dentro de um versículo com [?] é da sua tarefa; proponha sem mexer na marca.

Não proponha troca de estilo. Só proponha o que a fonte sustenta. Abra a imagem do CSCO510 sempre que a proposta depender da forma impressa ou do aparato (ex.: o português segue um manuscrito que não é o texto-base). Se notar indício de erro de transcrição (letra diferente do impresso), registre como achado, sem troca, com página e linha; não o corrija.

Saída da tarefa A:

1. `propostas-NN-A.json` (NN = número do capítulo com dois dígitos), lista de objetos no formato abaixo.
2. `propostas-NN-A.md`: relato em português: unidades relidas (contagem), achados por tipo, páginas abertas em imagem, o que não conseguiu conferir.

## Tarefa C: as marcas [?] de um lote

Para cada [?] no `portugues` dos capítulos do lote: leia a nota, abra a imagem da página do CSCO510 (texto e aparato) e o verbete do Leslau em imagem. Se preciso, a nota de VanderKam no CSCO511. Decida:

- **fechar**: a evidência resolve. Diga qual, com página PDF e impressa. Dê o português novo sem [?] e a nota ajustada.
- **manter**: a dúvida é real (ambiguidade do próprio ge’ez, variante, palavra rara). Diga por que continua.
- **reformular**: a dúvida continua, mas a proposta portuguesa ou a nota melhora.

Na tarefa C, troque só o trecho ligado à dúvida. Palavras caídas no resto do versículo são da tarefa A, feita em paralelo por outro leitor; não as proponha, para não haver duas propostas sobre o mesmo trecho.

Saída da tarefa C: um `propostas-NN-C.json` por capítulo do lote que tenha [?] (mesmo formato), e um `propostas-C.md` com a decisão sobre cada [?] (fechar/manter/reformular, uma linha cada), as páginas abertas e o que não conseguiu conferir.

## Honestidade

Só cite página que você abriu em imagem nesta tarefa; o que vem de nota antiga, diga que vem da nota. Imagem que você não consegue ler com segurança: diga isso. Não complete de memória. Dúvida visível vale mais do que certeza inventada. A forma da transcrição só pode ser contestada pelos quatro passos (ampliar a página e comparar a letra; ver o lema no aparato; procurar a forma no dicionário; anotar página e linha).

## Formato de cada proposta

    {"unidade": "6:5", "frente": "A" ou "C", "tipo": "palavra caída | análise não seguida | forma verbal | colchetes | termo | nota | [?] fechar | [?] manter | [?] reformular | achado de transcrição",
     "campo": "portugues" ou "nota",
     "antigo": "trecho EXATO copiado do campo, que ocorra uma única vez nele",
     "novo": "texto que entra no lugar",
     "motivo": "uma ou duas frases",
     "evidencia": "palavra ge’ez, linha da análise, CSCO510 p.x/PDFy linha z, Leslau p.x/PDFy",
     "confianca": "alta | média | baixa"}

Para "[?] manter" e achados sem troca, use `antigo` e `novo` vazios. Uma mudança de português que exija mudar a nota vira dois objetos (campo portugues e campo nota). Copie `antigo` exatamente do JSON (mesmos sinais, aspas e acentos). Se fizer duas propostas no mesmo campo da mesma unidade, os trechos `antigo` não podem se sobrepor, e cada um tem de continuar ocorrendo uma única vez depois de aplicada a anterior; confira por script antes de entregar.

Termine com uma resposta curta: número de propostas por tipo e, na tarefa C, quantos [?] ficam abertos.
