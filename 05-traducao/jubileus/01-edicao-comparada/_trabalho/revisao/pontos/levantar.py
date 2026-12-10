"""Levanta as ocorrências dos 8 pontos deixados para Walber pelo revisor independente. Grava levantamento.md."""
import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent
T = A.parents[1]
regs = [r for c in range(1, 51) for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]]
def pal(r): return r["geez"].replace("።", " ").replace("፡", " ").split()
PONTOS = {
    "1 ነቅሀ": lambda w: re.match(r"^(ወ)?(ነቅ|ይነቅ|ትነቅ|እነቅ|ንነቅ|ተነሥአ_)", w) and "ህ" in w or "ቅሀ" in w or "ቅሁ" in w,
    "2 እክል": lambda w: "እክል" in w,
    "3 ሰገደ": lambda w: re.search(r"ሰገ|ሰግ|ስግ", w),
    "4 ሰዳይ": lambda w: "ሰዳ" in w or "ሳዳ" in w or "ሰደይ" in w,
    "5 ፈርዖን": lambda w: "ፈርዖ" in w or "ፈርኦ" in w,
}
out = []
for k, f in PONTOS.items():
    out.append(f"# {k}\n")
    for r in regs:
        ws = pal(r)
        hit = [(i, w) for i, w in enumerate(ws) if f(w)]
        if hit:
            ctx = [" ".join(ws[max(0, i - 3): i + 4]) for i, _ in hit]
            out.append(f"- {r['unidade']}: GZ {' | '.join(ctx)}\n  PT {r['portugues'][:400]}\n")
for u in ("6:38", "35:9", "9:5", "22:28", "7:27"):
    r = next(x for x in regs if x["unidade"] == u)
    out.append(f"# {u}\nGZ {r['geez']}\nPT {r['portugues']}\nNOTA {r['nota']}\n")
(A / "levantamento.md").write_text("\n".join(out), encoding="utf-8")
