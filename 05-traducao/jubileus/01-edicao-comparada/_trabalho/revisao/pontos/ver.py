import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
US = "32:1 32:26 33:4 11:22 15:2 20:9 31:16 19:6 20:8 26:23 26:24 31:22 33:23 36:5 43:8 15:3 27:11 6:38 35:9 9:5 22:28".split()
K = re.compile(r"acord|despert|grão|pão|alimento|mantimento|prostr|diante|Saday|morte|Arara|filho|com o que|ሰገ|ነቅ|እክ")
out = []
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        if r["unidade"] in US:
            frases = [s for s in re.split(r"(?<=\.) ", r["nota"]) if K.search(s)]
            out.append(f"## {r['unidade']}\nTIT: {r['nota_titulo']}\nNOTA: " + " || ".join(frases))
        for campo in ("portugues", "nota", "nota_titulo"):
            for m in re.finditer(r".{0,25}\b(?:[Dd]o|[Oo]|[Aa]o|[Nn]o|[Pp]elo) Faron\b.{0,15}", r[campo]):
                out.append(f"FARON {r['unidade']} {campo}: {m.group(0)}")
(A / "ver.md").write_text("\n".join(out), encoding="utf-8")
