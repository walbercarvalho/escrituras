"""ሥርዓት/ሥርዐት: ordenação, como o glossário (1:5, 1:10, 1:14), também nas 7 unidades que tinham ordenança. Acrescenta a aplicadas.json."""
import json, re, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
U = ["32:11", "33:16", "33:19", "45:12", "48:8", "49:8", "49:22"]
for c in sorted({int(u.split(":")[0]) for u in U}):
    f = T / f"jubileus-{c:02d}-dados.json"; d = json.loads(f.read_text(encoding="utf-8"))
    for r in d["registros"]:
        if r["unidade"] not in U: continue
        assert re.search(r"ሥርዐ|ሥርዓ", r["geez"]), r["unidade"]
        for campo in ("portugues", "nota_titulo", "nota"):
            v = r[campo].replace("ordenança", "ordenação").replace("Ordenança", "Ordenação")
            if v != r[campo]:
                ap.append({"decisao": "glossário", "unidade": r["unidade"], "campo": campo, "antigo": r[campo], "novo": v}); r[campo] = v
        if r["unidade"] == "48:8": pass
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(A / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(sum(1 for a in ap if a["decisao"] == "glossário" and a["unidade"] in U))
