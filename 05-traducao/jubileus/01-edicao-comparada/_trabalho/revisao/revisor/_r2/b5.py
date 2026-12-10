import json, re
from pathlib import Path
W = Path(__file__).resolve().parents[3]
out = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    for r in json.loads(p.read_text(encoding="utf-8"))["registros"]:
        if re.search(r"ወለደት.*ወጸውዐ ፡ ስሞ", r["geez"]):
            out.append(f"- {r['unidade']}: " + " | ".join(m.group(0) for m in re.finditer(r".{0,30}chamou.{0,25}", r["portugues"])))
Path(__file__).with_name("b5.md").write_text("\n".join(out) + "\n", encoding="utf-8")
