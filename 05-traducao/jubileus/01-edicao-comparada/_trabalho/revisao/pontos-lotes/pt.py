"""pt.py OUT UNIDADES...: GZ e PT completos."""
import json, pathlib, sys
T = pathlib.Path(__file__).resolve().parents[2]
out = []
for u in sys.argv[2:]:
    c = int(u.split(":")[0]) if u[0].isdigit() else 1
    for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]:
        if r["unidade"] == u: out.append(f"## {u}\nGZ {r['geez']}\nPT {r['portugues']}\nTI {r['nota_titulo']}\n")
pathlib.Path(sys.argv[1]).write_text("\n".join(out), encoding="utf-8")
