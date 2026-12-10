"""Grava propostas-R2.json e propostas-R2.md e confere que cada 'antigo' ocorre uma vez no campo do registro."""
import json
from pathlib import Path
AQUI = Path(__file__).resolve().parent
REV = AQUI.parent
W = AQUI.parents[2]
regs = {}
for p in sorted(W.glob("jubileus-??-dados.json")):
    for r in json.loads(p.read_text(encoding="utf-8"))["registros"]:
        regs[r["unidade"]] = r

E27 = "CSCO510 p.150/PDF167 linha 9 e aparato de 27:11 (imagem aberta); CSCO511 p.172/PDF209 linha 5 (imagem aberta): may he make you increase"
E48 = "CSCO510 p.243/PDF260 linhas 12-13 e aparato de 48:9 (imagem aberta): ያውድቀ]-ቃ 12; ያውድቀከ 25; ያውድቅ 47 58. CSCO511 p.312/PDF349 linhas 11-12 (imagem aberta): wish to make you fall, sem parênteses, ao lado de oppose (you), com parênteses"
GRAM = " A regra da assimilação do ከ do sufixo a ቅ ou ግ final é citada de memória (gramáticas de Dillmann e de Lambdin); não há gramática de ge’ez na pasta e nenhuma foi aberta."
P = []
def add(unidade, tipo, campo, antigo, novo, motivo, evidencia, confianca):
    P.append({"unidade": unidade, "frente": "R", "tipo": tipo, "campo": campo, "antigo": antigo, "novo": novo,
              "motivo": motivo, "evidencia": evidencia, "confianca": confianca})

# 27:11
add("27:11", "colchetes", "portugues", "[te] faça crescer", "te faça crescer",
    "ያልህቀ não é forma sem sufixo: o jussivo de terceira pessoa seria ያልህቅ. O -ቀ final é ያልህቅ + ከ, com o ከ do sufixo de segunda pessoa assimilado ao ቅ, do mesmo modo que ይባርከ ao lado escreve um só ከ para ይባርክ + ከ. O sufixo está no texto, e o te não é acréscimo. Os mss. 9 e 58, que não têm o sufixo em ይባርክ, também não o têm aqui (ያልህቅ, ያልሕቅ). No indicativo o livro escreve a vogal de ligação e o ከ aparece (አልህቀከ, 15:4); no jussivo não há vogal de ligação (ያብዝኅከ, no mesmo versículo)." + GRAM,
    E27, "alta")
add("27:11", "nota", "nota", "te faça crescer, sem o sufixo de objeto e sem ወ antes dele no texto-base",
    "te faça crescer, com o sufixo de objeto -ከ assimilado ao ቅ final (ያልህቅ + ከ, escrito ያልህቀ) e sem ወ antes dele no texto-base",
    "A nota diz que ያልህቀ não tem sufixo; o -ቀ final é o sufixo assimilado (ver a proposta de colchetes).", E27, "alta")
add("27:11", "nota", "nota", "Sem sufixo escrito, o te do português vai entre colchetes, pelo paralelo com ይባርከ e ያብዝኅከ.",
    "O sufixo está escrito no -ቀ final, como o ከ único de ይባርከ; por isso o te do português vai sem colchetes. Os mss. 9 e 58, que não têm o sufixo em ይባርክ, também não o têm aqui.",
    "Acompanha a retirada dos colchetes.", E27, "alta")
add("27:11", "achado sem troca", "portugues", "", "",
    "አምላከ ፡ ሰዳይ está em estado construto (አምላከ, com -a): literalmente Amlak de Saday; o CSCO511 traduz the God of Shaddai. O português tem Amlak Saday, forma do glossário (15:3), que não mostra o construto. Não proponho troca porque a forma está fixada; fica o registro para decisão.",
    "CSCO510 p.150/PDF167 linha 9 (imagem aberta); CSCO511 p.172/PDF209 linha 5 (imagem aberta)", "baixa")

