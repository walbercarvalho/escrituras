# Lições para traduções futuras

Consultar este arquivo antes de iniciar outro material e ao retomar trabalho relacionado. Cada lição deve indicar o fato observado, sua evidência, como aplicá-la e seus limites. Uma preferência editorial só vira regra geral depois de aprovada por Walber e registrada em DECISOES.md.

## Lições já verificadas na preparação

### L001: preservar os arquivos antes de reorganizar

Data: 05/12/2026. Origem: Etapa 0.

Antes de excluir uma redundância, localizar o exemplar mantido. Antes de mover, registrar origem, destino, tamanho e SHA-256; depois comparar cada destino com seu registro. Na Etapa 0, os 52 arquivos movidos conservaram seu SHA-256.

Evidência: _arquivo-chatgpt/etapa-0-manifesto.json e a conferência registrada em PROGRESSO.md. Essa comparação prova a preservação dos bytes, não a correção editorial ou a qualidade da edição.

### L002: preservar também o conteúdo guardado no histórico

Data: 05/12/2026. Origem: Etapa 0.

A conversão automática de quebras de linha do git pode alterar o conteúdo registrado mesmo quando o arquivo local permanece intacto. Aplicar as regras de preservação de .gitattributes antes de incluir as fontes no histórico. Se já tiverem sido incluídas, atualizar o registro segundo essas regras e conferir os bytes armazenados.

Evidência: na conferência intermediária, o texto de Amos.txt guardado no histórico diferia do ZIP. Após o ajuste, os 45 arquivos do pacote coincidiram byte a byte também no commit de8fec2. Não reformatar originais para eliminar avisos de espaços ou fins de linha.

### L003: texto extraível de PDF ainda exige conferência de ordem e numeração

Data: 05/12/2026. Origem: preparação de 1QS, coluna I.

Conseguir extrair caracteres não comprova que linhas, números e colchetes saíram na ordem correta. Conferir a extração contra a imagem e reconstruir as unidades da fonte no arquivo de trabalho antes da análise linguística.

Evidência: amostra de 1QS na página impressa 70, página 95 do PDF da Study Edition. A imagem contém as linhas 1 a 26 da coluna I; a extração mistura a posição dos números com trechos de texto. Esta observação é de uma amostra, sem conclusão sobre a qualidade de toda a edição.

### L004: identificar a língua e o dialeto do dicionário

Data: 05/12/2026. Origem: catálogo e correção do método anterior.

O catálogo registra que os prompts antigos indicavam o Klein do inglês para validar hebraico. A decisão F7 fixa o Klein do hebraico. O catálogo também distingue o Azevedo saídico do Takla boáirico. Antes de uma consulta, confirmar que o dicionário corresponde à língua e, quando relevante, ao dialeto do texto.

Evidência: CATALOGO.md, seções 1 e 3.5; DECISOES.md, F7; AGENTS.md, método. São identificações e regras herdadas do levantamento, não consultas de verbetes realizadas nesta etapa. Ainda é obrigatório abrir cada verbete necessário e registrar a página.

### L005: índice de manuscritos não comprova disponibilidade do original

Data: 05/12/2026. Origem: consulta do índice da Study Edition.

A edição lista rolos bíblicos no índice, mas fornece para eles referências, sem transcrever seus textos originais. Antes de marcar um item como pronto, abrir sua entrada e confirmar que o original necessário está efetivamente disponível e legível.

Evidência: catálogo, seção 5; prefácio da edição, páginas impressas ix e xii; índice iniciado na página impressa 1311. A presença de uma entrada no índice, ou de uma tradução inglesa, não substitui o texto-base.

### L006: separar decisão, proposta e trabalho realizado

Data: 05/12/2026. Origem: escolha de 1QS e proposta de HTML.

Associar cada resposta à pergunta que a originou. A resposta A escolheu 1QS. A escolha entre as duas organizações de HTML permanece pendente. Manter essa diferença nos registros evita tratar uma proposta como aprovação e uma preparação como tradução concluída.

Evidência: DECISOES.md, F20 e solicitação de apresentação; DIARIO.md, escolha de 1QS. O HTML ainda não foi criado, e a coluna I ainda não foi traduzida.

## Balanço obrigatório ao fim de cada material

Material significa o livro ou tratado no testemunho escolhido. Capítulos, colunas e fragmentos são unidades de trabalho; suas ocorrências são registradas durante a tradução e reunidas no balanço do material.

Ao terminar a tradução e a revisão do material, criar balanco.md em sua pasta dentro de 05-traducao/[corpus]/[NN-livro]/. Registrar separadamente se a aprovação de Walber ainda estiver pendente. O balanço deve conter:

1. Identificação do texto, testemunho, edição, língua ou dialeto, unidades cobertas, datas e estado editorial.
2. Fontes e dicionários usados, com páginas, locais dos arquivos e referências às notas que sustentam as conclusões.
3. Escolhas difíceis e motivos, ambiguidades preservadas, variantes relevantes e limites das leituras.
4. Termos e nomes acrescentados ou alterados no glossário, com as ocorrências e os motivos de variação.
5. Erros encontrados e corrigidos, sua causa, alcance e a conferência que confirmou a correção.
6. Ajustes pedidos por Walber, com a decisão correspondente; separar preferências aprovadas de propostas ainda em discussão.
7. Lições reaproveitáveis, condições em que se aplicam e limites que impedem generalizá-las para outra língua, época ou manuscrito.
8. Dúvidas que continuam abertas e o que falta consultar. Uma dúvida permanece visível mesmo no encerramento de uma etapa.
9. Arquivos entregues e identificação do registro final no histórico; conferir a correspondência entre Markdown e HTML quando o HTML existir.

Depois, acrescentar aqui um resumo das novas lições com um identificador, data e link para o balanço. Atualizar PROGRESSO.md, GLOSSARIO.md e DECISOES.md quando houver conteúdo pertinente e registrar as alterações no histórico. Consultar essas lições no começo do material seguinte. Não transformar automaticamente uma escolha específica de um texto em regra para todos os demais.

## Materiais concluídos

Nenhum até o momento. Regra da Comunidade, 1QS: escolhida; coluna I em preparação. O balanço será escrito a partir do trabalho efetivamente realizado, sem antecipar conclusões.
