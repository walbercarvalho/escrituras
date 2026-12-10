"""Sorteia a amostra do revisor independente (etapa 15 do plano): uma unidade por capítulo, semente fixa 20261210,
e grava amostra.json e as folhas amostra-1.md (capítulos 1-25) e amostra-2.md (26-50) com ge’ez, português, título e nota."""
import json, random, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
T = AQUI.parents[1]
rnd = random.Random(20261210)
am = []
for c in range(1, 51):
    regs = [r for r in json.loads((T / f"jubileus-{c:02d}-dados.json").read_text(encoding="utf-8"))["registros"] if ":" in r["unidade"]]
    am.append(rnd.choice(regs))
(AQUI / "amostra.json").write_text(json.dumps([r["unidade"] for r in am], ensure_ascii=False) + "\n", encoding="utf-8")
for n, parte in ((1, am[:25]), (2, am[25:])):
    out = []
    for r in parte:
        out.append(f"## {r['unidade']}\n\nGZ: {r['geez']}\n\nPT: {r['portugues']}\n\nTÍTULO DA NOTA: {r.get('nota_titulo','')}\n\nNOTA: {r.get('nota','')}\n")
    (AQUI / f"amostra-{n}.md").write_text("\n".join(out), encoding="utf-8")
print(" ".join(r["unidade"] for r in am))