# 28:13
add("28:13", "forma verbal", "portugues", "e chamou o seu nome Semon", "e ele chamou o seu nome Semon",
    "ወጸውዐ é masculino (ele chamou); o feminino seria ወጸውዐት, como ወፀንሰት e ወወለደት na mesma frase. Sem pronome, o português lê Leya como sujeito. Os capítulos 8 a 17 já escrevem e ele chamou (8:1, 8:7, 8:8, 10:18, 11:1, 11:15, 17:14). O mesmo acontece fora da amostra em 28:11, 28:14, 28:15, 28:18 e 28:22.",
    "CSCO510 p.156/PDF173 linha 4 (imagem aberta): ወጸውዐ ፡ ስሞ ፡ ስምዖን", "média")

# 35:9
add("35:9", "nota", "nota", "ኢያሕስም: não faça mal", "ኢያሕስም: não fará mal",
    "A nota cita um português que não é o do texto (que não fará mal).", "Comparação da nota com o português atual; sem imagem.", "média")
add("35:9", "nota", "nota", "ኢይስድዶ: não o persiga", "ኢይስድዶ: não o perseguirá",
    "A nota cita um português que não é o do texto (e não o perseguirá).", "Comparação da nota com o português atual; sem imagem.", "média")
add("35:9", "nota", "nota", "na mesma linha: faz jurar.", "na mesma linha: faze jurar.",
    "O texto e o título dizem faze jurar; o fim da nota diz faz jurar.", "Comparação da nota com o português atual; sem imagem.", "média")

# 36:14
add("36:14", "palavra acrescentada", "portugues", "não tenho nada a dizer a respeito dela", "não tenho o que dizer a respeito dela",
    "ወአልብየ ፡ ዘእብል: e não tenho o que eu diga. O único indefinido do ge’ez é ምንተኒ ፡ ቃለ, que o português já traduz por palavra alguma; nada entra a mais.",
    "Leitura do ge’ez da folha; página não aberta.", "baixa")

# 40:1
add("40:1", "achado sem troca", "portugues", "", "",
    "ነቅሀ: despertou aqui e em 7:10; acordou em 32:1, 32:26 e 33:4, com a mesma expressão do seu sono em 32:1 e 32:26. Mesma palavra ge’ez com duas portuguesas, fora desta unidade.",
    "Busca nos 50 arquivos de dados (_r2/busca3.md); sem imagem.", "média")

# 41:12
add("41:12", "termo", "portugues", "e ela concebeu dele", "e ela concebeu para ele",
    "ወፀንሰት ፡ ሎቱ: ሎቱ é para ele; o livro traduz ወለደት ፡ ለ por deu à luz para (28:11, 28:13). Dele dá o sentido, não a preposição.",
    "CSCO510 p.217/PDF234 linha 16 (imagem aberta): ወፀንሰት ፡ ሎቱ", "baixa")

# 42:13
add("42:13", "achado sem troca", "portugues", "", "",
    "ለዓመተ ፡ ዐባር: ዓመተ tem a forma do singular em construto (para o ano de fome); o plural usual do livro é ዓመታተ (45:7, ለሰብዐቱ ፡ ዓመታተ ፡ ዐባር). O português tem os anos. ዓመት também pode ser plural de ዓም; não abri o Leslau para confirmar, e por isso não proponho troca.",
    "Leitura do ge’ez da folha; página e Leslau não abertos.", "baixa")

# 43:20
M43 = "ክብር é honra em todas as outras ocorrências do livro (4:23, 7:34, 31:14, 31:20, 32:23, 35:2, 36:23, 38:1, 50:10), e o verbo é honrar (35:1, 35:2, 35:4); só aqui é glória."
EV43 = "Busca nos 50 arquivos de dados (_r2/b6.md); Leslau não aberto."
add("43:20", "termo", "portugues", "toda a minha glória", "toda a minha honra", M43, EV43, "média")
add("43:20", "termo", "portugues", "de riqueza e de glória", "de riqueza e de honra", M43, EV43, "média")
add("43:20", "nota", "nota", "ክብርየ, ክብረ: glória.", "ክብርየ, ክብረ: honra, como 31:14 e 50:10.", "Acompanha a troca do termo.", EV43, "média")
add("43:20", "título", "nota_titulo", "Glória; riqueza", "Honra; riqueza", "Acompanha a troca do termo.", EV43, "média")

