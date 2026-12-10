"""Ajusta as notas que citavam o português anterior às decisões F67 a F81 (vernotas.md, notas79.md). Acrescenta a aplicadas.json."""
import json, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
docs = {}
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
def reg(u):
    c = int(u.split(":")[0])
    if c not in docs: docs[c] = json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))
    return next(r for r in docs[c]["registros"] if r["unidade"] == u)
def tr(u, campo, a, b, dec):
    r = reg(u); assert r[campo].count(a) == 1, (u, campo, a, r[campo].count(a))
    r[campo] = r[campo].replace(a, b).replace("  ", " ").rstrip(); ap.append({"decisao": dec, "unidade": u, "campo": campo, "antigo": a, "novo": b})
N = "nota"
tr("42:10", N, " -ኬ de አምከንክሙኒኬ e de ላዕሌየኬ: pois, como no resto do livro (F68); o português tinha então.", "", "F68")
tr("42:10", N, "-ኬ: então, partícula", "-ኬ: pois (F68), partícula", "F68")
tr("1:1", N, "dia dezesseis.", "décimo sexto [dia] (F69).", "F69")
tr("3:17", N, "Dez e sete mantém o numeral composto;", "Décimo sétimo [dia]: o ordinal ዐሡሩ ፡ ወሰቡዑ, dez e sete ao pé da letra, na forma portuguesa (F69);", "F69")
tr("5:23", N, "Números dez e seis, dez e sete, literais.", "Décimo sexto e décimo sétimo [dia], literal dez e seis, dez e sete, na forma portuguesa (F69).", "F69")
tr("5:26", N, "ዐሠርተ ፡ ወኃምስተ, dez e cinco, literal.", "ዐሠርተ ፡ ወኃምስተ, quinze, literal dez e cinco (F69).", "F69")
tr("5:31", N, "o impresso tem dez e sete e foi seguido", "o impresso tem dez e sete, décimo sétimo (F69), e foi seguido", "F69")
tr("6:29", N, "ዓሥሩ ፡ ወሠላስ, dez e três, literal.", "ዓሥሩ ፡ ወሠላስ, treze, literal dez e três (F69).", "F69")
tr("10:21", N, "Palavra pulada: dez e três estádios.", "Palavra pulada: treze estádios, literal dez e três (F69).", "F69")
tr("32:4", N, "ዐሡሩ: dia quinze, forma do impresso.", "ዐሡሩ: décimo quinto [dia] (F69), forma do impresso.", "F69")
tr("32:4", N, "no dia quinze.", "no décimo quinto [dia].", "F69")
tr("32:33", N, "ዐሡሩ ፡ ወአሚሩ: onze, literal o décimo e o primeiro [dia]", "ዐሡሩ ፡ ወአሚሩ: décimo primeiro [dia], literal o décimo e o primeiro (F69)", "F69")
tr("23:16", N, "os seus pais e os seus anciãos", "os seus pais e os seus velhos", "F75")
tr("42:11", N, "ደወየ: adoeça", "ደወየ: adoecer", "F76")
tr("42:11", N, "ፈፀነ: fique febril", "ፈፀነ: ficar febril", "F76")
tr("41:26", N, "e ele afastará a ira e o flagelo", "e [ele] remitirá a ira e o flagelo", "F78")
tr("36:3", "portugues", "tudo quanto Egziabher lhe contou que faria", "tudo quanto Egziabher contou que faria", "F80")
tr("36:3", N, " ነገሮ: lhe contou; o sufixo -o é objeto, que o português tinha deixado cair (F80).", "", "F80")
tr("36:3", N, "ነገሮ: disse, com sufixo", "ነገሮ: contou (F80), com sufixo", "F80")
tr("49:22", N, "ትንግሮሙ: que lhes digas", "ትንግሮሙ: que lhes contes (F80)", "F80")
tr("6:20", N, "(ordena ... que guardem)", "(manda ... que guardem)", "F79")
tr("6:32", N, "(ordena ... que guardem)", "(manda ... que guardem)", "F79")
tr("6:38", N, "ordenar, dar testemunho, repetido", "mandar, dar testemunho, repetido", "F79")
tr("25:5", N, "o que me ordenou, literal", "o que me mandou, literal", "F79")
tr("49:14", N, "እዙዝ: ordenado (Leslau", "እዙዝ: mandado (Leslau", "F79")
tr("49:15", N, "em tudo como foi ordenado", "em tudo como foi mandado", "F79")
tr("50:11", N, "como te foi ordenado", "como te foi mandado", "F79")
for c, d in docs.items():
    (T / f"jubileus-{c:02d}-dados.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(ap))
