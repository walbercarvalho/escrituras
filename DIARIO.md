# Diário do projeto Escrituras

Este diário registra ações, verificações, correções e pendências. DECISOES.md guarda as decisões de Walber; PROGRESSO.md resume o estado; GLOSSARIO.md fixa nomes e termos; LICOES.md reúne o aprendizado que pode servir a outras traduções. As notas de cada capítulo, coluna ou fragmento guardam a análise linguística e as referências detalhadas.

## 05/12/2026: organização inicial, Etapa 0

- Foram lidos AGENTS.md, CATALOGO.md, DECISOES.md e GLOSSARIO.md. PROGRESSO.md ainda não existia.
- O plano de exclusões e movimentos foi apresentado a Walber. Ele autorizou a execução com a resposta A, registrada na F19.
- Antes dos movimentos, foram registrados caminhos, tamanhos e SHA-256 de 62 arquivos de material. Os quatro arquivos indicados para preservação foram encontrados; a cópia idêntica do Klein foi comparada com o exemplar mantido.
- Os 10 arquivos presentes cuja exclusão era prevista na F8 foram enviados à Lixeira. Os prompts v5 e v6 e o Klein _compressed já estavam ausentes e foram pulados.
- Os outros 52 arquivos foram movidos conforme o mapa aprovado, conservando seus nomes. A conferência posterior confirmou os 52 SHA-256 originais.
- Tanach.txt.zip foi extraído em 01-fontes/hebraico-tanakh/uxlc-txt/, mantendo a estrutura interna. Os 45 arquivos extraídos foram comparados byte a byte com o ZIP: 39 livros, 2 TXT auxiliares e 4 arquivos de licença/apresentação.
- O repositório git foi iniciado. PDF, ZIP e DOCX ficam fora do histórico; seus caminhos e identificadores de integridade constam do manifesto.
- Durante a preparação do histórico, foi detectada conversão de quebras de linha nas fontes. Os arquivos de trabalho continuavam intactos. A regra .gitattributes foi aplicada e as fontes foram registradas novamente; a comparação final confirmou os 45 arquivos do ZIP também dentro do commit.
- Foi encontrada uma linha vazia excedente no fim do catálogo. Ela foi removida.
- O Python disponível estava sem PyMuPDF. A instalação inicial encontrou uma restrição de rede; após autorização de acesso, a ferramenta foi instalada localmente em .etapa0-deps/. Essa pasta fica fora do histórico.
- CATALOGO.md foi atualizado, PROGRESSO.md foi criado e FILA.md reuniu a fila e opções iniciais de textos.
- O índice de manuscritos da Study Edition foi consultado nas páginas impressas 1311 a 1324, correspondentes às páginas 1336 a 1349 do PDF. A página inicial do índice também foi conferida em imagem. Isso identificou opções de leitura; não constitui revisão completa das transcrições de todos esses textos.
- Registro da Etapa 0 no histórico: de8fec2. Manifesto: _arquivo-chatgpt/etapa-0-manifesto.json.

## 05/12/2026: escolha de 1QS e proposta de HTML

- Walber escolheu a opção A, Regra da Comunidade, testemunho 1QS. A escolha foi registrada na F20.
- A unidade inicial será a coluna I, submetida a Walber para ajuste de estilo antes da continuação.
- Fonte: 01-fontes/mar-morto/The_Dead_Sea_Scrolls_Study_Edition.pdf. O início da coluna I foi localizado e conferido na imagem da página impressa 70, página 95 do PDF. O inglês de apoio está na página seguinte.
- A extração de amostra do PDF mostrou numeração e trechos distribuídos em uma ordem que exige recomposição e conferência contra a imagem. Ainda não foi preparado um original completo, uma linha do rolo por registro.
- Ainda não houve tradução entregue, análise completa da coluna, consulta dos verbetes do Klein para essa coluna ou comparação final com o inglês de apoio.
- Walber pediu considerar HTML para leitura e conferência. Foi proposto HTML local complementar ao Markdown, com original acima da tradução, fonte identificada, data, estado e notas acessíveis por links.
- Continua pendente a organização da apresentação: A, índice geral e uma página por coluna/capítulo; ou B, uma página por livro. A recomendação apresentada foi A. A resposta A anterior escolheu o livro e não aprovou essa organização do HTML.

## 05/12/2026: documentação permanente e ponytail

- Walber determinou documentar o trabalho e registrar, ao fim da tradução de cada material, as lições úteis para traduções futuras. A instrução foi registrada na F21.
- Foram criados este diário e LICOES.md. AGENTS.md passou a exigir sua manutenção e o balanço final por material.
- A habilidade ponytail já foi encontrada e lida em C:/Users/walbe/.codex/skills/ponytail/SKILL.md. Ela está disponível neste ambiente; não foi necessária uma instalação ou cópia adicional dentro do projeto.
- Seu uso nas tarefas técnicas foi registrado, mantendo todas as exigências linguísticas de AGENTS.md.
- As lições registradas até agora decorrem da organização e da preparação. Não há material traduzido e concluído do qual se possa relatar um balanço linguístico.

## Como continuar o diário

Acrescentar uma entrada datada a cada sessão ou lote. Informar o material e a unidade trabalhada, ações efetivamente realizadas, arquivos alterados, referências consultadas, verificações e resultados, correções e pendências. Citar a decisão de Walber quando houver. Não registrar como executado algo apenas proposto ou planejado. As justificativas devem ser verificáveis nas fontes e nos arquivos do trabalho; não é necessário transcrever cada operação de ferramenta nem raciocínios internos.

## 05/12/2026: acompanhamento do andamento

- Walber pediu uma barra de status e perguntou quanto falta. A instrução de acompanhamento foi registrada na F23.
- Conferência: a pasta 05-traducao ainda estava sem entregas. A coluna I estava com 0/26 linhas traduzidas; localizar e visualizar a fonte não equivale a traduzir.
- Foi informada a limitação da ferramenta disponível: resumo de execução e atualizações no chat, sem controle de uma barra percentual fixa. Não foi criado painel externo ou automação.
- Será usado acompanhamento por etapas e contagens reais. A preparação linguística de 1QS foi retomada, independentemente da escolha de organização do HTML.

- A extração bruta da página 95 foi salva em 05-traducao/mar-morto/01-regra-da-comunidade/_trabalho/1qs-pagina-95-extracao-bruta.txt, com PREPARACAO.md identificando seu alcance e suas limitações. O quadro atual foi acrescentado a PROGRESSO.md. O Klein foi aberto para pesquisa preliminar; nenhum verbete foi ainda validado ou citado como consulta concluída para a coluna. A tradução continua em 0/26 linhas.
