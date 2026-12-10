"""Ocorrências por padrão ge'ez (ou português) para os pontos dos lotes. Grava busca.md."""
import json, pathlib, re
A = pathlib.Path(__file__).resolve().parent; T = A.parents[1]
regs = [r for c in range(1, 51) for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]]
PRON = "(?:አንተ|አንቲ|አንትሙ|አንትን|አነ|ንሕነ|ውእቱ|ይእቲ|እሙንቱ|እማንቱ|ዝንቱ|ዛቲ|ዘ)"
G = {
 "pronome-ኒ/ሂ": rf"^ወ?{PRON}(?:ኒ|ሂ)$",
 "ይእዜኒ": r"^ወ?ይእዜ(?:ኒ|ሂ)$",
 "እመኒ/እመሂ": r"^ወ?(?:ለ)?እመ(?:ኒ|ሂ)$",
 "-ኬ": r"..ኬ$",
 "teens": r"^ወ?(?:ዐሠርቱ|ዐሠርተ|ዓሠርቱ|ዓሠርተ|ዐሥርቱ|ዐሥርተ|ዐሡሩ|ዐሡር)$",
 "ካልእ": r"^ወ?(?:ለ)?ካል[እኡኦኣኢኤ]",
 "ክረምት": r"ክረምት",
 "እመቦ": r"^ወ?እመቦ$",
 "እምቅድመ+ገጸ": r"^ወ?እምቅድመ$",
 "አዕሩግ": r"አዕሩግ|ሊቃናት",
}
out = []
for k, pat in G.items():
    out.append(f"# {k}")
    for r in regs:
        ws = r["geez"].replace("።", " ").replace("፡", " ").split()
        for i, w in enumerate(ws):
            if re.search(pat, w) and (k != "እምቅድመ+ገጸ" or (i + 1 < len(ws) and ws[i + 1].startswith("ገጸ"))) and (k != "-ኬ" or w not in ("ኬ",)):
                out.append(f"- {r['unidade']} [{w}] {' '.join(ws[max(0,i-2):i+4])}\n   PT {r['portugues'][:260]}")
for k, pat in {"profan": r"profan", "estacte": r"estacte"}.items():
    out.append(f"# PT {k}")
    out += [f"- {r['unidade']} {m.group(0)}" for r in regs for m in re.finditer(r".{0,40}" + pat + r".{0,30}", r["portugues"])]
(A / "busca.md").write_text("\n".join(out), encoding="utf-8")
