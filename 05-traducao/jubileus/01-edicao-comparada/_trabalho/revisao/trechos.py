# Mostra, para cada (versículo, padrão), os trechos do português e da nota que casam.
import json, re
from pathlib import Path
W = Path(__file__).resolve().parent.parent
regs = {}
for p in sorted(W.glob("jubileus-??-dados.json")):
    for r in json.loads(p.read_text(encoding="utf-8"))["registros"]:
        regs[r["unidade"]] = r
CASOS = {
 r"\b[Mm]and(?!ament)\w*": "3:26 3:29 37:3 37:6 37:9 41:14 41:18 42:4 42:6 42:12 42:17 42:19 42:20 42:22 42:25 43:18 43:22 43:24 44:9",
 r"\b[Ee]difica\w*|\b[Ee]dific\w*": "3:5 4:9 14:22 24:23 25:21",
 r"\bpovos\b": "2:31 40:8 42:3 43:23 45:9 48:12",
 r"\b[Aa]rranc\w*|\bdesarraig\w*": "21:22 22:20 24:29 24:30 30:6 30:7 30:10 30:22 31:17 31:20 33:13 33:17 33:19 35:14 36:6 37:6 37:23 41:27 49:9",
 r"\b[Ee]ncontr\w*": "3:3 16:16 21:10 23:4 38:5 41:10",
 r"\bindign\w*": "3:23 5:6 47:12",
 r"\bséculos\b": "1:27 31:13 31:14 31:16 32:21",
 r"\bferas?\b": "34:13 37:18 44:4 50:12",
 r"\b(abat|imol)\w*": "7:30 22:3 49:1 49:12 49:18 49:19",
 r"\bparentela\b": "15:14 25:5",
 r"\bamlaks\b": "8:20 23:1",
}
out = []
for pat, us in CASOS.items():
    out.append(f"\n# {pat}")
    for u in us.split():
        r = regs[u]
        for campo in ("portugues", "nota"):
            for m in re.finditer(pat, r[campo]):
                a = max(0, m.start() - 60); b = m.end() + 60
                out.append(f"- {u} {campo[:4]}: ...{r[campo][a:b]}...")
Path(__file__).with_name("trechos.md").write_text("\n".join(out) + "\n", encoding="utf-8")
