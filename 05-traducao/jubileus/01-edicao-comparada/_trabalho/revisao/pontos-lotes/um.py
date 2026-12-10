import json, pathlib, re
T = pathlib.Path(__file__).resolve().parents[2]
out = []
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        ws = r["geez"].replace("።"," ").replace("፡"," ").split()
        for i, w in enumerate(ws):
            if re.fullmatch(r"(?:ዘ|በ)?አሐዱ", w) and i > 0 and re.search(r"ዓመት|ዓም|ሱባዔ|ኢዮቤል|ወርኅ|ዕለት", " ".join(ws[max(0,i-1):i+2])):
                m = re.findall(r"(?:no |do |da |na )?(?:ano|semana|jubileu|mês|dia)s? (?:um|primeir\w+)|primeir\w+ (?:ano|semana|jubileu|mês|dia)|(?:ano|semana) um", r["portugues"])
                out.append(f"{r['unidade']} | {' '.join(ws[max(0,i-2):i+2])} | {' / '.join(m)}")
pathlib.Path(__file__).with_name("um.md").write_text("\n".join(out), encoding="utf-8"); print(len(out))
