"""Junta propostas-NN-A.json e propostas-NN-C.json em propostas-NN.json, na ordem das unidades
(A antes de C na mesma unidade), e simula a aplicação em sequência para achar choques.
Uso: python -X utf8 juntar.py PASTA_DO_LOTE NN
"""
import json, pathlib, sys
pasta, cap = pathlib.Path(sys.argv[1]), sys.argv[2]
TRAB = pathlib.Path(__file__).parent.parent
regs = json.loads((TRAB / f"jubileus-{cap}-dados.json").read_text(encoding="utf-8"))["registros"]
ordem = {r["unidade"]: i for i, r in enumerate(regs)}
props = []
for f in ("A", "C"):
    p = pasta / f"propostas-{cap}-{f}.json"
    if p.exists():
        props += json.loads(p.read_text(encoding="utf-8"))
props.sort(key=lambda q: ordem.get(q["unidade"], 9999))
(pasta / f"propostas-{cap}.json").write_text(json.dumps(props, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
campos = {(r["unidade"], c): r[c] for r in regs for c in ("portugues", "nota")}
choques = []
for i, q in enumerate(props):
    if not q.get("antigo"):
        continue
    k = (q["unidade"], q["campo"])
    if k not in campos:
        choques.append(f"#{i} {q['unidade']}: unidade ou campo inexistente"); continue
    n = campos[k].count(q["antigo"])
    if n != 1:
        choques.append(f"#{i} {q['unidade']} {q['campo']} {q['frente']}: antigo ocorre {n} vezes")
        continue
    campos[k] = campos[k].replace(q["antigo"], q["novo"])
print(cap, len(props), "propostas;", "choques:", choques or "nenhum")
