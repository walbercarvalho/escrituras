"""Etapa 16: balanço atualizado de Jubileus depois da revisão F49, estado rascunho revisto nos cabeçalhos,
e registros (PROGRESSO, DIARIO, LICOES, CATALOGO). Para sem gravar se um trecho não for único."""
import json, pathlib
A = pathlib.Path(__file__).resolve().parent
J = A.parents[2]
R = A.parents[5]
N = json.loads((A / "numeros.json").read_text(encoding="utf-8"))
TAB = (A / "tabela.md").read_text(encoding="utf-8").strip()
REV = "_trabalho/revisao"

def troca(t, a, b):
    assert t.count(a) == 1, a[:60]
    return t.replace(a, b)

def entre(t, ini, fim, novo):
    i = t.index(ini); j = t.index(fim, i) + len(fim)
    return t[:i] + novo + t[j:]

p = J / "balanco.md"
t = p.read_text(encoding="utf-8")
t = troca(t, "Trabalho de 07 a 09/12/2026.", "Tradução de 07 a 09/12/2026; revisão (F49) de 09 a 10/12/2026.")
t = entre(t, "Estado: rascunho integral conferido.", "Marcas [?] não equivalem a validação.",
f"""Estado: rascunho revisto. O rascunho integral fechou em 09/12/2026 (commit de93a72) e foi revisto entre 09 e 10/12/2026 pela F49, em quatro frentes: B, coerência dos termos nos 50 capítulos; A, releitura palavra por palavra contra o impresso (1 a 46 pela F49, 47 a 50 pela F55); C, as 244 marcas [?] reabertas com imagem, aparato e Leslau; D, nomes e Tosaka, decididos por Walber (F56, F57, F58). A revisão fechou com um revisor independente numa amostra sorteada de 50 unidades. Estão aprovados por Walber o estilo e o formato do capítulo 1 (F36) e a regra e as formas dos nomes (F58). Continuam pendentes a aprovação integral do texto e as {N['marcas']} marcas [?]. Marcas [?] não equivalem a validação.""")
t = entre(t, "| Capítulo | Versículos |", "Consultas são registros de verbete aberto em imagem.",
TAB + f"""

O capítulo 1 conta o prólogo como unidade: 29 versículos e o prólogo; total, 1307 versículos e o prólogo, cada um com sua nota. [?] em 09/12 é a contagem no rascunho fechado em de93a72. Unidades com o português mudado: unidades cujo português difere do de de93a72, contadas por script ([numeros.py]({REV}/balanco/numeros.py)); incluem os nomes tradicionais entre parênteses da F57. Retificações: registros vigentes entre a transcrição recebida e o texto de trabalho, cada um com página, linha e motivo; a revisão acrescentou 7 (três no lote 1-5, 6:18, 24:33, 41:14 e 41:15). O balanço de 09/12 dava 297 por um critério que não ficou registrado; a contagem por registro dava 305 em de93a72. Consultas: registros de verbete aberto em imagem nos arquivos de consultas do rascunho; os verbetes abertos na revisão estão nos relatórios de cada etapa e não entram nesta coluna.""")

t = troca(t, "- Comparação entre testemunhos: a F33",
"- Tosaka (32:27 e 32:29): o texto explica o nome (pois aquele dia foi acrescentado), e a forma parece ser a palavra comum para acréscimo (Leslau p.619/PDF671). Fica Tosaka (acréscimo) na primeira ocorrência, pela F56; os poços que o texto explica continuam traduzidos pelo sentido.\n- Revisor independente: pontos de interpretação que ele levantou ficaram sem troca e foram para REVISAO-PENDENTE.md (ver a seção 8).\n- Comparação entre testemunhos: a F33")

