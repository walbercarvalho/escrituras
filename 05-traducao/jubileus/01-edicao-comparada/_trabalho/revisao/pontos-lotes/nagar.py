import json, pathlib, re, collections
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
N = re.compile(r"^(?:ወ|በ|ለ|እም|ዘ|ከመ)*(?:ነገር|ነገራት|ነገርየ|ነገርከ|ነገሮሙ)$")
c2 = collections.Counter(); out=[]
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        ws = r["geez"].replace("።"," ").replace("፡"," ").split()
        n = [w for w in ws if N.search(w)]
        if n:
            words = re.findall(r"\b(?:palavras?|relatos?|coisas?|assuntos?|hist\w+|fala)\b", r["portugues"])
            out.append(f"{r['unidade']} N={' '.join(n)} PT={' '.join(words)}"); c2.update(words)
(A / "nagar.md").write_text("\n".join(out), encoding="utf-8"); print(len(out), c2.most_common())
