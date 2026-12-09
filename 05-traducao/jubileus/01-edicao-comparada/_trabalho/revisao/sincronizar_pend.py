"""Tira das pendências as unidades sem [?] e confere proposta/motivo contra os dados. Uso: sincronizar_pend.py 6 15"""
import json, sys, pathlib
T = pathlib.Path(__file__).parent.parent
a, b = int(sys.argv[1]), int(sys.argv[2])
for c in range(a, b + 1):
    dp, pp = T / f"jubileus-{c:02d}-dados.json", T / f"jubileus-{c:02d}-pendencias.json"
    d = {r["unidade"]: r for r in json.loads(dp.read_text(encoding="utf-8"))["registros"]}
    p = json.loads(pp.read_text(encoding="utf-8"))
    fora = [q["unidade"] for q in p if "[?]" not in d[q["unidade"]]["portugues"]]
    p = [q for q in p if q["unidade"] not in fora]
    tem = {q["unidade"] for q in p}
    novas = [u for u, r in d.items() if "[?]" in r["portugues"] and u not in tem]
    for u in novas:
        r = d[u]
        p.append({"material": "Jubileus", "testemunho": "Ge’ez CSCO510", "unidade": u, "original": r["geez"],
                  "proposta": r["portugues"], "motivo": r["nota"], "nota": r["nota_id"]})
    if novas:
        ordem = list(d)
        p.sort(key=lambda q: ordem.index(q["unidade"]))
        print(c, "novas", novas)
    dif = [(q["unidade"], k) for q in p for k, f in (("proposta", "portugues"), ("motivo", "nota"), ("original", "geez")) if q.get(k) != d[q["unidade"]][f]]
    for u, k in dif:
        q = next(x for x in p if x["unidade"] == u)
        q[k] = d[u][{"proposta": "portugues", "motivo": "nota", "original": "geez"}[k]]
    pp.write_text(json.dumps(p, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(c, "retiradas", fora, "atualizados", sorted({k for _, k in dif}), len(dif))
