# Conferência final de 1 Enoque em ge'ez (etapa 12)

Data: 15/12/2026. Livro inteiro, capítulos 1 a 108, 1060 versículos. Scripts nesta pasta; rodam com `python -I` a partir da raiz do projeto.

## Regras de forma (conferir-forma.py, relatorio-forma.txt)

A tabela de nomes é a do leitor (ferramentas/leitura-fluida/nomes/enoque-geez.tsv), lida pela classe Nomes do gerador.

- F94 (nome na forma do glossário, com ge'ez e sentido entre parênteses na primeira ocorrência do livro): 55 nomes não tinham a glosa ge'ez na primeira ocorrência, de Lamek (10:1) a Edna (85:3); Sina (1:4) tinha só (Sinai). Depois do capítulo 12 a regra quase não foi seguida para nomes novos, salvo no capítulo 69. Corrigido por aplicar-f94.py: a glosa leva o ge'ez da tabela e, quando o nome português difere da forma, o nome português (Lamek (ላሜክ, Lameque)); quando é igual, só o ge'ez (Raguel (ራጉኤል)). Registro em f94-aplicados.tsv.
- Nomes fora da tabela do leitor: Matusala (15 vezes), Siol (8) e Abel (1) estavam no glossário, com forma fixada em Jubileus, mas não na tabela; o leitor não lhes dava o nome português nem o ge'ez. Entraram na tabela (Matusalém, Xeol, Abel) e receberam a glosa na primeira ocorrência (76:14, 51:1, 22:7).
- Forma do glossário: ትጉሃን é Teguhan (Vigilantes), como em 1:5; em 10:7, 10:9, 10:15 e 91:15 o texto tinha Vigilantes. Voltou a Teguhan, nas notas E10-N03 e E91-N03 também; o leitor continua a mostrar Vigilantes.
- Glosa repetida depois da primeira ocorrência: nenhuma. Forma da tabela que não aparece no texto: nenhuma.
- Ge'ez de um nome na fonte sem a forma no português: 10 casos, nenhum erro. Sete são o teste casando ዳን dentro de outra palavra (ዳንኤል, ወባዕዳን, አብዳን); 24:5 ወአዳም é o adjetivo, agradável; 76:12 ደደክ é gelada e 77:7 መድበራ é deserto [?], as duas escolhas registradas no glossário.
- F58 (forma de Jubileus para o mesmo nome): nenhuma divergência entre a tabela de 1 Enoque e a de Jubileus, pela forma e pelo nome português.
- Palavras com maiúscula no meio da frase fora da tabela: títulos (Senhor, Altíssimo, Escolhido, Filho do Homem, Grande, Santo, Rei, Justo, Criador e outros) e o Sol de 82:15 (Tamaani e Sol). Nenhum nome próprio a mais.

## Correspondência (conferir-correspondencia.py, relatorio-correspondencia.txt)

- Os 108 Markdown foram remontados dos dados. Além dos 23 capítulos com glosa nova, mudou enoque-41.md: a lista de termos do capítulo estava velha em relação aos dados (ser pesado, tadalwa), mudados depois da montagem do lote.
- Português de cada versículo dos dados presente no Markdown e no HTML de estudo: 1060 de 1060. Leitor: 108 capítulos e 1060 versículos; estudo: 108 capítulos.
- Arquivos de trabalho (analise, dados, primeiro rascunho, leitor independente e decisões) nos 108 capítulos: completos.
- Âncoras de nota no Markdown: todas com destino. Links de REVISAO-PENDENTE para 1 Enoque: 72, todos com âncora.
- Versículos com [?]: 68, todos com entrada em REVISAO-PENDENTE (26:2 está na entrada de 24:2). Travessão longo nos Markdown: nenhum.
