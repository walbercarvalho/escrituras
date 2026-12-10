import json, re, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
regs = {r["unidade"]: r for c in range(1, 51) for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]}
PR = {"eu","tu","ele","ela","nós","vós","eles","elas","e","de","a","o","que","do","da","no","os","as","seu","sua","para","com","me","lhe","dia"}
out = []
for a in ap:
    if a["campo"] != "portugues": continue
    velhas = set(re.findall(r"\w+", a["antigo"].lower())) - set(re.findall(r"\w+", a["novo"].lower())) - PR
    t = regs[a["unidade"]]["nota_titulo"]
    for w in velhas:
        if re.search(rf"\b{w}\b", t, re.I): out.append(f"{a['unidade']} [{w}] {t}")
bad = [u for u, r in regs.items() for k in ("portugues","nota","nota_titulo") if "—" in r[k] or "  " in r[k]]
(A / "vertit.md").write_text("\n".join(out + ["--"] + bad), encoding="utf-8"); print(len(out), bad)
