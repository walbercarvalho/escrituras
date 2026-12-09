# Escreve em mostrar.md o ge'ez e o português dos versículos pedidos.
import json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent
regs = {}
for p in sorted(W.glob("jubileus-??-dados.json")):
    for r in json.loads(p.read_text(encoding="utf-8"))["registros"]:
        regs[r["unidade"]] = r
out = []
for u in sys.argv[1:]:
    r = regs[u]
    out.append(f"## {u}\n{r['geez']}\n\n{r['portugues']}\n")
Path(__file__).with_name("mostrar.md").write_text("\n".join(out), encoding="utf-8")
