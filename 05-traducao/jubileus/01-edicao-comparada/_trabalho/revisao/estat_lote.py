"""Números de um lote aplicado. Uso: estat_lote.py PASTA C1 C2"""
import json, sys, pathlib, collections, subprocess
L = pathlib.Path(sys.argv[1]); a, b = int(sys.argv[2]), int(sys.argv[3]); T = pathlib.Path(__file__).parent.parent
ap = json.loads((L / "aplicadas.json").read_text(encoding="utf-8"))
props = sum(len(json.loads(p.read_text(encoding="utf-8"))) for p in L.glob("propostas-*.json"))
print("propostas", props, "aplicadas", len(ap), collections.Counter(x["campo"] for x in ap))
print(collections.Counter(x["tipo"] for x in ap).most_common())
for c in range(a, b + 1):
    d = json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"]
    mud = {x["unidade"] for x in ap if x["campo"] == "portugues" and x["cap"].startswith(f"{c:02d}")}
    print(c, "unidades", len(d), "pt mudado", len(mud))