t = entre(t, "As propostas não são nomes aprovados por Walber nem etimologias confirmadas.", "a versão de estudo e o glossário não mudam.",
"""A regra única e as formas atuais dos nomes foram aprovadas por Walber (F58); troca futura só entra com motivo novo e registro. As etimologias continuam sem confirmação. O nome tradicional vai entre parênteses na primeira ocorrência do livro de cada nome (F13); antes da revisão isso só estava em 35 nomes, e a F57 levou a regra a mais 272. Tosaka fica Tosaka (acréscimo) (F56). A leitura fluida (F44, F45) troca os nomes pela forma portuguesa corrente pela tabela ferramentas/leitura-fluida/nomes/jubileus.tsv e tira as glosas entre parênteses; a versão de estudo e o glossário não mudam por ela.

Na revisão, a frente B achou deriva de termos entre lotes (112 trocas em 75 versículos; [relatório](_trabalho/revisao/revisao-b-termos.md)), e cada lote da revisão e o revisor independente acrescentaram uma seção ao GLOSSARIO.md. Exemplos: ተምዐ, ፈነወ, ሠረወ com todas as grafias; ክብር honra e ዐስብ salário em todo o livro; preposição repetida, entre mim e entre ti.""")

t = troca(t, "Os arquivos de primeiro rascunho, das conferências e das revisões não foram reescritos para aparentar acerto desde o começo.",
f"""Revisão F49, 09 e 10/12/2026, com relatório de cada etapa em {REV}/:

- B, termos: 112 trocas em 75 versículos.
- A e C, lotes 1-5 a 46-50: 204, 137, 94, 76, 74, 84, 54, 62, 67 e 43 trocas, 895 ao todo; releitura A de 47-50 (F55): 40.
- Retificações novas da transcrição: 7, cada uma pelos quatro passos da F37.
- D: Tosaka (F56) e 272 nomes tradicionais entre parênteses (F57).
- Revisor independente: 38 trocas; o texto mudou em 14 das 50 unidades sorteadas, e cada achado foi procurado no livro inteiro ([relatório]({REV}/revisor/RELATORIO.md)).
- No livro, {N['unidades_mudadas']} das {N['unidades']} unidades têm hoje português diferente do rascunho de 09/12, contando os parênteses da F57.

Tipos de erro, pela contagem da F52 nos lotes 1-15: das 300 trocas no texto, 199 eram palavra pequena caída (140 "e", 26 preposições, 12 "também", 9 "porém"), 24 formas verbais lidas pela tradução conhecida, 21 termos variando, 12 análises não levadas ao texto e 11 acréscimos sem colchetes. Daí as três medidas da F52 no AGENTS.md: lista fixa de conferência, regra do [?] e leitor independente por lote. Nos lotes seguintes e no revisor, os tipos foram os mesmos, mais o sufixo escrito numa letra só (ያልህቀ, ያውድቀ), o gênero do verbo apagado no português (28:11-22) e nota ou título que não acompanhou o texto.

Conferência: cada proposta de leitor foi conferida contra o ge’ez antes de entrar (L088), e as recusadas estão nos relatórios; depois de cada aplicação, contar_e.py, títulos das notas (L092) e pendências sincronizadas. Verificação final por script: {N['unidades']} registros, 0 falhas.

Os arquivos de primeiro rascunho, das conferências e das revisões não foram reescritos para aparentar acerto desde o começo.""")

t = troca(t, "- F21, F23 e F28: documentação, acompanhamento visível e dúvidas reservadas para outro projeto.\n\nNenhuma dessas respostas aprova interpretações, nomes, o critério para Tosaka ou as dúvidas abertas. A aprovação integral do texto de Jubileus está pendente.",
"""- F21, F23 e F28: documentação, acompanhamento visível e dúvidas reservadas para outro projeto.
- F49: revisão com as frentes A, B, C e D; termos primeiro, depois lotes; parada só no primeiro lote.
- F50: leitores em paralelo, triagem por script e Sonnet na releitura.
- F51: o ወ volta sempre como "e", também no início de frase.
- F52: lista de conferência, regra do [?] e leitor independente por lote, no AGENTS.md.
- F55: frente A estendida aos capítulos 47 a 50.
- F56: Tosaka (acréscimo).
- F57: nome tradicional entre parênteses na primeira ocorrência de cada nome.
- F58: regra única e formas dos nomes aprovadas.

Preferências aprovadas: estilo do capítulo 1, critério do ወ, regra e formas dos nomes, Tosaka. Nenhuma resposta aprova interpretações nem as dúvidas [?]. A aprovação integral do texto de Jubileus está pendente.""")

