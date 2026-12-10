import json, re
from pathlib import Path
W = Path(__file__).resolve().parents[3]
regs = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    regs += json.loads(p.read_text(encoding="utf-8"))["registros"]
out = []
pats = ["ግከ", "ቅከ", "ግኩ", "ቅኩ", "ግክሙ", "ቅክሙ", "ግኪ", "ቅኪ", "ክከ", "ክኩ"]
for r in regs:
    for w in r["geez"].replace("።", " ").split("፡"):
        w = w.strip()
        for p in pats:
            if p in w:
                out.append(f"- {r['unidade']} {w} [{p}]: {r['portugues'][:200]}")
out.append("\n## palavras terminadas em qa/ga/qu/gu/ka com pt contendo te/ti/tu (verbos candidatos)")
for r in regs:
    for w in r["geez"].replace("።", " ").split("፡"):
        w = w.strip()
        if re.fullmatch(r"(ወ)?(ኢ)?\S{2,5}[ቀገ]", w) and not re.search(r"(ፈለገ|አዕረገ|ዐርገ|ኀደገ|ወድቀ|ጸድቀ|ሐቀ|ሰገ)$", w):
            out.append(f"- {r['unidade']} {w}: {r['portugues'][:160]}")
Path(__file__).with_name("busca2.md").write_text("\n".join(out) + "\n", encoding="utf-8")
