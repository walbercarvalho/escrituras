"""F70: pronome sujeito sem par no ge'ez. Aplica pron-propostas.json (subagente), com os ajustes da conferência. Acrescenta a aplicadas.json."""
import json, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8")); docs = {}
def reg(u):
    c = int(u.split(":")[0])
    if c not in docs: docs[c] = json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))
    return next(r for r in docs[c]["registros"] if r["unidade"] == u)
AJ = {("7:27", "depois que eu morrer"): "depois que [eu] morrer",
      ("15:9", "para que eu seja para ti"): "para que [eu] seja para ti",
      ("22:27", "[para que] eu a herde"): "[para que eu] a herde",
      ("22:27", "para que eu estabeleça"): "para que [eu] estabeleça",
      ("8:7", "ela lhe deu à luz"): "deu-lhe à luz"}
ps = json.loads((A / "pron-propostas.json").read_text(encoding="utf-8"))
ps += [{"unidade": u, "antigo": a, "novo": a.replace("e chamou", "e [ele] chamou")} for u, a in
       [("4:14", "; e chamou seu nome Malalel"), ("4:15", "; e chamou seu nome Yared"), ("4:20", ", e chamou seu nome Matusala"), ("4:28", "; e chamou seu nome Noh")]]
usados = set()
for p in ps:
    k = (p["unidade"], p["antigo"]); novo = AJ.get(k, p["novo"]); usados.add(k)
    r = reg(p["unidade"]); assert r["portugues"].count(p["antigo"]) == 1, k
    r["portugues"] = r["portugues"].replace(p["antigo"], novo)
    ap.append({"decisao": "F70", "unidade": p["unidade"], "campo": "portugues", "antigo": p["antigo"], "novo": novo})
assert set(AJ) <= usados
for c, d in docs.items():
    (T / f"jubileus-{c:02d}-dados.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print(len(ps), len(ap))
