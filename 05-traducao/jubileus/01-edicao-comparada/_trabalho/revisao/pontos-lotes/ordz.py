import json, re, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]; R = A.parents[5]
out = []
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        for campo in ("portugues", "nota_titulo", "nota"):
            for m in re.finditer(r"[Oo]rdenanç\w*", r[campo]):
                out.append(f"{r['unidade']} {campo} | {r[campo][max(0,m.start()-90):m.end()+60]}")
        if re.search(r"[Oo]rdenanç", r["portugues"]):
            out.append("   GZ " + " ".join(re.findall(r"\S*(?:ሥርዐ|ሥርዓ|ሠርዐ|ሥሩዕ|ትእዛ|ሕግ|ኵነኔ)\S*", r["geez"])))
g = (R / "GLOSSARIO.md").read_text(encoding="utf-8")
for l in g.splitlines():
    if "ሥርዓት" in l and ("ordena" in l): out.append("GLOS " + l[:400])
(A / "ordz.md").write_text("\n".join(out), encoding="utf-8"); print(len(out))