t = troca(t, "- Nomes: regra única e busca no glossário pela grafia ge’ez (L051, L059, L064, L073, L077, L080).",
"""- Nomes: regra única e busca no glossário pela grafia ge’ez (L051, L059, L064, L073, L077, L080).

Da revisão F49 vieram L087 a L095, L097 e L098 (a L096 é do Gênesis Apócrifo):

- Termos: varredura pela raiz, com todas as grafias da mesma letra (L087, L090).
- Leitura independente: leitor sem a conversa acha o que a releitura do tradutor não acha, e cada proposta é conferida antes de entrar (L088); uma amostra sorteada lida por outro modelo ainda achou troca em 14 de 50 unidades (L098).
- Dúvidas: [?] posto por verbete não localizado fecha abrindo o verbete, pela raiz e pela forma de dicionário (L089, L093).
- Depois de aplicar: análise, títulos de nota e contador de "e" (L091, L092); letra restaurada pode pedir colchetes na palavra inteira (L094).
- Alcance: capítulo sem releitura palavra por palavra guarda quedas reais (L095); regra de apresentação fixada no início se confere no livro inteiro (L097).""")

t = entre(t, "Permanecem 244 marcas [?] em 208 unidades.", "Não foi implementado sistema de validação (F28).",
f"""Permanecem {N['marcas']} marcas [?] em {N['unidades_com_marca']} unidades; no rascunho eram 244 em 208. A frente C fechou as que a imagem, o aparato e o Leslau resolveram, quase todas postas por verbete não localizado. REVISAO-PENDENTE.md lista cada marca por lote, com motivo e link para a nota; os arquivos _trabalho/jubileus-NN-pendencias.json guardam o original e a proposta portuguesa e foram sincronizados com o texto no fim da revisão. Os números contam marcas, não problemas independentes.

Pontos que pedem consulta além do Leslau: formas sem verbete (por exemplo 44:19 e 44:27 serva, 48:10 males, 49:15 ferir); palavra grega com grafia divergente do dicionário (48:2 abeto); raiz que o dicionário registra com outra letra (50:11 aceita); passagens que o editor julga corrompidas. O Lexicon de Dillmann, citado nas notas do CSCO511, não está na pasta; obtê-lo passaria pela apresentação da F14.

Pontos sem troca, levantados na revisão e guardados para Walber em REVISAO-PENDENTE.md e nos relatórios: ነቅሀ, despertou (7:10, 40:1) e acordou (32:1, 32:26, 33:4); እክል com quatro palavras (pão, mantimento, grão, alimento); ሰገደ ፡ ለ; አምላከ ፡ ሰዳይ em construto; Faron sem artigo até o capítulo 41 e o Faron depois; ሞትከ em 6:38 e 35:9; Arara em 9:5; a construção de 22:28. Cada relatório de lote tem a sua lista de pontos para Walber. Não foi implementado sistema de validação (F28).""")

