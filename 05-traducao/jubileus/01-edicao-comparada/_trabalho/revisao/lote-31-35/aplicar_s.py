"""Aplica propostas-33-S.json (achado da conferência, depois de aplicar_lote.py). Para sem gravar se um trecho não for único."""
import json, pathlib
AQUI = pathlib.Path(__file__).parent
TRAB = AQUI.parent.parent
ps = json.loads((AQUI / "propostas-33-S.json").read_text(encoding="utf-8"))
dpath = TRAB / "jubileus-33-dados.json"
d = json.loads(dpath.read_text(encoding="utf-8"))
por = {r["unidade"]: r for r in d["registros"]}
for p in ps:
    r = por[p["unidade"]]
    assert r[p["campo"]].count(p["antigo"]) == 1, p
    r[p["campo"]] = r[p["campo"]].replace(p["antigo"], p["novo"])
dpath.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
ap = json.loads((AQUI / "aplicadas.json").read_text(encoding="utf-8"))
ap.extend({"cap": "33-S", "indice": i, **{k: p[k] for k in ("unidade", "campo", "tipo", "antigo", "novo")}} for i, p in enumerate(ps))
(AQUI / "aplicadas.json").write_text(json.dumps(ap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(ps), "aplicadas")
