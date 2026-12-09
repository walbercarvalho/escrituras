# Roteiro da releitura do lote 1-5 (revisão F49, frentes A e C)

Projeto: tradução de Jubileus para o português do Brasil, direto do ge’ez (texto de VanderKam, CSCO510, pela transcrição de HaCohen). O livro inteiro está em rascunho. Walber, o dono do projeto, decide; ele não lê ge’ez. A frente B (coerência de termos) já foi feita e não deve ser desfeita.

Você relê UM capítulo e escreve propostas. **Não altere nenhum arquivo existente.** Escreva só os dois arquivos de saída indicados no fim. Quem aplica as propostas é a sessão principal, depois de conferir.

## Arquivos (raiz C:/Claude/Projetos/Escrituras; pasta do livro J = 05-traducao/jubileus/01-edicao-comparada)

- `J/_trabalho/jubileus-NN-dados.json`: fonte única. Lista de registros com `unidade`, `geez`, `portugues`, `nota_id`, `nota_titulo`, `nota`, `estado`, `texto_base`.
- `J/_trabalho/jubileus-NN-analise.md`: a análise palavra por palavra feita antes da tradução.
- `J/_trabalho/jubileus-NN-consultas.md` e `.json`: verbetes do Leslau já consultados, com página.
- `J/_trabalho/jubileus-NN-retificacoes-transcricao.json`: trocas feitas na transcrição recebida.
- `J/_trabalho/jubileus-01-04-revisao-0812-conferencia.md`: revisão de 08/12 dos capítulos 1-4 (transcrição já relida contra o impresso).
- `GLOSSARIO.md` (raiz): formas fixadas. Procure pela grafia ge’ez, não pela palavra portuguesa. A seção "Jubileus: revisão da coerência dos termos, 09/12/2026" lista as unificações da frente B: enviar (ፈነወ), construir (ሐነጸ), nações (አሕዛብ), extirpar (ሠረወ), achar (ረከበ), irar-se (ተምዐ), encolerizar-se (ተቈጥዐ), eras (ዓለማት), animal selvagem (አርዌ), abater (ጠብሐ), degolar (ዘብሐ), prostrar (ቀጽዐ), família/linhagem (ዘመድ/ትዝምድ), classe (ዘመድ nos tipos de criaturas). Não proponha voltar atrás nelas.
- `LICOES.md` (raiz): L083, L084, L085 abaixo resumidas.
- `REVISAO-PENDENTE.md` (raiz): as dúvidas [?] registradas por capítulo.

## Imagens das fontes

Script: `J/_trabalho/revisao/imagem.py`. Rode assim (Git Bash), com a sua pasta de saída própria:

    /c/Python314/python -X utf8 C:/Claude/Projetos/Escrituras/05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/imagem.py FONTE PASTA PAGINA_PDF [...] < /dev/null

- `csco510`: texto etíope com o aparato crítico no pé da página. Página PDF = página impressa + 17. Prólogo e 1-3: PDF 18-38; 4: PDF 38-45; 5: PDF 45-51 (localize a página exata pelo número do versículo na margem, ex. "4:31").
- `csco511`: tradução inglesa de VanderKam, com notas. PDF = impressa + 37. 1-3: PDF 38-59; 4: 59-68; 5-6: 68-80.
- `leslau`: Comparative Dictionary of Ge’ez, 1987. PDF = impressa + 52. Sai em duas colunas (a, b). Para achar o verbete, `J/_trabalho/revisao/achar_leslau.py` busca na camada de texto (leia o script antes; a camada de texto é imperfeita, confirme sempre na imagem).

Abra o PNG com a ferramenta Read. Pasta de saída: `C:/Users/walbe/AppData/Local/Temp/claude/s/508528947949/scratchpad/capNN/` (crie).

## Regras técnicas

- Ge’ez nunca pela saída do terminal do Windows (corrompe). Leia arquivos com a ferramenta Read; para filtrar, escreva um script Python em UTF-8 na sua pasta de rascunho que grave o resultado em arquivo, e leia o arquivo.
- Python: `/c/Python314/python -X utf8 arquivo.py < /dev/null`. Nunca `python -` com heredoc (trava).
- Nunca use o travessão longo (U+2014) em nada que escrever.
- Português do Brasil.

