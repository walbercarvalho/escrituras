import json, pathlib
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
regs = {r["unidade"]: r for c in range(1, 51) for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]}
ps = json.loads((A / "pron-propostas.json").read_text(encoding="utf-8"))
out = []; ruins = 0
for p in ps:
    pt = regs[p["unidade"]]["portugues"]; k = pt.count(p["antigo"])
    if k != 1: ruins += 1
    out.append(f"{p['unidade']} {p['tipo'][0]} | {p['antigo']} => {p['novo']}" + ("" if k == 1 else f"  !!{k}"))
(A / "verpron.md").write_text("\n".join(out), encoding="utf-8"); print(len(ps), ruins)
