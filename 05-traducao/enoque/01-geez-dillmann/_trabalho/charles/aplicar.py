"""F107: põe nos dados de cada capítulo a nota de Charles 1906 conferida (notas-verificadas.json e notas-lote-*.json).
Uma nota por capítulo, id ENN-C01, ligada aos versículos que ela trata. Rodar de novo substitui a nota."""
import json, pathlib
W = pathlib.Path(__file__).resolve().parents[1]
V = json.loads((W / "charles" / "notas-verificadas.json").read_text(encoding="utf-8"))
for f in sorted((W / "charles").glob("notas-lote-*.json")):  # notas dos conferentes, por lote
    V.update(json.loads(f.read_text(encoding="utf-8")))
for c, n in V.items():
    c = int(c); p = W / f"cap{c:02d}" / "dados.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    i = f"E{c:02d}-C01"
    assert "—" not in n["texto"]
    d["notas"] = [x for x in d["notas"] if x["id"] != i] + [{"id": i, "titulo": n["titulo"], "texto": n["texto"]}]
    for v, x in d["versiculos"].items():
        x["notas"] = [k for k in x["notas"] if k != i] + ([i] if v in n["versos"] else [])
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(c, len(n["versos"]))