# 47:8
M47 = "ዐስብ é salário em 28:26, e o glossário registra salário pelo contexto de trabalho; aqui também é o pagamento de um trabalho (a ama). Paga é a palavra fixada para ደነስ (41:11, 41:12)."
EV47 = "GLOSSARIO.md, entradas de ዐስብ e de ደነስ; busca nos dados (_r2/busca3.md); sem imagem."
add("47:8", "termo", "portugues", "deu-lhe paga", "deu-lhe salário", M47, EV47, "média")
add("47:8", "nota", "nota", "ዐስብ: paga (Leslau", "ዐስብ: salário, como 28:26 (Leslau", "Acompanha a troca do termo.", EV47, "média")
add("47:8", "nota", "nota", "trazem a paga dela", "trazem o salário dela", "Acompanha a troca do termo.", EV47, "média")
add("47:8", "título", "nota_titulo", "Iyokbet; paga; criou", "Iyokbet; salário; criou", "Acompanha a troca do termo.", EV47, "média")

# 48:9
add("48:9", "colchetes", "portugues", "fazer[-te] cair", "fazer-te cair",
    "ያውድቀ não é forma sem sufixo: o subjuntivo de terceira pessoa seria ያውድቅ. O -ቀ final é ያውድቅ + ከ, com o ከ do sufixo assimilado ao ቅ. O ms. 25 escreve o sufixo por extenso, ያውድቀከ, e os mss. 47 58 têm a forma sem sufixo, ያውድቅ. O editor traduz make you fall sem parênteses, e na linha seguinte põe (you) entre parênteses onde o ge’ez não tem sufixo (ወይትቃወሙ). O te não é acréscimo." + GRAM,
    E48, "alta")
add("48:9", "nota", "nota", "fazer cair (ʾawdaqa p.604/PDF656), sem sufixo de objeto: o te vai entre colchetes.",
    "fazer-te cair (ʾawdaqa p.604/PDF656), com o sufixo de objeto -ከ assimilado ao ቅ final (ያውድቅ + ከ); o ms. 25 escreve ያውድቀከ (CSCO510 p.243/PDF260, aparato de 48:9), e o te vai sem colchetes.",
    "A nota diz que ያውድቀ não tem sufixo; o -ቀ final é o sufixo assimilado (ver a proposta de colchetes).", E48, "alta")
add("48:9", "achado sem troca", "portugues", "", "",
    "ፈርዖን: o português escreve Faron sem artigo dos capítulos 13 a 41 (40:1, Faron sonhou) e o Faron de 43:19 em diante (aqui, na mão do Faron). O ge’ez é igual nos dois casos.",
    "Busca nos 50 arquivos de dados (_r2/busca.md); sem imagem.", "baixa")

# 49:12
add("49:12", "título", "nota_titulo", "Imolação; comerão; e além", "Abater; comerão; e além",
    "O texto diz abatê-la e a nota diz o seu abater; imolação não está no português. O título de 49:1 (imolar) tem o mesmo desencontro, fora da amostra.",
    "Comparação do título com o português atual (_r2/b6.md); sem imagem.", "alta")

# conferência
erros = []
for p in P:
    if p["tipo"] == "achado sem troca":
        continue
    n = regs[p["unidade"]].get(p["campo"], "").count(p["antigo"])
    if n != 1:
        erros.append(f"{p['unidade']} {p['campo']}: {n} ocorrências de {p['antigo']!r}")
for p in P:
    for v in p.values():
        assert "\u2014" not in v
