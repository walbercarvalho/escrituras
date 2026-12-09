"""Folha de conferência: cada proposta com o ge'ez e o português atual da unidade.
Uso: python -X utf8 folha.py NN  -> folha-NN.md
"""
import json, pathlib, sys
AQUI = pathlib.Path(__file__).parent
TRAB = AQUI.parent.parent
chave = sys.argv[1]; cap = chave[:2]
props = json.loads((AQUI / f"propostas-{chave}.json").read_text(encoding="utf-8"))
regs = {r["unidade"]: r for r in json.loads((TRAB / f"jubileus-{cap}-dados.json").read_text(encoding="utf-8"))["registros"]}
out, vistos = [], set()
for i, p in enumerate(props):
    r = regs.get(p["unidade"], {})
    if p["unidade"] not in vistos:
        vistos.add(p["unidade"])
        out += [f"## {p['unidade']}", "", f"GZ: {r.get('geez','')}", "", f"PT: {r.get('portugues','')}", ""]
    out += [f"**#{i}** {p['frente']} | {p['tipo']} | {p['campo']} | conf. {p['confianca']}",
            f"- antigo: {p['antigo']}", f"- novo: {p['novo']}", f"- motivo: {p['motivo']}", f"- evid.: {p['evidencia']}", ""]
(AQUI / f"folha-{chave}.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(props))
