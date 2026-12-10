import json, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8")); docs = {}
def reg(u):
    c = int(u.split(":")[0])
    if c not in docs: docs[c] = json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))
    return next(r for r in docs[c]["registros"] if r["unidade"] == u)
def tr(u, campo, a, b, dec):
    r = reg(u); assert r[campo].count(a) == 1, (u, a); r[campo] = r[campo].replace(a, b)
    ap.append({"decisao": dec, "unidade": u, "campo": campo, "antigo": a, "novo": b})
tr("10:16", "nota_titulo", "Dez e nove jubileus", "Dezenove jubileus", "F69")
tr("36:3", "nota_titulo", "o que lhe disse", "o que lhe contou", "F80")
r = reg("10:16"); n = r["nota"]
import re; m = re.findall(r"[^.]*(?:dez e nove|ዐሠርቱ|ዓሥሩ|ተስዓ|ትስዕ)[^.]*\.", n)
for c, d in docs.items():
    (T / f"jubileus-{c:02d}-dados.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "tit.md").write_text("\n".join(m) + "\n\nPT " + r["portugues"], encoding="utf-8"); print(len(ap))
