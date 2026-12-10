import json, pathlib, re, collections
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
V = re.compile(r"^(?:ወ|ከመ|ዘ|እስመ|ኢ|ወኢ|ወዘ|ወከመ|ዘኢ|ለ)*(?:ነገረ|ነገሩ|ነገርኩ|ነገርከ|ነገርኪ|ነገርክሙ|ነገርነ|ነገራ|ነገሮ|ነገሮሙ|ነገረኒ|ነገረቶ|ነገረት|ነገርዎ|ነገርዎሙ|ይነግር|እነግር|ትነግር|ንነግር|ይነግሩ|ትነግሩ|ይንግር|ንግር|እንግር|ትንግር|ይንግሩ|ትንግሩ|ንግሮ|ንግሮሙ|ንግርዎ|ይነግሮ|ይነግሮሙ|ትንግሮሙ|እነግረከ|እነግረክሙ|ያየድዕ)")
N = re.compile(r"^(?:ወ|በ|ለ|እም|ዘ|ከመ|በእንተ)*(?:ነገር|ነገረ|ነገሮ|ነገራ|ነገሮሙ|ነገርየ|ነገርከ|ነገራት)$")
pt = collections.Counter(); out=[]
for c in range(1, 51):
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        ws = r["geez"].replace("።"," ").replace("፡"," ").split()
        v = [w for w in ws if V.search(w) and "ያየድዕ" not in w]
        if v:
            words = re.findall(r"\b(?:cont\w+|relat\w+|diss\w+|diz\w*|anunci\w+|falou|fal\w+|declar\w+|narr\w+)\b", r["portugues"])
            out.append(f"{r['unidade']} V={' '.join(v)} PT={' '.join(words)}")
            pt.update(w[:5] for w in words)
(A / "negara.md").write_text("\n".join(out), encoding="utf-8")
print(len(out), pt.most_common(12))
