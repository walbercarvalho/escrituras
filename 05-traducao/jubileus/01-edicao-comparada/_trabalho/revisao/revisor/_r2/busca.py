import json, re, sys
from pathlib import Path
W = Path(__file__).resolve().parents[3]
regs = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    regs += [r for r in json.loads(p.read_text(encoding="utf-8"))["registros"]]
out = []
def sec(t): out.append("\n## " + t)
sec("wabahtu")
for r in regs:
    if "ወባሕቱ" in r["geez"]:
        out.append(f"- {r['unidade']}: {r['portugues'][:260]}")
sec("verbo prefixado terminado em qa/ga")
for r in regs:
    for w in r["geez"].replace("።", " ").split("፡"):
        w = w.strip()
        if re.fullmatch(r"(ወ|ከመ)?[ይያእአንናትታኢ]\S{1,4}[ቀገ]", w):
            out.append(f"- {r['unidade']} {w}: {r['portugues'][:330]}")
sec("tsansat lotu / la")
for r in regs:
    if re.search(r"ፀንሰት ፡ (ሎቱ|ለ)", r["geez"]):
        out.append(f"- {r['unidade']}: {r['portugues'][:260]}")
sec("tqwm")
for r in regs:
    for w in r["geez"].replace("።", " ").split("፡"):
        if "ትቃወ" in w or "ትቀወ" in w or "ተቃወ" in w or "ተቀወ" in w:
            out.append(f"- {r['unidade']} {w.strip()}: {r['portugues'][:300]}")
sec("Faron")
for r in regs:
    for m in re.finditer(r".{0,25}Faron.{0,10}", r["portugues"]):
        out.append(f"- {r['unidade']}: {m.group(0)}")
sec("lamelkan / melkan")
for r in regs:
    if "ምልካን" in r["geez"]:
        out.append(f"- {r['unidade']}: {r['portugues'][:260]}")
sec("campos do registro")
out.append(str(list(regs[30].keys())))
Path(__file__).with_name("busca.md").write_text("\n".join(out) + "\n", encoding="utf-8")
