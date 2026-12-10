"""F82: አሐዱ nas datas = um. Acrescenta a aplicadas.json."""
import json, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8")); docs = {}
def reg(u):
    c = int(u.split(":")[0])
    if c not in docs: docs[c] = json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))
    return next(r for r in docs[c]["registros"] if r["unidade"] == u)
def tr(u, campo, a, b):
    r = reg(u); assert r[campo].count(a) == 1, (u, a); r[campo] = r[campo].replace(a, b)
    ap.append({"decisao": "F82", "unidade": u, "campo": campo, "antigo": a, "novo": b})
NU = "አሐዱ: um, cardinal, como no ano um de 10:18 e 24:1; ቀዳሚ é primeiro (F82)."
for u, a, b in [("4:27", "no primeiro ano daquele ano[?]", "no ano um daquele ano[?]"),
                ("8:10", "no primeiro ano da primeira semana", "no primeiro ano da semana um"),
                ("13:8", "no primeiro ano da sétima semana", "no ano um da sétima semana"),
                ("19:1", "E no primeiro ano da primeira semana", "E no ano um da primeira semana"),
                ("32:33", "no primeiro ano da sexta semana", "no ano um da sexta semana")]:
    tr(u, "portugues", a, b); r = reg(u); r["nota"] = r["nota"].rstrip() + " " + NU
    ap.append({"decisao": "F82", "unidade": u, "campo": "nota", "antigo": "", "novo": NU})
for c, d in docs.items():
    (T / f"jubileus-{c:02d}-dados.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print(len(ap))