## O que fazer

### A. Releitura do capítulo inteiro contra o ge’ez

Para cada unidade, percorra o ge’ez palavra por palavra contra o `portugues`:

1. L083: palavras pequenas que caem: conjunções (ወ, እስመ, አላ, ከመ), preposições (እም, በ, ለ, ዲበ, ውስተ), pronomes de objeto e dativos (ሊተ, ሎቱ), partículas (ኪያ, -ሂ, -ኒ, -ሰ), advérbios (ወትረ), verbos auxiliares.
2. L084: compare a análise (`analise.md`) item por item com o português. O que a análise marcou (perífrase, modo, advérbio, construção) tem de estar no português, ou a nota explica por quê.
3. L085: leia prefixo e desinência de cada verbo na forma impressa (pessoa, número, gênero, perfeito/imperfeito/subjuntivo/imperativo, causativo/reflexivo). Não aceite a leitura corrente dos tradutores se a forma do texto diz outra coisa.
4. Palavra acrescentada para fechar a frase em português tem de estar entre colchetes. Nada parafraseado, nada explicado dentro do texto. Repetição do original fica repetida.
5. ኀደገ: abandonar (objeto pessoa, aliança, lei), deixar (largar, permitir), remitir (perdoar dívida/pecado). Confira o sentido de cada ocorrência.
6. Termo que contraria o GLOSSARIO.md (procure pela grafia ge’ez).
7. Nota que diz algo que o texto já não faz, ou que cita página não registrada.

Não proponha troca de estilo. Só proponha o que a fonte sustenta.

### C. Cada marca [?] do capítulo

Para cada [?] no `portugues`: leia a nota, abra a imagem da página do CSCO510 (texto e aparato) e o verbete do Leslau em imagem. Se preciso, a nota de VanderKam no CSCO511. Decida:

- **fechar**: a evidência resolve. Diga qual, com página PDF e impressa. Dê o português novo sem [?] e a nota ajustada.
- **manter**: a dúvida é real (ambiguidade do próprio ge’ez, variante, palavra rara). Diga por que continua.
- **reformular**: a dúvida continua, mas a proposta portuguesa ou a nota melhora.

Honestidade: só cite página que você abriu em imagem nesta tarefa. Imagem que você não consegue ler com segurança: diga isso. Não complete de memória. Dúvida visível vale mais do que certeza inventada. A forma da transcrição só pode ser contestada pelos quatro passos (ampliar a página e comparar a letra; ver o lema no aparato; procurar a forma no dicionário; anotar página e linha); se houver indício de erro de transcrição, registre como achado, não como troca.

## Saída (só estes dois arquivos)

1. `J/_trabalho/revisao/lote-01-05/propostas-NN.json`: lista de objetos:

        {"unidade": "1:5", "frente": "A" ou "C", "tipo": "palavra caída | análise não seguida | forma verbal | colchetes | termo | nota | [?] fechar | [?] manter | [?] reformular | achado de transcrição",
         "campo": "portugues" ou "nota",
         "antigo": "trecho EXATO copiado do campo, que ocorra uma única vez nele",
         "novo": "texto que entra no lugar",
         "motivo": "uma ou duas frases",
         "evidencia": "palavra ge’ez, linha da análise, CSCO510 p.x/PDFy linha z, Leslau p.x/PDFy",
         "confianca": "alta | média | baixa"}

   Para "[?] manter" e achados sem troca, use `antigo` e `novo` vazios. Uma mudança de português que exija mudar a nota vira dois objetos (campo portugues e campo nota). Copie `antigo` exatamente do JSON (mesmos sinais, aspas e acentos).

2. `J/_trabalho/revisao/lote-01-05/propostas-NN.md`: relato em português: unidades relidas (contagem), achados da frente A por tipo, decisão sobre cada [?] (fechar/manter/reformular com uma linha), páginas abertas em imagem, o que não conseguiu conferir.

Termine com uma resposta curta: número de propostas por tipo e quantos [?] ficam abertos.