t = entre(t, "- [Versão de estudo em HTML](jubileus-leitura.html)", "Nenhuma inspeção visual final do HTML foi feita. Não é validação linguística.",
f"""- [Versão de estudo em HTML](jubileus-leitura.html): ge’ez e português lado a lado, 1308 notas e todas as marcas.
- [Leitura fluida](jubileus-leitura-fluida.html), só o português, e a estante comum dos leitores.
- jubileus-01.md a jubileus-50.md, um por capítulo, com cabeçalho, texto, notas e termos enviados ao glossário; estado rascunho revisto.
- _trabalho/: original de trabalho e original recebido, retificações, análise, primeiro rascunho, dados, pendências e consultas de cada capítulo; conferências da transcrição e da tradução e notas do apoio de cada lote.
- {REV}/: [plano de lotes](_trabalho/revisao/ROTEIRO-LOTES.md), relatório da frente B, um relatório por lote (lote-01-05 a lote-46-50, lote-47-50-A), [frente D](_trabalho/revisao/frente-D/RELATORIO.md), [revisor independente]({REV}/revisor/RELATORIO.md) e os números deste balanço ({REV}/balanco/); os scripts que aplicaram cada troca e o registro do que foi aplicado.
- Este balanço; DIARIO.md, PROGRESSO.md, CATALOGO.md, GLOSSARIO.md, REVISAO-PENDENTE.md, LICOES.md e DECISOES.md atualizados; [plano da revisão](../../../PLANO-REVISAO-JUBILEUS.md).

Verificação final por script ({REV}/verificar.py, resultado em {REV}/verificacao-b.json): para os 50 capítulos, todo texto ge’ez, português e nota dos dados está no Markdown e no HTML, e não há travessão longo; {N['unidades']} registros, 0 falhas. O capítulo 1 em Markdown não sai do gerador e foi acertado à mão quando mudou (L098). Nenhuma inspeção visual final do HTML foi feita. Não é validação linguística.""")

t = entre(t, "O registro final é o commit com o assunto", "O hash não foi escrito antes de o commit existir.",
"""O rascunho fechou no commit de93a72, que inclui a primeira versão deste balanço. Revisão F49: fd0bd44, abertura; d89ea37, frente B; 9502854, lote 1-5; 776040c, 6-15; b4e3d93, método da F52; 00ed23d, 16-25; 116c624, 26-35; 544a0be, 36-40; 942fd68, 41-45; 90e942e, 46-50; 1fd6b7a, releitura de 47-50; e1bc01f, frente D; 86350fd, revisor independente. Os commits do plano vêm logo depois de cada um. O registro final é o commit com o assunto **Jubileus: balanço da revisão F49 (etapa 16)**, que inclui este balanço atualizado; o hash não foi escrito antes de o commit existir.""")
assert "—" not in t
p.write_text(t, encoding="utf-8")

# estado nos cabeçalhos
g = R / "ferramentas/gerar-html-jubileus.py"
s = g.read_text(encoding="utf-8")
s = troca(s, "Estado: **rascunho**; revisão filológica futura e aprovação integral de Walber pendentes.", "Estado: **rascunho revisto** (revisão F49, 09-10/12/2026); dúvidas [?] e aprovação integral de Walber pendentes.")
s = troca(s, "07/12/2026, revisto em 08/12/2026</p>", "07/12/2026, revisto em 08/12/2026 e em 09-10/12/2026 (F49)</p>")
s = troca(s, '<span class="draft">Rascunho</span>', '<span class="draft">Rascunho revisto</span>')
s = troca(s, "', rascunho comparado</title>", "', rascunho revisto</title>")
g.write_text(s, encoding="utf-8")
m = J / "jubileus-01.md"
s = m.read_text(encoding="utf-8")
s = troca(s, "Estado: **rascunho**, conferido como proposta comparada; revisão filológica futura e aprovação de Walber pendentes.", "Estado: **rascunho revisto** (revisão F49, 09-10/12/2026), conferido como proposta comparada; dúvidas [?] e aprovação integral de Walber pendentes.")
m.write_text(s, encoding="utf-8", newline="\n")
lv = R / "ferramentas/leitura-fluida/livros.json"
s = lv.read_text(encoding="utf-8")
s = troca(s, "Versão de leitura do rascunho traduzido do ge’ez, ainda sem aprovação final.", "Versão de leitura do rascunho revisto, traduzido do ge’ez, ainda sem aprovação final.")
lv.write_text(s, encoding="utf-8")

