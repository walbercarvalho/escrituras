"""Notas que citavam o português anterior à F70. Acrescenta a aplicadas.json."""
import json, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8")); docs = {}
def reg(u):
    c = int(u.split(":")[0])
    if c not in docs: docs[c] = json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))
    return next(r for r in docs[c]["registros"] if r["unidade"] == u)
def tr(u, campo, a, b):
    r = reg(u); assert r[campo].count(a) == 1, (u, a); r[campo] = r[campo].replace(a, b)
    ap.append({"decisao": "F70", "unidade": u, "campo": campo, "antigo": a, "novo": b})
tr("1:12", "portugues", "para que lhes dê testemunho", "para que [eu] lhes dê testemunho")
tr("1:12", "nota", "O eu de para que eu lhes dê testemunho foi mantido;", "O eu de para que [eu] lhes dê testemunho fica entre colchetes, porque o ge’ez não tem o pronome (F70);")
tr("1:15", "nota", "Ficou para que eu me encontre com eles", "Ficou para que me encontre com eles")
tr("12:25", "nota", "antes de pois ela cessou", "antes de pois cessou")
tr("27:6", "nota", "o sentido pede se eu o abandonar", "o sentido pede se o abandonar")
for c, d in docs.items():
    (T / f"jubileus-{c:02d}-dados.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print(len(ap))
