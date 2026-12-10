import json, re, pathlib, collections
A = pathlib.Path(__file__).resolve().parent
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
c = collections.Counter(); us = []
for a in ap:
    if a["decisao"] != "F79": continue
    us.append(a["unidade"] + ("/T" if a["campo"] == "nota_titulo" else ""))
    c.update(re.findall(r"\b[Mm]and\w*", a["novo"]))
print(" ".join(us)); print(c.most_common())
