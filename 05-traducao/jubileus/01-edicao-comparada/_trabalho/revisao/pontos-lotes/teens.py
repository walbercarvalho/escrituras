import json, pathlib, re
T = pathlib.Path(__file__).resolve().parents[2]
PT = re.compile(r"(?:[\w\[\]]+ ){0,3}(?:dez e \w+|\w+ e dez\b|onze|doze|treze|catorze|quatorze|quinze|dezesseis|dezessete|dezoito|dezenove|décimo(?: \w+)?|dez)\b(?: [\w\[\]]+){0,2}", re.I)
GZ = re.compile(r"ዐሠር|ዓሠር|ዐሥር|ዓሥር|ዐሡር|ዓሡር|ዐሥሩ|ዐሠሩ")
out = []
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        ws = r["geez"].replace("።"," ").replace("፡"," ").split()
        g = [" ".join(ws[i:i+3]) for i, w in enumerate(ws) if GZ.search(w)]
        p = [m.group(0) for m in PT.finditer(r["portugues"])]
        if g or p: out.append(f"{r['unidade']} | {' / '.join(g)} | {' / '.join(p)}")
(pathlib.Path(__file__).parent / "teens.md").write_text("\n".join(out), encoding="utf-8"); print(len(out))
