import json, pathlib
A = pathlib.Path(__file__).parent
ac = json.loads((A / "aceitas.json").read_text(encoding="utf-8"))
fim = {k: ac.pop(k) for k in ("ajustes", "recusadas")}
for c in ("06", "07", "08", "09", "10"):
    ps = json.loads((A / f"propostas-{c}-C.json").read_text(encoding="utf-8"))
    ac[f"{c}-C"] = [i for i, p in enumerate(ps) if p["antigo"]]
ac.update(fim)
(A / "aceitas.json").write_text(json.dumps(ac, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print({k: len(v) for k, v in ac.items()})