(AQUI / "conferencia.txt").write_text("\n".join(erros) or "todos os antigos ocorrem uma vez\n", encoding="utf-8")

(REV / "propostas-R2.json").write_text(json.dumps(P, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

md = ["# Propostas do revisor 2 (Jubileus 26-50, amostra-2.md)", "",
      f"{len(P)} registros. Cada antigo foi conferido por script (_r2/gerar.py): ocorre uma vez no campo do registro.", ""]
for p in P:
    md.append(f"## {p['unidade']}: {p['tipo']} ({p['campo']}), confiança {p['confianca']}")
    md.append("")
    if p["antigo"]:
        md.append(f"- Antigo: {p['antigo']}")
        md.append(f"- Novo: {p['novo']}")
    md.append(f"- Motivo: {p['motivo']}")
    md.append(f"- Evidência: {p['evidencia']}")
    md.append("")
md += ["## Unidades sem achado", "",
       "26:7, 29:16, 30:1, 31:25, 32:25, 33:11, 34:14, 37:11, 38:19, 39:13, 44:15, 45:7, 46:4, 50:2.", "",
       "Observações que não viraram proposta:",
       "- 26:7: ወባሕቱ está traduzido por porém, sem e; o glossário registra essa convenção para ወባሕቱ no começo da oração (mas, porém, contudo), e ela vale em 6:7, 8:30, 28:5 e 35:6.",
       "- 29:16: ወለዐፂድ, com ለ só no segundo termo do par, está assim no impresso (CSCO510 p.162/PDF179 linha 10, imagem aberta); a transcrição confere.",
       "- 48:9: o impresso tem ይትቀወመከ com ቀ e ወይትቃወሙ com ቃ (CSCO510 p.243/PDF260 linhas 12 e 14, imagem aberta; os mss. 12 20 35 39 42 44 47 48 58 têm -ቃ- no primeiro); a transcrição confere, e os dois portugueses (levantava-se contra, opunham-se) seguem a diferença.",
       "", "## Páginas abertas", "",
       "- CSCO510: p.150/PDF167 (texto e aparato de 27:11); p.155/PDF172 (só para localizar 28:13); p.156/PDF173 (28:13); p.162/PDF179 (29:16); p.217/PDF234 (41:12); p.243/PDF260 (texto e aparato de 48:9).",
       "- CSCO511: p.172/PDF209 (27:11); p.312/PDF349 (48:9).",
       "- Leslau: nenhuma página aberta.",
       "", "## O que não foi conferido", "",
       "- Nas unidades sem proposta que dependa de letra, o ge’ez foi lido pela folha, não pelo impresso: 26:7, 30:1, 31:25, 32:25, 33:11, 34:14, 35:9, 36:14, 37:11, 38:19, 39:13, 40:1, 42:13, 43:20, 44:15, 45:7, 46:4, 47:8, 49:12, 50:2.",
       "- Nenhum verbete do Leslau foi aberto; as páginas de Leslau citadas nas notas não foram reconferidas.",
       "- A grafia dos nomes (38:19, 44:15, 47:8) não foi conferida letra a letra contra o impresso; só a aplicação da regra única à forma da folha.",
       "- A regra gramatical usada em 27:11 e 48:9 (assimilação do ከ do sufixo a ቅ final) vem de memória, sem gramática aberta; a evidência aberta é o aparato (ms. 25 ያውድቀከ; mss. 9 58 sem sufixo nos dois verbos de 27:11) e a tradução do editor.",
       "- As páginas do CSCO511 citadas nas notas das outras unidades não foram abertas.", ""]
txt = "\n".join(md)
assert "\u2014" not in txt
(REV / "propostas-R2.md").write_text(txt, encoding="utf-8")
from collections import Counter
(AQUI / "contagem.txt").write_text(json.dumps(Counter(p["tipo"] for p in P), ensure_ascii=False) + "\n" + json.dumps(Counter(p["confianca"] for p in P), ensure_ascii=False) + "\n", encoding="utf-8")
