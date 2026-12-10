import json, re
from pathlib import Path
W = Path(__file__).resolve().parents[3]
regs = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    regs += json.loads(p.read_text(encoding="utf-8"))["registros"]
out = []
for r in regs:
    if r["unidade"] in ("11:2", "37:15", "15:3", "15:4", "43:19", "43:21", "35:15", "47:7", "38:18", "28:26"):
        out.append(f"## {r['unidade']}\n{r['geez']}\n{r['portugues']}\n")
out.append("## amata abar / amatata")
for r in regs:
    if re.search(r"ዓመተ ፡ ዐባር|ዓመታተ ፡ ዐባር|ለዓመተ", r["geez"]):
        out.append(f"- {r['unidade']}: {r['portugues'][:250]}")
Path(__file__).with_name("busca4.md").write_text("\n".join(out) + "\n", encoding="utf-8")
