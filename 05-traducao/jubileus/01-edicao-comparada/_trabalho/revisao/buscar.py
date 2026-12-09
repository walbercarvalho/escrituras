# Lista versículos cujo ge'ez contém alguma das sequências dadas (escreve buscar.md).
import json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent
out = []
for p in sorted(W.glob("jubileus-??-dados.json")):
    for r in json.loads(p.read_text(encoding="utf-8"))["registros"]:
        hit = [s for s in sys.argv[1:] if s in r["geez"]]
        if hit:
            out.append(f"- {r['unidade']} [{' '.join(hit)}]: {r['portugues'][:220]}")
Path(__file__).with_name("buscar.md").write_text("\n".join(out) + "\n", encoding="utf-8")
