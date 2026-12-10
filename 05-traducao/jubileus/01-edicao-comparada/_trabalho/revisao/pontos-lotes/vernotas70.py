import json, re, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
ap = json.loads((A / "aplicadas.json").read_text(encoding="utf-8"))
regs = {r["unidade"]: r for c in range(1, 51) for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]}
out = []
for a in ap:
    if a["decisao"] != "F70": continue
    n = regs[a["unidade"]]["nota"]; t = regs[a["unidade"]]["nota_titulo"]
    core = a["antigo"].strip(" ,;.")
    if core.lower() in n.lower() or core.lower() in t.lower():
        i = n.lower().find(core.lower()); out.append(f"{a['unidade']} [{core}] ...{n[max(0,i-60):i+len(core)+60]}")
    for pr in re.findall(r"\b(eu|tu|ele|ela|nós|vós|eles|elas)\b", a["antigo"]):
        w = [x for x in a["antigo"].split() if x not in (pr,)]
        frag = " ".join(w).strip(" ,;.")
        if re.search(rf"\b{pr}\b[^.;]{{0,15}}(?:sem par|não está|acrescent|sujeito)", n): out.append(f"{a['unidade']} SUJ ...{n[:0]}{re.search(rf'.{{0,60}}\b{pr}\b[^.;]{{0,60}}(?:sem par|não está|acrescent|sujeito).{{0,40}}', n).group(0)}")
(A / "vernotas70.md").write_text("\n".join(out), encoding="utf-8"); print(len(out))
