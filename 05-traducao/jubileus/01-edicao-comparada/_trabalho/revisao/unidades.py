"""Mostra unidades (ge'ez, português, nota) num arquivo. Uso: unidades.py SAIDA 13:6 13:14 ..."""
import json, sys, pathlib
T = pathlib.Path(__file__).parent.parent
out = []
for u in sys.argv[2:]:
    c = int(u.split(":")[0])
    r = next(x for x in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"] if x["unidade"] == u)
    out += [f"## {u}", "GZ: " + r["geez"], "PT: " + r["portugues"], "NOTA: " + r["nota"], ""]
pathlib.Path(sys.argv[1]).write_text("\n".join(out), encoding="utf-8")
