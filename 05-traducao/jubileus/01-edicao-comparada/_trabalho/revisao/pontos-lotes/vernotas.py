import json, re, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
regs = {r["unidade"]: r for c in range(1, 51) for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]}
out = []
for a in ap:
    if a["campo"] != "portugues" or a["decisao"] == "F79": continue
    velhas = set(re.findall(r"\w+", a["antigo"].lower())) - set(re.findall(r"\w+", a["novo"].lower()))
    nota = regs[a["unidade"]]["nota"]
    for w in velhas:
        for m in re.finditer(rf"\b{w}\b", nota, re.I):
            out.append(f"{a['unidade']} [{w}] ...{nota[max(0,m.start()-80):m.end()+60]}...")
(A / "vernotas.md").write_text("\n".join(out), encoding="utf-8"); print(len(out))
