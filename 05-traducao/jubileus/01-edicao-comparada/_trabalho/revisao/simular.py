"""Simula aceitas.json de um lote sem gravar nada. Uso: simular.py PASTA_DO_LOTE"""
import json, pathlib, sys
L = pathlib.Path(sys.argv[1]); T = pathlib.Path(__file__).parent.parent
ac = json.loads((L / "aceitas.json").read_text(encoding="utf-8"))
aj = {(a["cap"], a["indice"]): a["novo"] for a in ac.get("ajustes", [])}
campos, erros, n = {}, [], 0
for k, idx in ac.items():
    if k in ("ajustes", "recusadas"): continue
    c = k[:2]
    if c not in campos:
        campos[c] = {(r["unidade"], f): r[f] for r in json.loads((T / f"jubileus-{c}-dados.json").read_text(encoding="utf-8"))["registros"] for f in ("portugues", "nota", "nota_titulo")}
    props = json.loads((L / f"propostas-{k}.json").read_text(encoding="utf-8"))
    for i in idx:
        p = props[i]; key = (p["unidade"], p["campo"])
        t = campos[c].get(key)
        if t is None or not p["antigo"] or t.count(p["antigo"]) != 1:
            erros.append(f"{k}#{i} {p['unidade']} {p['campo']}: {0 if t is None or not p['antigo'] else t.count(p['antigo'])}"); continue
        campos[c][key] = t.replace(p["antigo"], aj.get((k, i), p["novo"])); n += 1
print(n, "ok;", "erros:", erros or "nenhum")