# registros
c = R / "CATALOGO.md"
s = c.read_text(encoding="utf-8")
s = troca(s, "Jubileus: capítulos 1-16 em rascunho e HTML, lotes 2-6 (F36), 7-11 (F38) e 12-16 (F39) traduzidos em 08/12/2026; demais originais a buscar (F15) |",
"Jubileus: prólogo e capítulos 1-50 traduzidos de 07 a 09/12/2026 e revistos de 09 a 10/12/2026 (F49), estado rascunho revisto, [balanço](05-traducao/jubileus/01-edicao-comparada/balanco.md); demais originais a buscar (F15) |")
c.write_text(s, encoding="utf-8")

li = R / "LICOES.md"
s = li.read_text(encoding="utf-8")
s = troca(s, "Lições L042 a L086. [Balanço do rascunho](05-traducao/jubileus/01-edicao-comparada/balanco.md). O encerramento não valida as dúvidas de F28.",
f"Lições L042 a L086. Revisão F49 de 09 a 10/12/2026: estado rascunho revisto, {N['marcas']} marcas [?] em {N['unidades_com_marca']} unidades, regra e formas dos nomes aprovadas (F58), lições L087 a L095, L097 e L098. [Balanço atualizado](05-traducao/jubileus/01-edicao-comparada/balanco.md). O encerramento não valida as dúvidas de F28.")
li.write_text(s, encoding="utf-8")

pr = R / "PROGRESSO.md"
s = pr.read_text(encoding="utf-8")
a = "[Relatório](05-traducao/jubileus/01-edicao-comparada/_trabalho/revisao/revisor/RELATORIO.md). Falta o balanço.\n"
s = troca(s, a, a.replace(" Falta o balanço.", "") + f"- Balanço atualizado: feito. Estado rascunho revisto; {N['marcas']} marcas [?] em {N['unidades_com_marca']} unidades (eram 244 em 208); {N['unidades_mudadas']} das {N['unidades']} unidades com o português mudado desde o rascunho; 0 falhas na verificação. [Balanço](05-traducao/jubileus/01-edicao-comparada/balanco.md). Revisão F49 concluída; aprovação integral de Walber pendente.\n")
pr.write_text(s, encoding="utf-8")

d = R / "DIARIO.md"
s = d.read_text(encoding="utf-8")
assert "balanço da revisão de Jubileus" not in s
s = s.rstrip("\n") + f"""

## 10/12/2026: balanço da revisão de Jubileus (etapa 16)

- balanco.md atualizado pelo roteiro do LICOES.md: estado rascunho revisto, tabela por capítulo refeita por script ([numeros.py]({J.relative_to(R).as_posix()}/{REV}/balanco/numeros.py)), resultados das frentes B, A, C, D e do revisor, decisões F49 a F58, lições L087 a L098 (menos L096), dúvidas abertas, entregas e histórico dos commits.
- Números: {N['marcas']} marcas [?] em {N['unidades_com_marca']} unidades (244 em 208 no rascunho); {N['unidades_mudadas']} das {N['unidades']} unidades com o português mudado desde de93a72, contando os parênteses da F57; {N['retificacoes']} registros de retificação (7 da revisão).
- Estado nos cabeçalhos: rascunho revisto, no gerador, em jubileus-01.md e na ficha da leitura fluida. CATALOGO, PROGRESSO e LICOES atualizados.
- Verificação: {N['unidades']} registros, 0 falhas. Sem inspeção visual do HTML.
- Pendente: aprovação integral de Walber e as {N['marcas']} marcas [?] (F28).
"""
d.write_text(s + "\n", encoding="utf-8")
print("ok")
