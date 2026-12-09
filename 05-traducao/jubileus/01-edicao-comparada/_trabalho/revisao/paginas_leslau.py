import json, re, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent
alvos = sys.argv[1:]
out = []
for p in sorted(W.glob("jubileus-??-consultas.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    if isinstance(d, dict): d = next((x for x in d.values() if isinstance(x, list)), [])
    for c in d:
        if not isinstance(c, dict): continue
        v = c.get("verbete", "")
        if any(a in v for a in alvos):
            out.append(f"{p.name[9:11]} | {v} | p.{c.get('pagina_impressa')}/PDF{c.get('pagina_pdf')} | {c.get('uso')}")
(Path(__file__).resolve().parent / "paginas-leslau.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
