import json, pathlib, re
T = pathlib.Path(__file__).resolve().parents[2]
PREP = r"(?:com|para|a|de|por|sobre|contra|entre|sem|até|diante|após|perante|em|junto|dentre|desde|que|sob|ante|como|nem|do|da|das|dos)"
PT = re.compile(rf"(?<!\[)\b(ele|ela|eles|elas|nós|eu|tu|vós)\b(?!\])")
GZ = re.compile(r"^(?:ወ|እስመ|ከመ|ለ|በ|እም|ዘ|ኀበ)*(?:ውእቱ|ይእቲ|እሙንቱ|እማንቱ|ውእቶሙ|ውእቶን|አነ|አንተ|አንቲ|አንትሙ|አንትን|ንሕነ|ዝንቱ|ዛቲ|እሉ)(?:ኒ|ሂ|ሰ|ኬ)?$")
out = []
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        t = r["portugues"]
        subj = []
        for m in PT.finditer(t):
            antes = t[:m.start()].split()
            prev = antes[-1].lower().strip(",.;:") if antes else ""
            if re.fullmatch(PREP, prev) and prev != "que": continue
            subj.append(m.group(1))
        g = [w for w in r["geez"].replace("።"," ").replace("፡"," ").split() if GZ.search(w)]
        if len(subj) > len(g):
            out.append(f"{r['unidade']} PT={','.join(subj)} GZ={len(g)} | {t}")
(pathlib.Path(__file__).parent / "pron.md").write_text("\n".join(out), encoding="utf-8"); print(len(out))
