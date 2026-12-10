"""Aplica as decisões F59 a F66 (os 8 pontos do revisor independente) nos dados de Jubileus. Grava aplicadas.json."""
import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]; R = A.parents[5]
docs, ap = {}, []
def reg(u):
    c = int(u.split(":")[0])
    if c not in docs: docs[c] = json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))
    return next(r for r in docs[c]["registros"] if r["unidade"] == u)
def tr(u, campo, a, b, dec):
    r = reg(u); assert r[campo].count(a) == 1, (u, campo, a)
    r[campo] = r[campo].replace(a, b); ap.append({"decisao": dec, "unidade": u, "campo": campo, "antigo": a, "novo": b})
def nota(u, txt, dec):
    r = reg(u); assert txt not in r["nota"]
    novo = r["nota"].rstrip() + " " + txt
    ap.append({"decisao": dec, "unidade": u, "campo": "nota", "antigo": "", "novo": txt}); r["nota"] = novo
# F59 despertou
tr("32:1", "portugues", "E acordou do seu sono", "E despertou do seu sono", "F59")
tr("32:26", "portugues", "E acordou do seu sono", "E despertou do seu sono", "F59")
tr("33:4", "portugues", "e ela acordou e viu", "e ela despertou e viu", "F59")
# F60 mantimento
tr("11:22", "portugues", "grão suficiente", "mantimento suficiente", "F60")
tr("11:22", "nota_titulo", "Grão suficiente", "Mantimento suficiente", "F60")
tr("11:22", "nota", "እክለ ፡ እኩለ: grão suficiente", "እክለ ፡ እኩለ: mantimento suficiente (F60)", "F60")
tr("15:2", "portugues", "primícias do grão", "primícias do mantimento", "F60")
tr("20:9", "portugues", "o teu pão e a tua água", "o teu mantimento e a tua água", "F60")
tr("31:16", "portugues", "o teu alimento", "o teu mantimento", "F60")
tr("31:16", "nota", "እክል: alimento (", "እክል: mantimento, como no resto do livro (F60) (", "F60")
# F61 prostrar-se a
for u, a, b in [("19:6", "prostrou-se diante deles", "prostrou-se a eles"), ("20:8", "nem vos prostreis diante deles", "nem vos prostreis a eles"),
                ("20:9", "prostrai-vos diante dele", "prostrai-vos a ele"), ("26:23", "prostre-se diante de ti", "prostre-se a ti"),
                ("26:24", "prostrem-se diante de ti", "prostrem-se a ti"), ("31:22", "prostrou-se diante dele", "prostrou-se a ele"),
                ("33:23", "prostraram-se diante de Yeshaq e de Rebqa", "prostraram-se a Yeshaq e a Rebqa"),
                ("36:5", "que se prostram diante deles", "que se prostram a eles"), ("43:8", "se prostraram diante dele", "se prostraram a ele")]:
    tr(u, "portugues", a, b, "F61")
tr("31:22", "nota", "ሰገደ: prostrou-se.", "ሰገደ ፡ ሎቱ: prostrou-se a ele; com ለ, prostrar-se a; com ቅድመ, diante de (F61).", "F61")
# F62 Amlak Saday
NS = "አምላከ ፡ ሰዳይ: አምላከ está na forma de construção, que ao pé da letra diria Amlak de Saday; Saday é o nome do próprio Deus (15:3), e o português fica Amlak Saday (F62)."
nota("15:3", NS, "F62"); nota("27:11", NS, "F62")
# F63 Faron sem artigo
for c in range(13, 51):
    reg(f"{c}:1")
    for r in docs[c]["registros"]:
        for campo in ("portugues", "nota", "nota_titulo"):
            v = re.sub(r"\bdo Faron\b", "de Faron", r[campo]); v = re.sub(r"\b[Oo] Faron\b", "Faron", v)
            if v != r[campo]:
                ap.append({"decisao": "F63", "unidade": r["unidade"], "campo": campo, "antigo": r[campo], "novo": v}); r[campo] = v
nota("47:2", "Faron sem artigo, como os outros nomes (F63).", "F63")
# F64 ሞትከ
NM = "እምድኅረ ፡ ሞትከ: depois da tua morte; ሞትከ pode ser também o verbo, depois que morreres, porque as duas formas se escrevem igual, e o sentido é o mesmo (F64). Em 7:27, ሞትኩ só pode ser verbo: depois que eu morrer."
nota("6:38", NM, "F64"); nota("35:9", NM, "F64")
# F65 Arara
nota("9:5", "አራራ: Arara, forma do texto crítico; os mss. 21 e 63 têm አራራት, Ararat, a forma das outras ocorrências do livro (5:28, 7:1, 8:21, 10:15, 10:19), e a tradução do editor mantém Arara (aparato CSCO510 p.58/PDF75; CSCO511 p.57/PDF94). Fica sem identificação (F65).", "F65")
# F66 22:28
tr("22:28", "portugues", "[com] o que [há] em todo o meu coração e [com] o que [há] na minha misericórdia", "o que [está] em todo o meu coração e o que [está] na minha misericórdia", "F66")
nota("22:28", "ዘበኵሉ ፡ ልብየ ፡ ወዘበምሕረትየ: o que [está] em todo o meu coração e o que [está] na minha misericórdia; o ዘ se refere ao filho, como lê o CSCO511 p.134/PDF171. A redação anterior acrescentava [com] antes de cada ዘ, palavra que o ge’ez não tem (F66).", "F66")
for c, d in docs.items():
    (T / f"jubileus-{c:02d}-dados.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
from collections import Counter
print(len(ap), Counter(a["decisao"] for a in ap))
