import json, pathlib, sys
A = pathlib.Path(__file__).parent
out = []
for n in (1, 2):
    for i, p in enumerate(json.loads((A / f"propostas-R{n}.json").read_text(encoding="utf-8"))):
        out.append(f"R{n} #{i} {p['unidade']} {p['tipo']} {p['campo']} {p['confianca']} | {p['antigo'][:50]}")
(A / "_lista.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
