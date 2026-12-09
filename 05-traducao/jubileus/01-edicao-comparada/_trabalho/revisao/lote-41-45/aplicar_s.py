"""Aplica propostas-NN-S.json (achados da sessão, depois de aplicar_lote.py). Para sem gravar se um trecho não for único."""
import json, pathlib
AQUI = pathlib.Path(__file__).parent
TRAB = AQUI.parent.parent
ap = json.loads((AQUI / "aplicadas.json").read_text(encoding="utf-8"))
gravar = {}
for f in sorted(AQUI.glob("propostas-*-S.json")):
    chave = f.stem.split("-", 1)[1]
    ps = json.loads(f.read_text(encoding="utf-8"))
    dpath = TRAB / f"jubileus-{chave[:2]}-dados.json"
    d = gravar.get(dpath) or json.loads(dpath.read_text(encoding="utf-8"))
    por = {r["unidade"]: r for r in d["registros"]}
    for i, p in enumerate(ps):
        r = por[p["unidade"]]
        assert r[p["campo"]].count(p["antigo"]) == 1, p
        r[p["campo"]] = r[p["campo"]].replace(p["antigo"], p["novo"])
        ap.append({"cap": chave, "indice": i, **{k: p[k] for k in ("unidade", "campo", "tipo", "antigo", "novo")}})
    gravar[dpath] = d
for path, d in gravar.items():
    path.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(AQUI / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(ap), "no registro")
